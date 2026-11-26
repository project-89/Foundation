# Opus 5.5 Independent Round-2 Sign-Off — Mute-Home Part A Dev Archive & Updated Part B Spec

- **Model:** `claude-opus-5-5` (1 independent agent, `--tools ""`)
- **Cost (USD):** `$2.4228306`
- **Usage:** `{"input_tokens": 2, "cache_creation_input_tokens": 154300, "cache_read_input_tokens": 34913, "output_tokens": 59072, "output_tokens_details": {"thinking_tokens": 53348}, "server_tool_use": {"web_search_requests": 0, "web_fetch_requests": 0}, "service_tier": "standard", "cache_creation": {"ephemeral_1h_input_tokens": 154300, "ephemeral_5m_input_tokens": 0}, "inference_geo": "global", "iterations": [{"input_tokens": 2, "output_tokens": 59072, "cache_read_input_tokens": 34913, "cache_creation_input_tokens": 154300, "cache_creation": {"ephemeral_5m_input_tokens": 0, "ephemeral_1h_input_tokens": 154300}, "type": "message"}], "speed": "standard", "fallback_credit": null}`
- **ModelUsage:** `{"claude-opus-5-5": {"inputTokens": 2, "outputTokens": 59072, "cacheReadInputTokens": 34913, "cacheCreationInputTokens": 154300, "webSearchRequests": 0, "costUSD": 2.4228306, "contextWindow": 1000000, "maxOutputTokens": 128000, "thinkingTokens": 53348, "cacheCreationEphemeral5mInputTokens": 0, "cacheCreationEphemeral1hInputTokens": 154300, "canonicalModel": "claude-opus-5-5", "provider": "firstParty", "costBasis": "list"}}`

---

# Round-2 sign-off: Mute-Home Part A dev archive and updated Part B spec

**Scope:** I reviewed only the bundle you pasted. I ran nothing, edited nothing, and read no other files. Anything that depends on files not in the bundle is marked **UNVERIFIED**: `run_rescue.py`, `census.py`, `read_cert.py`, `organism.py`, and the script that generated `freshness_seed_audit.json`.

## Verdicts

- **(a) Part A dev archive: `PASS-WITH-REPAIRS`.**
  - Repairs 1–6 and C1–C6 are all closed in substance, and none needs a new experiment.
  - The archive still contains four false statements: "bit-for-bit", the 28xx freshness claim, "real organisms" in A.7, and "Zero Hardcoded Literals".
  - Three provenance gaps need cheap checks (§1.2).
  - Fix these and Part A archives cleanly. The CAUTION banner and the §6 "NOT shown" list already keep it from overclaiming about Part B.
- **(b) Updated Part B spec: `READY FOR PRE-LOCK ENGINEERING`, but not lockable.**
  - The overall design is sound: the arms, the claim scope, the intersection–union test, deferring the pacemaker, and the 2801 seed move.
  - Four of the §7 decision rules (S1, S2, S4, S5) would give wrong verdicts as written.
  - Several engineering traps (§2) have to be decided before `bank_target` is written. Do all of them in one engineering pass, so default-OFF identity only has to be verified once, on the final code.

---

## 1. Part A

### 1.1 Status of each repair

