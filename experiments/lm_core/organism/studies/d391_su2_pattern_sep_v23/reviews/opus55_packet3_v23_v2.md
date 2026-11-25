# Opus 5.5 Independent Sign-Off Audit — Packet 3 v2 (`su2_pattern_sep_v2_3/`)

- **Model:** `claude-opus-5-5` (1 independent agent, `--tools ""`)
- **Cost (USD):** `$2.1776345999999998`
- **Usage:** `{"input_tokens": 2, "cache_creation_input_tokens": 106943, "cache_read_input_tokens": 34913, "output_tokens": 65755, "output_tokens_details": {"thinking_tokens": 59662}, "server_tool_use": {"web_search_requests": 0, "web_fetch_requests": 0}, "service_tier": "standard", "cache_creation": {"ephemeral_1h_input_tokens": 106943, "ephemeral_5m_input_tokens": 0}, "inference_geo": "global", "iterations": [{"input_tokens": 2, "output_tokens": 65755, "cache_read_input_tokens": 34913, "cache_creation_input_tokens": 106943, "cache_creation": {"ephemeral_5m_input_tokens": 0, "ephemeral_1h_input_tokens": 106943}, "type": "message"}], "speed": "standard", "fallback_credit": null}`
- **ModelUsage:** `{"claude-opus-5-5": {"inputTokens": 2, "outputTokens": 65755, "cacheReadInputTokens": 34913, "cacheCreationInputTokens": 106943, "webSearchRequests": 0, "costUSD": 2.1776345999999998, "contextWindow": 1000000, "maxOutputTokens": 128000, "thinkingTokens": 59662, "cacheCreationEphemeral5mInputTokens": 0, "cacheCreationEphemeral1hInputTokens": 106943, "canonicalModel": "claude-opus-5-5", "provider": "firstParty", "costBasis": "list"}}`

---

# Final sign-off audit: Promotion Packet 3 v2 (`su2_pattern_sep_v2_3/`)

## Verdict: **PASS-WITH-REPAIRS** (rendering and text fixes only; no reruns, no changes to science code)

All 8 round-1 MUST-FIX items are closed in substance:
- Every number I could recompute reconciles.
- Option 4(a) scope discipline holds throughout.
- The original lock and Run 1 log match the provenance account.

Four small blockers remain. Two are the same kind of defect I blocked on in round 1.

1. **Test 4 rendering is broken.** On GitHub the Test 4 table won't render, and the Test 4 executive-summary row loses its caveats. This is the section that carries the falsification disclosure.
2. **Test 5 is labelled "CONFIRMS" even though one pre-registered sub-prediction failed.** Orphaned registers went 0.40 → 0.50 at R=28. I missed this in round 1.
3. **The Test 4 censoring "bound" is not a bound.**
4. **The Test 3a self-match bullet contradicts its own numbers.**

If you apply §5 with the lint asserts, this becomes **PASS** with no further audit round.

---

## 1. Round-1 MUST-FIX closure

