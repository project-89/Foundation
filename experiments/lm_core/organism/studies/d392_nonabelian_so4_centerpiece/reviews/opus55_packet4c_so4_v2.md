# Opus 5.5 Independent Sign-Off Audit — Packet 4c v2 (`nonabelian_so4_centerpiece/`)

- **Model:** `claude-opus-5-5` (1 independent agent, `--tools ""`)
- **Cost (USD):** `$2.4203346`
- **Usage:** `{"input_tokens": 2, "cache_creation_input_tokens": 144863, "cache_read_input_tokens": 34913, "output_tokens": 62722, "output_tokens_details": {"thinking_tokens": 56995}, "server_tool_use": {"web_search_requests": 0, "web_fetch_requests": 0}, "service_tier": "standard", "cache_creation": {"ephemeral_1h_input_tokens": 144863, "ephemeral_5m_input_tokens": 0}, "inference_geo": "global", "iterations": [{"input_tokens": 2, "output_tokens": 62722, "cache_read_input_tokens": 34913, "cache_creation_input_tokens": 144863, "cache_creation": {"ephemeral_5m_input_tokens": 0, "ephemeral_1h_input_tokens": 144863}, "type": "message"}], "speed": "standard", "fallback_credit": null}`
- **ModelUsage:** `{"claude-opus-5-5": {"inputTokens": 2, "outputTokens": 62722, "cacheReadInputTokens": 34913, "cacheCreationInputTokens": 144863, "webSearchRequests": 0, "costUSD": 2.4203346, "contextWindow": 1000000, "maxOutputTokens": 128000, "thinkingTokens": 56995, "cacheCreationEphemeral5mInputTokens": 0, "cacheCreationEphemeral1hInputTokens": 144863, "canonicalModel": "claude-opus-5-5", "provider": "firstParty", "costBasis": "list"}}`

---

# Final sign-off audit: Promotion Packet 4c v2 (`nonabelian_so4_centerpiece/`)

## Verdict: **PASS-WITH-REPAIRS** (text and tables only; no rerun, no new experiment)

All nine M-items are closed in substance. Every displayed number I could trace to the supplied data matches, including all 12 rows of §2B.

Four repairs (R1–R4 below) still block a clean PASS. All of them can be fixed from data already on disk:
- **R1** is a factual error in the headline that I introduced in my own round-1 §7 wording.
- **R2** is a provenance sentence that overstates what the report generator does.
- **R3** and **R4** follow from evidence that the repairs themselves surfaced. The Latin-square baseline from M7 and the dev data from M8 change how the 8-pair headline should be worded.

If R1–R4 are applied as written below and the report and log are regenerated, I would sign PASS from the diff without another full round.

**What I could not check.** I used no tools, so I couldn't compute any SHA-256 myself. For hashes I only checked that the strings match across `PREREG_LOCK`, `results.prereg_lock`, `REPORT` §9 and `provenance_check.log`; they all match. These inputs were not supplied, so anything that depends only on them is unverified: `raw_runs`, `gradchecks`, `secondary_tests_exploratory`, the per-seed `summary` vectors, the non-SO(4) dev cells, and `run_centerpiece.py`.

---

## 1. Status of M1–M9