| Item | Status | Residual |
|---|---|---|
| **R1** text | Closed | Some new overclaims appeared (§1.2). |
| **R2** pacemaker | **Closed.** 72 cycles, cut 0, `zr/zi/phase/_lengths` equal, pickle SHA equal. | Bonus: under `unit0`, pacemaker `zr` stays bit-equal after 72 trials even though the bank differs by 11.75. So the pacemaker doesn't read the bank, at least over that horizon. |
| **R3** KG16 harness | **Closed in substance.** `eval`, all 16 `by_combo`, `ck48_rows == eval_rows`, and all 11 compared fields including `amp_mean` match. | **Not byte-identical:** the pickles are 18,029,573 B vs 18,029,381 B, so they differ by 192 B. A likely cause is that `organism.py` (mtime 11-23) changed after `d1233` was written (11-11). |
| **R4** C1–C3 | **Closed.** Index map holds on both bodies. Phase tracking gives cos 0.998, and 0.9997 on the mute home. AST parent chain and `col_offset` match. No `state[...]` writes occur before line 425. | UNVERIFIED: the archived patched sources were *regenerated* by `run_partA_repairs_and_prelock.py` from its own `mode_repls`. They were not captured from what `run_rescue` actually compiled. The C3 AST check cannot see writes through an alias or a callee. Both points stop mattering once the in-repo bridge identity passes. |
| **R5** C5/C6 | **Closed.** The NaN poison pill reached all 4 paths. `_steps` is readout-only within a call. Closed-loop divergence starts by sequence 1 through `\|bank\|` reads, and the report says so correctly. | C5 only exercised the `exact` kernel; `_steps_fast` was never run. |
| **R6** | **Closed.** References are hashed, and `monopole` seeds 101–104 run live equal `d1244`. | The diff's ignore set drops `cues`, `per_cue` and `eval_reps` without checking them. Assert those too. |

**Round-1 §4.3 is now confirmed quantitatively.** Under `unit0`, the measured `cos(arg z − arg(w0+w1))` matches the predicted sin(|δ−π|/2) on the non-mute homes:

| ctx | measured | predicted |
|---|---:|---:|
| 0 | 0.176 | 0.162 |
| 2 | 0.614 | 0.624 |
| 5 | 0.885 | 0.896 |
| 6 | 0.585 | 0.560 |

So the per-home δ/2 phase offset is real on every home. It is harmless only while nothing reads the bank's phase (see item 7 below).

### 1.2 Fix before archiving

1. **"100% bit-for-bit" (§0.5 and §4).**
   - Replace it with: "field-identical on the 11 compared fields (9 arrays plus `stats` and `elapsed`) and on all trace and eval rows; the pickle bytes differ by 192 B."
   - Run a recursive full-`__dict__` diff of the two pickles and record what the extra 192 B are.
   - "All 11 pickled arrays" is also wrong: two of the 11 fields are not arrays.
2. **§5.4 says "(and `2801–2816`) have zero seed mentions even in `DESIGN.md`." Nothing supports this.**
   - The A.17 regex is `250[1-9]|251[0-6]|260[1-8]|270[1-8]`, so 28xx was never searched.
   - Delete the claim or re-run the search.
3. **The "0 hits" freshness claims can't be audited.**
   - A.17 found 97 raw external name hits and 14,079 external content hits.
   - The cut down to "0 non-hex / 0 JSON-seed / `DESIGN.md` only" happened in the script that wrote `freshness_seed_audit.json`, which is not in the bundle.
   - Archive that script together with per-category counts for all 14,176 hits.
   - Matching only `"seed": N` catches one way of writing a seed. Instead:
     - walk every JSON recursively and collect every integer, including list items, under any key containing `seed`;
     - grep for `range(` sweeps that would cover a block without naming it.
4. **A.7 measures an offline proxy, not "real organisms".**
   - It simulates an isolated 2-unit Stuart–Landau pair with symmetric excitability. The cue is matched to `k0`, which favours unit 0 and therefore biases the test *against* finding w0≈0.
   - Relabel it as a proxy and add the live evidence: the 8 KG16 homes give r0 ≈ 0.48–0.51 from `abs_w0`/`abs_w1`.
   - UNVERIFIED: whether the census `k0`/`k1` include the per-unit `key_weight`. That field has shape 2×registers, is learned, and moves according to C6, so it is the most plausible way the symmetry could break. If it isn't included, recompute with it.
5. **A.12 is stated too broadly.**
   - It ran one seed and only the life part, scored against **`monopole`'s** controls, which were not re-run under the dead bell.
   - It has no manipulation check: report |bank| at the end of the dead-bell life.
   - "Only `leak_eval` shifts" is false: `B_after_B` also fell from 1.000 to 0.986.
   - Relabel it as "life-part rungs insensitive on seed 101", or re-run `controls_101` under the dead bell (about 90 s).