| # | Status | What I verified | Residual |
|---|---|---|---|
| **1** Test 3a | **Closed** | Reference rows are read from the Test 1 summaries: 12.3/12.2, 0.6/1.5, .997/.993, .990/.990. All 32 Δ cells equal the fixed row minus the reference row at printed precision. Fragmentation diffs −0.3 and +1.3 match round 1. "Zero fragmentation" is gone, and the matched-background comparison leads. | Self-match bullet (§4.3) |
| **2** Test 4 | **Closed in substance** | Falsification is stated, and the script asserts 5/5 `False` against the pre-registration criterion. Labels are applied and censoring is explained. | Rendering (§2). Invalid bound (§4.2). The CIs cross ±0.03 in **3/5** conditions, not only graded: nominal and masked B2 reach +0.050. |
| **3** Test 3b | **Closed** | The conjunction is computed (overall passes, B2 fails, conjunction fails). The confound is disclosed, the banned phrase is removed, and the reward-rate table is shipped. | R20 `sel_idx` was not a pre-registered endpoint, so label it descriptive. The reward-rate gap is uncommented (§6). |
| **4** Scope | **Closed** | Every section is scoped; the claim qualifiers are correct; §9 is correct. | — |
| **5** Gate | **Closed** | `eval_t1_gate` computes the booleans. Non-inferiority flags use CI lower bounds −0.0236/−0.0201. Holm appears beside every Test 1/3a raw p. dg−dfg is recomputed and asserted: 69/1440, 8/1024, 8 up / 0 down / 2 ties. | The gate was pre-registered *for `prune_dfg`*. Applying it to `prune_dg` is a post-hoc extension, so say so. The script uses the lenient ndCol reading (≤ +0.5 collisions); disclose it. Verdicts are unchanged under either reading. |
| **6** `sensory_mu` | **Closed** | Overclaims removed; the interaction is flagged as untested. | Test 1 used the drive-derived mask (`use_explicit_true_mask: false`). Calling it "explicit mask" confuses it with Test 4's `explicit_mask` arm. |
| **7** Test 2 | **Closed** | 3/2/5 split computed; Fisher 1/120 asserted; per-seed table includes `c*` per arm. I re-derived from the table: w_excl 0.025/0.150, Δ −0.125, exact p = 6/64 = 0.0938. Both cross-arm cue mismatches (seeds 232 and 237) are visible in the table. | — |
| **8** Provenance | **Closed in substance** | Lock diff via `difflib`, git log via subprocess, and 14 + 53 counts are all asserted. The rerun lock is labelled as such, the overwrite is disclosed, the seed list is given, and `__pycache__` is disclosed. | Code fences break when rendered (§2). The mtime is hardcoded. The numba advice is incomplete. The timing claim lacks committer timestamps (§3). |

---

## 2. Does `generate_report.py` genuinely compute these, and is it bug-free?

**What is genuinely computed:**
- Test 1 gate booleans and non-inferiority flags
- the dg−dfg exact permutation test with bootstrap
- the Test 2 three-way breakdown, recency stratification, Fisher test and per-seed table
- the R20 `prune_dfg − fixed_085` overall and B2 contrasts
- the R20 conjunction
- the Test 4 5/5 flag check
- the yoked reward-rate table
- the Test 3a reference rows
- the lock diff, git log and log-parity counts

All of these are correct.

**Read from runner-stored stats, not recomputed:**
- every primary Test 1, 3a, 3b, 4 and 5 contrast

The docstring's claim that it "recomputes all primary … statistics directly from per-seed records" is false. My round-1 hand recomputation confirms the stored values, so this is a description error, not a numbers error. Either fix the docstring, or add a loop that recomputes each stored primary contrast with `exact_sign_flip_perm` and asserts equality.

**Hardcoded prose with tautological asserts.** Many prose numbers are literal strings, and `required_substrings` checks strings the script itself hardcodes. Examples:
- the S1 numbers (12.3, 0.6/1.5, purities)
- the 3a matched-background values (−0.1229/0.0137/−0.0948)
- Test 5 per-seed values (0.924/0.917/0.833)
- "0.83%", "38,093", "19,424"

All of them currently match the computed tables, but the assert proves nothing.

**Bugs:**

| | Bug | Effect |
|---|---|---|
| **a** | The Test 4 delimiter row has **13** cells; the header has **12**. | Under GFM, a delimiter that doesn't match the header means the table is not recognized. The whole Test 4 table renders as pipe-text. |
| **b** | Exec-summary row 4 contains `` `|ΔA2| <= …` ``. Unescaped pipes split cells even inside code spans, and GFM drops cells beyond the header count. | The rendered row ends at "point-estimate `". The "CIs cross ±0.03 / point-estimate only" caveat and the post-hoc failure boundary disappear from the summary. |
| **c** | The second git-log line and the entire lock diff are written at column 0 inside 4-space-indented fences within list items. | The list item closes, the fence closes, and the diff's `-`/`+` lines render as bullets. The P1/P2 disclosure is mangled. |
| **d** | The `mtime = 12:01 local / 19:01Z` string is hardcoded. | The UTC value depends on the machine's timezone. On PST (UTC−8, in force on Nov 25) it is 20:01Z, inside Run 2, not Run 1. |
| **e** | The exec row 4 bounds use the graded condition's \|Δ\| as the maximum instead of computing the max over conditions. | Correct by coincidence: every nonzero ΔB2 is 24/1440. Compute the max. |

---

## 3. Lock and log vs. the disclosures: they match

