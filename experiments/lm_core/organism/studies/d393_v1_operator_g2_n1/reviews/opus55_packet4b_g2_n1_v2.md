# Opus 5.5 Independent Sign-Off Audit — Packet 4b v2 (`v1_operator_g2_n1/`)

- **Model:** `claude-opus-5-5` (1 independent agent, `--tools ""`)
- **Cost (USD):** `$1.6497986`
- **Usage:** `{"input_tokens": 2, "cache_creation_input_tokens": 84826, "cache_read_input_tokens": 34913, "output_tokens": 48210, "output_tokens_details": {"thinking_tokens": 43949}, "server_tool_use": {"web_search_requests": 0, "web_fetch_requests": 0}, "service_tier": "standard", "cache_creation": {"ephemeral_1h_input_tokens": 84826, "ephemeral_5m_input_tokens": 0}, "inference_geo": "global", "iterations": [{"input_tokens": 2, "output_tokens": 48210, "cache_read_input_tokens": 34913, "cache_creation_input_tokens": 84826, "cache_creation": {"ephemeral_5m_input_tokens": 0, "ephemeral_1h_input_tokens": 84826}, "type": "message"}], "speed": "standard", "fallback_credit": null}`
- **ModelUsage:** `{"claude-opus-5-5": {"inputTokens": 2, "outputTokens": 48210, "cacheReadInputTokens": 34913, "cacheCreationInputTokens": 84826, "webSearchRequests": 0, "costUSD": 1.6497986, "contextWindow": 1000000, "maxOutputTokens": 128000, "thinkingTokens": 43949, "cacheCreationEphemeral5mInputTokens": 0, "cacheCreationEphemeral1hInputTokens": 84826, "canonicalModel": "claude-opus-5-5", "provider": "firstParty", "costBasis": "list"}}`

---

# Final sign-off: Packet 4b v2 (`v1_operator_g2_n1`)

## Verdict: PASS-WITH-REPAIRS — text edits only, no reruns

**Status of the 13 items.** Twelve are closed. #13 is half-closed: the Gram result is correct, but the conclusion the REPORT draws from it does not follow.

**What remains.** Four groups of text edits and three read-only checks. None of them can change an endpoint verdict, a test statistic, or whether the cohort is valid. Once they are made, a diff of `REPORT.md` and `audit_verification.json` is enough for me to sign off; no further full audit round is needed.

**What I re-checked.**
- Every number in the new REPORT, against my round-1 recomputation and against `audit_verification.json`.
- All 13 Holm-adjusted p-values, re-derived from the raw p-values (13 × 2.97e-4 = 0.0039, up to the running maximum of 0.2513).
- Four rows of the exact-solution phase table, recomputed from the angles: 224, 229, 233, and the seed-225 π-twin, which is rotated by 69.9° on all four labels.

Everything matches, except the cohort-end `dirty` flags, which no file records (B2).

---

## 1. Checklist

| # | Status | Basis / residual |
|---|---|---|
| 1 P1 | **Closed (substance)** | Every W2 HEAD from N4 to the end of the cohort has the same v1-core hash. No rerun is needed. Wording residuals → B2 |
| 2 Transcription | **Closed** | All 8 corrected. One new nit → B4 |
| 3 Fisher | **Closed** | 2⁻¹¹ = 4.88e-4; McNemar 0.0312 / 0.0078; labelled post hoc; lint-enforced |
| 4 "9/12" | **Closed** | Started wrong 14/27 vs started right 6/13; learned 20/40 vs null 18/40 |
| 5 Rescue wording | **Closed** | E7 "8.6×" (0.0855 / 0.01); E4 holds by construction; 4/13 survive Holm (verified); §7 labelled hypotheses |
| 6 "Roughly half" | **Closed** | The cross-cohort caveat is accurate |
| 7 N2 | **Closed** | XOR 3/20 bijective (221, 225, 229); 0/20 in each other control; errors 25/25/25; 5/5 ±2 framed as a consistency check |
| 8 S9 | **Closed** | Two wording nits → B4 |
| 9 Hygiene | **Closed as a spot check** | Scope overstated → B3 |
| 10 Baseline | **Closed** | — |
| 11 Disclosures | **Closed** | Minor gaps (non-blocking) |
| 12 Scope | **Closed** | Except the v1-mouth phrase → B1 |
| 13 Gram | **Partly closed** | Result verified; conclusion unsupported → B1 |