6. **"Zero Hardcoded Literals" is false.** These are still literals in the f-string: `L36963`, `review.md L50`, `frozen_A` "100.0%", "100% coverage on 134 lives", "17 presentations", "768/384", Holm floor "1.0000". Either derive them from data or drop the heading.
7. **A.6 is a keyword heuristic.**
   - Any line containing `"abs("` is classed as amplitude-only.
   - 19 lines are unclassified.
   - Aliases are invisible: in `b = sub.bank_state; … np.angle(b)`, the second line doesn't match the regex.
   - Label it as heuristic. Hand-classify all 75 lines, plus any consumers in `studies/`, `run_probe` and `read_cert`, with a column for which flag gates each one.
8. **A.10.**
   - The SD_Δ subset (min ≥ 0.85, excluding the F107 crash) was chosen after seeing the data; disclose that.
   - Its groups are mostly `write_keys="all"`; only KL32 (P=512) uses `"none"`.
   - The P=4 placebo runs at chance level. It shows that decisions survive ULP noise over 64 sequences, but it does not calibrate SD_Δ. Don't cite it as support for the margin.

---

## 2. Traps to settle before writing `bank_target`

1. **E1. No default value on the njit argument.**
   - In both `_steps` and `_steps_fast`, make it a *required* positional argument. With a default, any call site you forget silently runs `monopole`.
   - The alternative is separate dispatchers, which leave the `monopole` source byte-unchanged.
2. **E2. One source of truth, and every construction path covered.**
   - Store `bank_target` on `Substrate` only, set from config at construction.
   - Assert the code on every organism that gets built: Gate life, frozen and shuffled controls, the R3 restart, `evaluate_copy`, the eval-null passes, and the `read_cert` replay.
   - A.12 shows why: Gate scoring mixes life and control organisms.
3. **E3. Strict validation.**
   - An unknown `bank_target` value must raise an error.
   - The config loader must reject unknown keys. A typo such as `bank_targt` would otherwise produce identical `monopole` twins, which B1 would then report as a false FAIL.
4. **E4. Config-tag and hash compatibility.**
   - If tags like `FCXP0KSL` are derived from the config dict, adding `bank_target="monopole"` changes them and breaks lookups of the `d1244`/`d1233` references.
   - Omit default-valued keys from the tag computation, and test it.
5. **E5. Old pickles.**
   - Default to `monopole` only when loading pre-Part-B artefacts.
   - Part B outputs and `read_cert` must *refuse* a pickle that lacks the attribute.
   - Keep A.8's mismatch case as a negative-control test: it must raise an error or return False.
6. **E6. Live r0 logging is missing from the spec, but B1(ii) needs it.**
   - After each lit-home presentation, log `|w0|²` and `|w1|²` from the Python side.
   - Verify that the pickle SHA is the same with logging on and off.
7. **E7.** Lock `KERNEL="exact"` and abort any run that uses `fast`.
8. **E8. Identity at the confirmatory scale.**
   - Every default-OFF identity check so far ran on a small config: smoke d4, Gate, KG16 d16.
   - Add a prefix identity check, parent commit vs new commit, on the exact Cohort-1 config: depth 32, the P=256 schedule, nulls, `PROBE_CERT`, `PROBE_FINAL_PKL`.
9. **E9. Arm-wiring check.** Same-seed arms must differ in `bank_state`. If they are identical, abort.
10. **E10.** Give the analysis script an `--exposure-only` mode that prints the counts and nothing else.
11. **E11.** Rename `read_cert`'s "C6" field in B3; it collides with audit item C6. The A.8 dry run never reported that field, so add it.

---

## 3. Fixes to the §7 decision rules before locking

- **S1. The B2 Student-t bound fails whenever either arm crashes.**
  - Worked example: seven Δ ≈ 0 and one *`monopole`* crash at Δ = +0.72 give mean +0.09, SD 0.255, and a lower bound of −0.081. That is a FAIL caused by the baseline arm.
  - The stored converged d32 lives had 1 crash in 44. With 16 lives, P(at least one crash) ≈ 31%.
  - Fix: make the primary test an **exact one-sided sign-flip test on Δᵢ + 0.020** (minimum p = 1/256). A baseline crash then helps and a candidate crash hurts, which is the right direction. Report the t-bound as a secondary.