- The log's `lock_sha256=391168f9dfcccfbf…` equals the prefix of the REPORT's full hash. So the archived `_orig` lock is the file Run 1 verified.
- `su2_organism_v23` 60727f66, the runner bcd649, Lean HEAD ea49c956 and the traceback at line 1936 all match.
- I counted 14 headers and 53 data lines. Every Run 1 value equals the corresponding REPORT table cell.
- **Diff hunks check out.** I line-counted the original lock: the Lean `"head"` sits on line 539, so `@@ -537,5 @@` is right, and the first hunk covers lines 1–8.
  - Only 3 lines changed. So the endpoints, arms, scratch-file hashes and `foundation-organism` status were identical at 18:40:34 and 19:41:14.
  - That supports P1: the only change in the read-only snapshot was the Lean HEAD.
- **Unsupported details (non-blocking):**
  - The Run 1 end time of 19:39:40Z is not in the log; cite its source.
  - "9a811025e had advanced HEAD at 19:39:40" needs `git log --format='%h %cI %s'`, because `--oneline` carries no times.
- **The runner edit is disclosed but unverified.** Here is a cheap way to verify it:
  1. Take the `old_string` of the edit that overwrote the runner from the session transcript.
  2. Revert that edit in a temp copy.
  3. Hash the copy. If it equals bcd649…, P2 is verified byte-exact.

---

## 4. New findings, and corrections to my round 1

**4.1 Test 5 (missed in round 1).** Pre-registered hypothesis (a): R=28 "reduces within_B_collisions **and orphaned_registers toward 0**." The result: orphans went from **0.40 to 0.50**.
- The REPORT reframes this as a "transient orphan mechanism". That mechanism is untested.
- The "CONFIRMS OPUS §2 MECHANISM" verdict overclaims, just as "DECISIVE PASS" did in round 1.
- Hypothesis (b) is partially supported, descriptively: within-B collisions → 0, within-A → 0.10, cross-AB 0.10 → 0.20.

**4.2 The Test 4 censoring "bound" is invalid.** The REPORT claims f_c ≥ 1 − settle_vec_agreement (0.1142).
- `first_agree_step` comes from the competition loop. `settle_vec_agreement` comes from the settle phase. They are different phases with different denominators.
- Disagreement at settle does not imply the vector never agreed during competition.
- The step-vector agreement can't identify f_c either: 0.557 ≈ 1 − 31.83/75 = 0.576 is the same information.
- So f_c is unidentified. "r̄_u ≤ 26.26" and "typical 12–20 step ramps → 22–31%" must be presented as illustrative, not derived.

**4.3 The Test 3a self-match bullet contradicts itself.**
- `reg_pos_match_before_rev` is, per its field name, the moving average (α = 0.25) of the *revised shared register*, in **Open #4**. Test 3a ran on Q2-Stress.
- It is not the per-trial self-match distribution.
- Its range, [0.929, 0.949], sits about 6 SD above 0.90. That contradicts "thresholds ≥ 0.90 cut directly into the lower tail."
- The 0.9395 vs 0.927 gap is also left unreconciled.

**4.4 Corrections to my round-1 audit:**
- **"Best fixed threshold" was pre-specified.** The 18:40 lock says "Report best fixed threshold per overlap and best single fixed threshold across both overlaps." It is pre-specified, though the selection criterion is undefined. I was wrong to call it post-hoc.
- **The Test 4 vector, step and ramp metrics were not post-hoc in origin.** The locked runner computed them (they are printed in the Run 1 log), and per-step and ramp logging was pre-specified. The same holds for the 3a contrasts against `prune_dfg`. Their correct label is "locked-runner secondary diagnostics, not endpoints."
  - Labelling them post-hoc is conservative and acceptable.
  - Splitting the P4 inventory into truly post-hoc analyses vs. locked-runner diagnostics is better.
- **Claim #2 rounding.** Full A2 at ov 0.90 is 1409/1440 = 0.97847, which rounds to **0.978**, not 0.979.
- **"Entirely in A_cross_dup_0_3" should be "~93%".** The cross-dup contribution is 0.0447 of the 0.0479 total; within-dup contributes 0.0033.

---

## 5. Blocking repairs (≈30 minutes; no reruns)

**R1. Test 4 table delimiter.** Use 12 cells:
```python
L.append("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|")
```