| Item | Status | Evidence and residual |
|---|---|---|
| **M1** | Closed for tables | The §4 IQRs now equal `iqr_diff`. I recomputed P1's median and IQR from `seed_diffs` (numpy linear): 0.0625 [−0.015625, 0.296875]. All means, SDs, t-CIs, W, p and Holm values match. The reconciliation parses back the primary table, 54 decomposition rows, the sw200/sw600 gradchecks and the 12 SO(4) dev rows. Residual: numbers in the prose are not generated (R2). |
| **M2** | Closed | The aggregation code is shipped and hashed, and post-hoc results are tagged. The uncompacted `dev_sweep.json` hash equals the locked hash, so the full file is the one that was locked. `shasum` is cross-checked against hashlib, and the lock is asserted. There is still no external anchor until the packet is committed (disclosed in §8.7). |
| **M3** | Closed | A 54-row seed-level coset and sign-given-coset table is in place. P1 and P3 are reframed (§1.4), the irrep claim is deleted, and the center-flip finding is in §6C. |
| **M4** | Closed | The sensitivity numbers reproduce my round-1 hand values: tie-perm 384/8192 and 46/8192, sign test 0.2668, Pratt 0.0562, t 0.036, leave-one-out (LOO) 0.0923. |
| **M5** | Closed, with one relapse | The rank-1 torus explanation is in, rank capacity is named as untested, and P3 is relabelled. But the §7 abelian bullet says "**Because** rank(SU(2)) = 1 …", which states the mechanism as a cause. |
| **M6** | Closed | The §4B algebra is correct. D4/Z(D4) is the abelianization because Z = [D4, D4] = ⟨r²⟩, and every map D4 → SU(2)ⁿ kills r². |
| **M7** | Computed, not yet absorbed | §5A's baselines are computed with per-item assertions. The headline still misuses 0.125 (R1) and ignores 8-pair Latin-forcedness (R3). |
| **M8** | Closed as specified | All 12 rows and every column match `dev_sweep.json` exactly (see §3). The D4 side is missing (R4). |
| **M9** | Closed | The H_lin readout is disclosed as quaternion-aligned with SU(2) (§2). The "compactness helps D4" claim is now restricted to H_lin (q = 0.012), while R_lin is not significant (p = 0.055, CI lower bound −0.000). |

**Retracted overclaims:** none of the four exact phrases remain, and I found no paraphrases. "Double dissociation" appears only in its negated form in §4B. "Confirm MF-3" became "consistent with … not an independent confirmation". The irrep claim is gone.

---

## 2. Does `generate_report.py` genuinely recompute?

### Independent checks (real reconciliation)
- **Coset/sign decomposition.** Pooled counts from `raw_runs` are asserted against the confusion-matrix sum, the 8×8 trace and the 4×4 trace. These are two separately stored sources.
- **My re-derivation from the supplied matrices.** All nine Q8 12-pair rows match, plus about 12 rows in other strata: element count, coset count, sign-given-coset and center flips. For example, `SU2__R_lin` is 87/87 with 0 flips, `SO4__R_lin` is 17/480 with 56+56 flips, and `SO4__R_lin` on D4 8-pair is 440/447.
- **The Q8 12-pair non-commuting partition.** It also checks out. Non-commuting correct = element correct minus the center diagonal, and non-commuting coset-correct = coset trace minus c4[0,0]. Example: `U2__H_lin` gives 128−29 = 99, and 357−88 = 269 = 99 + 170.
- **Factorial marginals.** These match.
- **Latin baselines.** Each item is asserted (memorizer = 0, forced value = truth, truth ∈ candidates), and the hashes go through both external `shasum` and hashlib.

### Circular checks (display reconciliation only)
The primary-table, gradcheck and §2B checks compare REPORT against the same stored values the report was built from. That catches transcription errors like the original IQR bug, which is what M1 asked for. It does not re-derive any statistic. My round-1 hand recomputation (`summary` → `seed_diffs` → statistics) covers this gap for now.

**Recommendation:** add assertions that rebuild `seed_diffs` from the per-seed `summary` vectors, and mean/SD/median/IQR/t-CI/W/p/Holm from `seed_diffs`.

### Bugs
None of these changes a displayed number.
- `opt_anti_minch` silently falls back to the mean when the `_min` key is absent, which is why U1 shows mean = minCh. Make the fallback explicit.
- `latin_square_baselines` rebuilds the masks by calling the split generator itself. Nothing asserts these are the masks the run actually used. It makes no difference for 12-pair (only 2 patterns exist), but it does affect the 8-pair means and the 30/30 and 29/30 counts. Assert against split metadata in `raw_runs`.
- "Latin fixes 100% of cosets on 12-pair" is stated but never computed. I believe it is true: every Q8 intercalate is {g, −g}×{h, −h}, and the D4 12-pair mask appears to be three intercalates on the central element. But D4 also has intercalates on non-central elements, so assert it.
- Minor nits:
  - LOO "worst seed" for P2 and P4 is an arbitrary tie-break, since all values are equal.
  - `/16.0` is hardcoded.
  - The reconciliation reads the in-memory text rather than the file written to disk.
  - `PYTHONDONTWRITEBYTECODE` is set after interpreter startup, so it has no effect.
  - The docstring "assert EVERY …" overstates the actual coverage; the log lines are scoped correctly.