---

## 2. The checks you asked me to verify

**P1: verified.** Converted to UTC, W2's HEAD moved three times during the cohort:

- `2be72ef75`, HEAD from 19:40:31Z. This covers N4 and the start of the cohort.
- `66c58db62` at 20:47:41Z.
- `416f92198` at 21:13:47Z.
- `24190250c` at 21:14:28Z.

All four, plus `ea49c9566`, give the same hash, `3e7b7ef57143…`, and the v1-core diff is empty.

The hash is taken over `ls-tree` lines, which contain blob SHAs, so it is bound to file content. Whenever each fresh process started, it imported the same committed v1 code. That makes the per-record hashes and per-process start times I asked for in round 1 unnecessary.

`9a811025e` is in the commit range but was not hashed. It was HEAD only from 19:39:53Z to 19:40:31Z, before N4, so this does not matter.

**#9: verified.**
- The 4-array restore and the pickled copy differ by `0.00000000` across all 6 S1 cells.
- The S9 actions match on 5/5.
- `C[mouth, sensory]` and `C[mouth, mouth]` both have max |value| 0.0.
- Of the fields the restore does not cover, only `amp_mean` changes during `learn=False` evaluation.
- `v1_zeroed` is now described correctly.

**Correction to my round 1:** those two blocks of C are structurally zero (`body.py:92-96`), so my statement that they "stay in place" was wrong. The only remaining mouth–mouth pathway is the transient `mouth_avoid` coupling, and the REPORT now discloses it.

**#10: verified.**
- Unmodified v1 scores (0.900 + 0.821 + 0.971 + 0.767 + 0.896) / 5 = 0.8708, against 0.882 with the op switched off at J = 1.6.
- Seed 101 scores 0.900 in N4, in the baseline, and in the hygiene audit's op-off cell.
- The "−7 pp" claim has been withdrawn.

**#13: the result is verified, the conclusion is not.**

The JSON does show `G = I_4` with `offdiag_abs_max = 0.0` on all 25 seeds. Three problems remain:

1. **Wrong object.** The audit calls `make_factor_world(s, "G2", width=64)`. The runs build their worlds with `make_canonical_factor_rule_world(s, rule, width=cfg["width"])`. Nothing shows these produce the same `action_codes`.
2. **Exact orthogonality means the codes were built, not drawn at random.** For unit-modulus random phases at width 64, |G_ab| would be about 0.11. Exactly zero points to a deliberate construction, and the usual such constructions are DFT or Z₄-character designs. Those also give G = I, and they carry Z₄ group structure: c_a ⊙ c_b ∝ c_{a+b}.
   - In that case, superposing adjacent and opposite codes gives different amplitudes at each site: |1+ω^k| takes the values {0, √2, 2}, while |1+ω^{2k}| takes only {0, 2}.
   - A nonlinear mouth with unit-modulus sites can see that difference. A Gram matrix cannot.
3. **The JSON's own adjacency test points the other way, and the REPORT omits it.** The test asks whether adjacent and opposite code pairs overlap differently. It gives p = 0.016 (|G|) and p = 0.008 (Re G) on the 20 fresh seeds, and §2.3 leaves both out. These p-values come from machine-precision residuals, so they are suggestive rather than decisive, but they cut against the conclusion, not for it.

**Correction to my round 1:** I wrote that "a one-line Gram check settles it." It settles only symmetry in the pairwise overlaps between codes.

None of this changes any verdict. The π-relabeled arm (G2_perm) scores nominally *higher* than G2 (paired difference −0.04, CI [−0.31, +0.24]), so nothing suggests a prior on the v1 side favours the identity order. Only the Scope sentence and §2.3 need to change.

**Removals: verified.**
- Fisher / 7.67e-8, "9/12", "roughly half" and "borderline" are all gone. Three of them are enforced by the lint.
- All 8 transcription errors are fixed.
- The bijective N2 counts match my round-1 reading.
- The Promotable Claim matches my §4, except for the phrase added to Scope (B1).