**R2. Exec-summary row 4.** Reword so there are no pipes, e.g. `max abs ΔA2 = …`. Compute the maxima over all 5 conditions. State that the CIs cross ±0.03 in nominal, graded and masked.

**R3. Code fences in the provenance section.** Indent the inserted blocks:
```python
textwrap.indent(lean_log_out, "    ")
textwrap.indent(lock_diff_str.rstrip(), "    ")
```

**R4. Test 5.**
- Change the verdict to: **"PARTIAL — collisions → 0/80 and B2 → 1.000 as predicted (p = 0.25, underpowered); pre-registered orphan reduction NOT met (0.40 → 0.50)."**
- Compute the check:
  ```python
  assert t5["R28_AB"]["summary"]["orphaned_registers"]["mean"] >= t5["R24_AB_ref"]["summary"]["orphaned_registers"]["mean"]
  ```
- Relabel "Transient orphan mechanism" as an *untested hypothesis*.

**R5. Censoring text.** Replace the "bounds them directly" passage with: f_c is not identified from `results.json`. The settle-phase disagreement (11.42%) is a different phase and denominator. The decomposition 31.83 = 75·f_c + (1−f_c)·r̄_u is illustrative only. Per-call `first_agree_step` histograms are needed.

**R6. Self-match bullet.** Report the 10 values as "shared-register EMA in Open #4 (n=10)". State that the per-trial Q2-Stress self-match distribution was not logged, and that the over-carving mechanism at ≥0.90 is inferred, not measured. Delete the "lower tail" sentence.

**Lint asserts** (add after writing; they catch R1–R3 permanently):
```python
def _ncells(r): return len(re.split(r"(?<!\\)\|", r.strip()[1:-1]))
blk = []
for ln in disk_text.splitlines() + [""]:
    if ln.startswith("|"): blk.append(ln); continue
    if blk: assert len({_ncells(r) for r in blk}) == 1, f"table cell mismatch: {blk[0][:60]}"; blk = []
for b in (lean_log_out, lock_diff_str.rstrip()):
    assert textwrap.indent(b, "    ") in disk_text
```

## 6. Non-blocking (do if touching the file anyway)

- **Docstring and asserts:** fix the docstring or add the primary-stat recompute loop. Replace hardcoded prose with computed values, or assert the hardcoded strings against computed ones.
- **mtime:** compute it in UTC with `os.stat` and state which run window it falls in.
- **numba cache:** `sys.dont_write_bytecode` does not stop numba's `.nbi`/`.nbc` writes. Set `NUMBA_CACHE_DIR` before importing numba. The caches are derived artifacts and have no effect on parity.
- **Pre-registration wording:** "Gate criteria pre-registered for `prune_dfg`, applied post-hoc to `prune_dg`." Disclose the ndCol reading.
- **Labels:**
  - `{0.85..0.96}` → `{0.85, 0.90, 0.93, 0.96}`
  - "explicit mask" → "drive-derived mask" in Test 1
  - mark R20 `sel_idx` as descriptive
  - "play no role" → "no detectable effect (identical per-seed outcomes)"
- **Reward-rate table:** add one sentence. Cyclic yoking matches the cohort's reward rate exactly. But the yoked arm's pattern-separation block saw donor rates about 0.05 (R24, A) to 0.08 (R20, B) above its own accuracy.
- **Test 3a table:** show `prune_dfg`'s Test 1 Δ vs full instead of "ref" in the vs-v2.2 columns.
- **Seed disjointness:** assert it programmatically from the prior `PREREG_LOCK.json` files (already in the snapshot).
- **Portability:** snapshot the git-log output to a file, and parameterize `BASE_DIR` for when the packet moves to Foundation.

## 7. Promotable-claim edits (the claim is mine, so these are my corrections)

- **#2:** "0.979 → 0.595" becomes "**0.978** → 0.595". Add "(freezing θ at 0.55 also silences the selectivity penalty)".
- **Limitation 2:** add "(point estimates; CIs cross ±0.03 in 3/5 conditions)".
- **Limitation 3:** add "**orphaned registers did not fall (0.40 → 0.50), contrary to the pre-registered prediction.**"

The packet is ready to promote into `project-89/Foundation` once R1–R6 and these three edits are applied and `generate_report.py` exits 0 with the new asserts.