---

## 3. §2B against `dev_sweep.json`

**Verbatim match.** For all 6 configs of both SO(4) cells I checked every column: the hyperparameters, `mean_ho_8pair`, `mean_ho_12pair`, `mean_comm12`, `mean_tr`, `dev101_12p_min_cos` and the selected flag. Rounding is correct throughout, including round-half-even (0.0625 → "0.062").

**Stage-2 top-2 and winners are consistent with the stated rule.**
- SO4__H_lin went through as [2, 5]. Config 5 beat config 1 on `mean_rev_both`, 0.1875 vs 0.1458.
- SO4__R_lin went through as [4, 3], and config 4 won by 0.275 vs 0.2625.

The three-axis grid-corner disclosure is correct. The summary sentence is also correct, with one nit: "cos ≥ 0.99994" is rounded for display, since config 0 is 0.9999399.

---

## 4. Required repairs (blocking, text and tables only)

**R1. "Only … exceed 0.125" and "below chance" are wrong as written.** This appears in the promotable claim, §1.4, §6B and §8.1, and it is my round-1 §7 error.
- On 12-pair Q8, `SU2__R_lin` (0.181) and `U2__R_lin` (0.167) also exceed 0.125 as point estimates. The correct statement is: only `SU2__H_lin` and `U2__H_lin` have 95% CIs above 0.125.
- `SU2__R_lin`'s coset accuracy is 0.181 with CI [0.071, 0.291], which includes 0.25. So the defensible wording is "not above coset chance, and far below the 100% coset accuracy a structure-free Latin solver attains".

**R2. The provenance sentence is false.** "Generated 100% programmatically" is not true.
- These parts are typed literals that the reconciliation never checks: the promotable claim, the §1 findings, the §2B summary lines, the SF-2 and SF-3 paragraphs, the §3 disclosures, the §6B intro, §6C, §7 and §8.
- I hand-checked every literal I could trace (73.1–100%, 85–120/120, 480/480, 463/480, 0.939–0.955, 45–47%, 99.5/81.8/51.0/98.4%, among others). All are correct except R1.
- **Fix:** interpolate the promotable-claim numbers and assert them. Then reword the line to "tables generated and reconciled; prose numbers hand-transcribed and audit-checked".

**R3. The headline needs the Latin baseline.** This is required by M7.
- **8-pair.** Naked-single propagation determines 97.5% of held-out labels on Q8 and 99.2% on D4. So a wrong sign on 8-pair is not a guess about an undetermined sign. It contradicts an entry already present, or implied by the Latin constraints, in that row or column. This actually helps the claim: the information is matched across the two groups, which makes the crossover cleaner. Say so.
- **Absolute level.** Point estimates fall below the Latin-completion baseline in every cell×stratum except two, both on 12-pair D4:
  - `SO4__H_lin`: 0.671 [0.518, 0.824], with the CI above 0.5.
  - `SO4__R_lin`: 0.527, with a CI that spans 0.5.

  Add one sentence to §8 saying that all contrasts compare inductive biases relative to each other, not absolute group learning.

**R4. The D4 side of the SO(4) dev sensitivity is missing.** This follows on from M8.
- The headline cites `SO4__R_lin`'s D4 8-pair sign-given-coset of 98.4%. The selected corner config 4 was the best of the three configs tested on D4 in dev:

  | SO4__R_lin config | D4 dev accuracy | D4 8-pair |
  |---|---|---|
  | 4 (selected corner) | 1.000 | 1.000 |
  | 0 | 0.516 | 0.625 |
  | 5 | 0.688 | 0.875 |