- **S2. Failures in the baseline arm must lead to INCONCLUSIVE and seed replacement, not FAIL.**
  - This covers:
    - B4's "40/40 in both arms";
    - `monopole`-arm `replay_identical`;
    - `monopole`-arm nulls;
    - `monopole` NaN.
  - The candidate should FAIL only on a discordant (seed, rung) pair where `monopole` passed.
- **S3. Nulls.**
  - Change them to a one-sided safety bound on the candidate (≤ 0.35).
  - A `monopole` excursion means the assay is invalid for that life.
- **S4. Exposure: say which arm is counted, and lock the numbers.**
  - B1(i) is tested on `unit0`-arm band homes, so N_min must be counted in the `unit0` arm. Assay sensitivity is counted in the `monopole` arm.
  - Replace "e.g." with locked values.
  - Pre-compute P(INCONCLUSIVE) at depth 32. The census δ looks uniform (106/5405 = 1.96% in-band vs 2.0% expected), which gives about 0.8 band homes per life. Then:
    - P(≥ 4 band homes over 8 lives) ≈ 0.87;
    - P(≥ 2 collapsed `monopole` homes) ≈ 0.89 at the census ODE rates.
- **S5. Extension and reserve rules.**
  - Compute nothing except exposure before the extension decision. After extending, evaluate every endpoint on all 16 pooled lives. A second exposure failure means a final INCONCLUSIVE.
  - Keep a replacement block (`2817–2824`) separate from the extension block, so replacements don't use it up.
  - Add a Gate reserve (`2609–2616`).
  - Include all of these blocks in the lock-time grep.
- **S6. B1(i) is weak evidence at this sample size.**
  - 0 failures out of n band homes bounds the per-home failure rate at 1−0.05^(1/n): 53% at n=4 and 39% at n=6.
  - Add an **open-loop swap endpoint**: on every `monopole`-arm band home, run evaluation-only presentations with `bank_target` switched to `unit0`, reusing the C1 phase-tracking machinery. It compares the same home under the same carving, needs no training, and can be pre-registered.
  - Run the same swap now on the 106 stored band homes. That sizes the A4 residual and bounds the per-home failure rate at about 3%.
- **S7. Estimate how often a perfect fix would still FAIL.**
  - The fraction of non-band `monopole` homes with `slow_rel < 0.65` in stored lives is the per-home false-FAIL rate under a perfect fix.
  - Compute P(FAIL | perfect fix) for the whole conjunction and require it to be at most about 20%.
- **S8.** B1(iii): define it either per life or pooled, and calibrate it on the pilot.
- **S9.** "`power` on Cohort 1 if budget allows" leaves a choice open until after the data. Decide in or out at lock time.
- **S10. The A4 residual may have the same cause elsewhere.**
  - The Hopf argument applies to *any* symmetric, phase-equivariant coherent sum of a register's two units, not only the bell target.
  - Grep the readouts (mouth, eval reading) for such sums.
  - If the 0.80–0.84 `eval_rd_rel` residual comes from one of them, B1's `read_rel` bar could fail for a reason this fix doesn't touch.

**A.9 pilot:**
- Choose one seed instead of "106 or 1303".
- Measure `read_cert` wall-clock at P=256; the dry run took about 120 s at P=6.
- Run the frozen analysis script end to end.
- Any threshold you change after the pilot must be logged in the lock along with its reason.

**What already checks out:**
- The `leak_eval` +0.020 margin sits between dev noise (SD of Δ ≈ 0.003) and the dead-bell shift (+0.0335).
- With no crashes, the B2 margin of 0.020 has about 97% power at SD 0.0125, and about 64% at SD 0.025.
- Moving Cohort 1 from 2501 to 2801 was correct.
- Deferring the pacemaker to a 2×2 design was correct.