---

## 3. Remaining blockers (text edits and read-only checks)

**B1 (#13).**
- Assert that `np.array_equal` holds between the `action_codes` from the canonical-world builder and the audited codes, for all 20 seeds and every rule.
- Read the code constructor and say what it is.
  - If the codes are exchangeable across labels (for example, random rows of a Hadamard or DFT matrix), say so and keep the claim.
  - If not, replace "zero cyclic prior in v1's mouth" with: "no pairwise-overlap order prior (G = I₄); higher-order code structure is ‹stated›; behavioural equivariance (G2_perm ≥ G2) bounds any v1-side order effect at this n."
- Report both adjacency p-values either way.
- Optional, and decisive: check whether relabeling the codes by π = [0,2,1,3] can be undone by a permutation of sites plus a per-site phase shift.

**B2 (P1 wording).**
- **"Sibling worktrees" is wrong.** W2's HEAD reflog shows `commit:` entries, so the commits were made in W2 itself, which is the import root, while the cohort was running.
- **Unrecorded flags.** At cohort end, W2 is shown as `dirty=False` and the organism repo as "same untracked pid file". Both are hard-coded strings in `generate_report.py`, recorded in no artifact. Compute them or delete them.
- **Uncommitted edits.** Because the import root's working tree was in use during the cohort, the commit-hash check cannot rule out an edit that was made and reverted without being committed. One read-only check closes this: confirm that the file modification times of the 14 v1-core entries all predate 20:32:45Z (recurse into `fast_lattice`). Otherwise, state the limitation.
- **Back the diff claim with a file list.** Archive `git diff --name-status ea49c9566..24190250c -- experiments/lm_core`. That substantiates "strictly additive inside `studies/`" (a summary line with zero deletions does not exclude appends to existing files), and it also covers any lm_core modules outside `organism/` that v1 imports.
- **Name the commits.** Replace "all 5 commits" with the actual commits that were hashed.

**B3 (#9 scope).** "Zero effect on action selection" was shown for seed 101 at J = 1.6 (6 cells) and for 5 G2 test presentations. It was not shown for the 20 S1/S2 cells or for the S9 random-stream triggers. Either limit the sentence to what was tested, or rerun the dev-only checks on pickled copies, which takes minutes.

**B4 (factual nits).**
- **Claim 3:** "exact 16/16 (test_acc = 1.000)". The selection criterion was coupled test accuracy ≥ 0.95. Table 4.5 confirms that all 12 runs are 16/16 on the op grid. Write it that way, unless all 12 are literally 1.000.
- **S9:** the 20% cell (1/5) does not "match" 75%: P(X ≤ 1 | n = 5, p = 0.75) = 0.016. Call it a small-n outlier.
- **S9:** the explanation that `_match_half` merges unrelated cues was my hypothesis, and the overlap counts were never logged. Label it "likely".
- **E1:** "significantly below 0.25 chance" should read "below the random-reward null (0.259)", since that arm is what the test compared against.

---

## 4. Non-blocking

- **P2 disclosure.** Say whether the pre-lock code versions can still be recovered. Mention the J = 1.8, neg_scale = 0.8 and J_damp = 1.0 candidates, which the locked runner cannot express, and that the dev values were transcribed by hand. Say whether the winning candidate's dev scores were produced with `sep_c` switched on.
- **Hard-coded values.** `generate_report.py` contains about two dozen hard-coded values that are not checked against the data: "4 of 13", the S9 tallies, "8.6×", "1.75", "10/20", "~20:32:45Z", and the dirty flags. All except the dirty flags are correct. Add assertions so the docstring's claim that the report is "deterministic" holds.
- **Sign-test count.** The sign-test code uses `k_any + len(any_null_perf)` as the discordant count. That is correct only because there are zero null successes; it would be wrong in general.
- **Cohort window.** §1.1 gives the window as 20:33:58Z–21:58:02Z, which runs from the first run's end to the last run's end. The cohort actually began around 20:32:45Z.

---

Once B1–B4 are applied, I'm happy for this to be promoted into `project-89/Foundation` as `d393_v1_operator_g2_n1` / `DESIGN 11.363`.