- For `SO4__H_lin`, the winner (config 2) scored 0.750, against 0.672 for config 0 and 1.000 for config 5.
- The SF-3 paragraph reports only the winners. Selection was done on Q8 only, so this is not selection bias. But the D4 magnitude depends on the configuration.
- **Fix:** add the six D4 rows to §2B, and add a clause to the headline.
- P4's sign is unaffected. Even the worst dev result for `SO4__R_lin` (0.516) is well above `SU2__R_lin`'s fresh D4 score (0.182).

---

## 5. Should-fix (not blocking)

- **§7 abelian control:** change "Because rank…" to "consistent with" (the M5 relapse).
- **§3 convergence:** "rare single-sweep cap hits" isn't supported. Only the per-episode max is logged, and p95 only bounds the exceeding share at ≤5%. `R4__R_lin` has max nudge residual 2.3e-2 in 162/165 episodes, and `R4__H_lin` exceeds tolerance in 165/165. §1.1 also omits `R4__R_lin` D4 sw600 (0.99887, rel_err 0.052).
- **§6D closing and the D4 matrix labels:** these compare SU(2)'s `opt_anti` 0.955 with U1's 0.441†, which is the incomparable formula the report itself flags. Use `SO4__H_lin` (0.558) instead.
- **§5B:** at H_lin, compactness *hurts* on 12-pair Q8 (−0.0375, p = 0.0078 unadjusted). Say that instead of "does NOT help".
- **§1.3:** "contains SU(2)_L and thus faithful copies of both Q8 and D4" is wrong. D4 does not embed in SU(2); it embeds in SO(4) via ρ⊕ρ.
- **P3 label:** add a footnote that the locked label is "Lie-Group vs Compactness" and the report relabels it. The contrast itself is unchanged.
- **§2 and §8 on masks:** "every fresh seed evaluates the complete combinatorial space" is not checked per seed. Also state in §8 that P1–P3 generalize over seeds, codebooks and initializations, but rest on a single held-out design (up to transposition).
- **"Center-block flips" column:** on the 8-pair and overall strata this counts items whose true label is central (for example i·i), not the center×center input block. Rename it for those strata.
- **Headline omits U(2):** it sits midway (45.0–47.2% swapped, 59–61/120 flips) and should get a clause.

---

## 6. Suggested headline after repairs

> With matched EP gradients (all 9 cells trained real-batch min_cos ≥ 0.993) and n = 15 fresh seeds under Holm correction: on 12-pair Q8, which is a single held-out design up to transposition whose training data admit a Latin-consistent symmetric completion, SO(4), M₄(ℝ) and U(1)⁸ transports adopt a coset-correct, sign-flipped, non-group completion (73.1–100% swapped-order; 85–120/120 center×center flips). U(2) does so about half the time (45.0–47.2%; 59–61/120), and SU(2) essentially never (0–2.5%; ≤ 3/120).
>
> This is a difference in *which* completion is adopted, not in how much of Q8 is learned:
> - `SU2__R_lin` is not above coset chance (0.181 [0.071, 0.291]).
> - Only `SU2__H_lin` and `U2__H_lin` have 95% CIs above 0.125.
> - No cell reaches the 0.500 Latin-completion baseline.
>
> P2–P4 are robust. P1 is marginal (Holm p = 0.048; sign test p = 0.27; LOO p = 0.092).
>
> P4 is a 15/15 SU(2)×SO(4) crossover. Its D4 arm is fixed by representation theory. Its informative form is the 8-pair stratum, where Latin constraints determine ≥ 97.5% of held-out labels in both groups. There, `SU2__R_lin` respects the implied sign on Q8 (99.5%) but not on D4 (81.8%), and `SO4__R_lin` shows the reverse (51.0% vs 98.4%). Its selected config was the best of three tested on D4 in dev, where D4 accuracy ranged 0.52–1.00 across configs.

Once R1–R4 are in and `REPORT.md` plus `provenance_check.log` are regenerated (with the new assertions and a new `generate_report.py` hash), the packet is ready to be committed to `project-89/Foundation` as a Stage 4 empirical entry. That commit also provides the external lock anchor that is still missing.