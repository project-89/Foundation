# Round-2 pre-lock sign-off: Mute-Home Part B (`bank_target = unit0_phasor`)

I worked only from the material you pasted. This session has no file tools and plan mode is on, so I changed nothing and couldn't write a plan file. Items marked **VERIFY** need a grep or a short run in the worktree.

## Verdict

- **In-repo `bank_target` code: APPROVE-TO-COMMIT.** All seven code repairs are in and tested. One condition remains: the evidence was produced on `f7b67e93c`, but the lock commit will sit on `9ffc3172d`. Re-run the cheap identity checks on the merged tree first (R14).
- **Prereg lock and staged launch: HOLD (narrow).**
  - **What holds:** the PASS side is sound. An equivalent-or-worse candidate can't PASS more often than α allows, and stopping at the Gate doesn't change that.
  - **Blocker 1 (FAIL calibration):** the FAIL side is not calibrated. My estimate is that the draft rules return FAIL about half the time when the candidate is exactly equivalent. Two of the causes are rules I proposed in Round 1.
  - **Blocker 2 (pipeline):** three faults would stop the study partway through (R6, R7, R9).
  - **What lifts the hold:** the repairs are specific and mostly small. Once they're in and a regenerated joint OC table meets the numbers in §5, a diff check is enough. No full Round 3 is needed.

## 1. Code repairs C1–C7

| Item | Status | Note |
|---|---|---|
| C1 | Done | Branches are now explicit `==0/1/2` and raise otherwise. The test hits both kernels and checks the message. |
| C2 | Done | Covers the Gate life and controls, plus `run_probe` (checkpoint, eval, shuffled, frozen, pickle, cert replay). The `len > N` checks catch an unpatched call path. D3 confirms it at full Gate scale. |
| C3 | Done | The arms can't collide. Only monopole is left out of tags, and launcher file names carry the arm. The numba cache is keyed by signature, and the law is a runtime argument. |
| C4 | Done | No guard relies on `assert`; 9/9 pass under `-O`. |
| C5 | Done | `__code__` identity is asserted. |
| C6 | Done, **N1 VERIFY** | The test proves no *later* `__post_init__` overrides the new one. It can't show the new one didn't silently replace an *earlier* one. `grep -c "def __post_init__" substrate.py` should return 1. |
| C7 | Done, **N2 VERIFY** | `bench.py` is fine. `event.py` uses `getattr(eo, "bank_target", "monopole")`. If `eo` is not an Organism, or is built from one without copying the law, that default brings back the silent fallback. Read the law from the source organism, or drop the default. |

Remaining code points. None of them blocks committing code that is off by default.

- **Cohort 1 has no full-scale law trace.** C2 ran at K=4, d=1, P=2, R=16.
  - Some paths only fire at scale: recruitment with 128 registers, splits, a substrate rebuilt inside an eval copy.
  - The final-pickle attribute check and E9 would miss a silent monopole fallback inside an eval copy.
  - Fix: when `PROBE_LAW_TRACE=1`, `run_probe` wraps `dynamics._run` and writes a count of codes into the run JSON. The analyzer then requires exactly `{code}` for each arm (R10). The cost is one dict lookup per `_run` call.
  - VERIFY: grep `Substrate(` for constructions that would default to monopole. `dataclasses.replace` copies the field, so it is safe.
- **`run_probe` swallows cert exceptions.** It catches the error, prints it and exits 0 with no cert. The analyzer then FAILs the candidate. That is right when the candidate arm's cert is missing and wrong when the monopole arm's is (R11).
- **N3 `PROBE_FINAL_PKL`.** Only strings like "1" or "true" are rejected, so `"0"` becomes a file path. More important, `read_cert` always loads `<run>.final.pkl`, wherever `PROBE_FINAL_PKL` pointed. When `PROBE_CERT` is on, require the two paths to be equal.
- **Smaller points:**
  - The `bank_target` expression in `_run` is correct but convoluted. `substrate_bank_target(substrate, allow_legacy_default=not (use_bank and bank_channel > 0.0))` does the same thing.
  - The dataclass default leaves a class attribute, so `getattr(legacy_sub, "bank_target")` returns `"monopole"`. Every guard that matters reads `__dict__`; keep it that way.
  - I didn't see `test_twin.py`. The E5 call sites in other studies are still not listed.

## 2. Evidence: D1–D4, S6, D3, freshness

- **D1: resolved in substance.** The mismatch is `None` against computed controls, and trained eval matches in all three arms. But the explanatory note contradicts itself. It says KG16 called `evaluate_copy(eval_nulls=True)`, then lists None/None for both arms. Rewrite it to say which Part A dev results, if any, report unit0 controls, and under which law they ran.
- **D2: resolved.** The ignore lists are published, and they don't hide eval, the controls, stats or the Gate metrics.
- **D3: holds.**
  - At full Gate scale on seed 101, all 30,957 + 12,087 calls used code 1.
  - R1–R5 pass in both arms.
  - The arms differ in `B_pre`, `chain_in_life`, `revision`, `routing` and the shuffled controls.
  - This was my main open worry about Cohort 2, and it is closed.
- **D4: resolved for one life.**
  - A32l_1303 matches the locked config and used the legacy opt-in.
  - Three different files in your roots are called "A32l_1303" (N8), so record which path you checked.
  - The margins rest on all eight d1244 lives A32l_1301–1308. Confirm all eight match the locked config.
- **S6: resolved.**
  - The d1354 PK lives used `pacemaker=64`, so they are excluded.
  - All 36 in-scope homes reproduce bit-exact (15 of them at d=32).
  - Normalising each home against its own power_ceiling probe removes the role artefact I flagged. Under unit0 the minimum is 0.889 (0.903 at d=32) against a 0.65 bar. Monopole collapses on 23 of 36.
  - VERIFY that the reproduction imported the frozen `_probe_band_homes_isolated` and not a copy.
  - S6 still checks the implementation and the cause, not efficacy. The claim text should keep saying so.
- **Freshness 2617–2624: holds.**
  - There are no JSON or filename hits.
  - The five code hits are a `range(2601, 2617)` upper bound and a t-critical value.
  - Record that adjudication, because the JSON still says `all_clean: false`.
  - Use the same list of roots as the v2 audit.

## 3. Statistics

### What holds
- **The PASS rule is intersection-union.** Each NI endpoint is an exact level-α sign-flip test, so P(PASS | Δ = −m on any one endpoint) ≤ α. Your table shows 0.040–0.056, which is Monte Carlo noise around 0.05.
- **The A1 NaN fix is correct.**
  - Non-finite input returns early.
  - The unflipped arrangement always counts, so ge ≥ 1.
  - Ties are handled: an all-zero harm vector gives p = 1, and an all-equal NI vector gives p = 1/256.
- **Exposure-only mode computes no unit0 efficacy.**
- **Running the Gate first and stopping on failure can't raise P(PASS).** Cohort 1's design doesn't depend on Gate data.
- **The exposure redesign works** (about 99.8% at n=8). The Monte Carlo rule leaves out the analyzer's third criterion, at least 2 collapsed monopole homes. At the d=32 collapse rate (8 of 15) that costs little, but recompute it with the actual rule.

### Blocker: the FAIL arm is miscalibrated
These rules fire even when the candidate is exactly equivalent (Δ = 0 everywhere):

| Source | Basis | P(fires) |
|---|---|---|
| Harm tests, 6 endpoints at α=0.05 each | Your rows: P_FAIL_harm 0.043–0.052 | ≈0.25 combined |
| Per-life c6 cap ≤0.20, n=8 | Log-normal fit to the 8 A32l values: 5.6% per life | ≈0.37 |
| Per-life certified floor ≥0.75, n=8 | Same fit: 2.7% per life; correlated with c6 (A32l_1306 is the outlier in both) | ≈0.20 |
| S8 per-life ±20%, n=8 | 0.55% of archived pairs exceed it | ≈0.04 |
| Gate rung discordance, zero tolerance, n=16 | 1−(1−p)^16, where p is the per-seed rung failure rate | 0.28 at p=0.02; p is unknown (only 5 lives observed) |
| B1(i-CL-ctx), B1(ii) | — | not calibrated |

Taken together, P(FAIL | equivalent) is around one half before the Gate term. P(PASS | equivalent) is about a third. These are independence-style estimates; a joint resampling will move them, but not to safe levels.

Your table already shows the first row. For B2, P_PASS 1.000 + P_FAIL_harm 0.048 + P_INCONC 0 adds up to 1.048, because a harm finding and an NI pass can happen together. So at the verdict level, each endpoint passes with probability about 0.95, not 1.

Two of these rules are mine.

- **R1: the harm rule.** In Round 1 I defined FAIL as "one-sided upper bound on Δ below 0".
  - That gives roughly α of false FAIL on every endpoint.
  - It also labels a non-inferior candidate FAIL when it is detectably but negligibly lower. Example: B2 deltas of −1/384 on six lives and 0 on two give p_harm = 4/256, so FAIL, though the drop is 0.002 against a 0.02 margin.
  - The right rule is the standard three-way one. PASS when the lower bound is above −m. FAIL_inferior when the upper bound is below −m, which is `p_inf = _signflip_p(-(d + margin))` compared with 0.05/k across the k NI endpoints. INCONCLUSIVE otherwise.
  - FAIL is a union claim, so it needs the multiplicity correction that the intersection-union PASS rule doesn't.
  - Under Δ = 0 this fires with probability close to 0, and PASS and FAIL can no longer both happen.
- **R2: the per-life caps.** I also suggested a per-life cap at the archived maximum. As a zero-tolerance rule, that was wrong.
  - With 8 exchangeable reference lives and 8 new ones, the chance that some new life beats the reference maximum is exactly 1/2.
  - Your headroom (0.176 → 0.20, and 0.202 → 0.25 for the uncertified share) only brings that down to the 20–37% above.
  - Eight lives can't pin down these tails. A cap tuned to 1% family-wide false FAIL would put the c6 cap near 0.97, which is meaningless.
  - Drop both caps as FAIL triggers, and report each life's value against the archived range.

### B3 margins (R3)
- **σ_Δ comes from 8 lives.** The 95% interval on an SD with 7 degrees of freedom runs from 0.66× to 2.04× the estimate. Your wider 54-cert pool gives σ_Δ of 0.131 and 0.2015. At those values, your own table puts P(PASS | eq) at m=0.10, n=8 at 0.60 and 0.34.
- **m = 0.10 was chosen for power, not relevance.**
  - The c6 baseline mean is 0.059 (median 0.023). NI at 10 pp allows a candidate mean near 0.16, nearly three times the baseline.
  - For certified, the 4.7% uncertified rate could rise to 14.7%.
  - A PASS at that margin says little more than "no large regression".
- **Recommendation:**
  - Keep `share_no_filler_lit` as the B3 NI endpoint.
  - Make `share_other_lit_at_end` and `share_certified` safety-only endpoints. They FAIL under the R1 rule; otherwise you report the estimate and its CI, and PASS doesn't require them.
  - The alternatives are n=16 for Cohort 1 (+165 CPU-h; about 0.99 at the A32l σ, about 0.5 at the wide σ), or keeping NI at n=8 and accepting P(PASS | eq) of about 0.75 at best.

### Zero-tolerance rules that need a null rate (R4)
- **S8 per-life ±20%:** fail only if 2 or more lives exceed it, or widen the band to 0.25. Keep the pooled ±10%.
- **B1(i-CL-ctx):** in the 14 archived pickles, measure how often non-band context homes have `slow_rel` or `read_rel` below 0.65. That rate is the false-FAIL chance per band context home for a candidate that works.
- **B1(ii):**
  - The rule takes the minimum r0 over hundreds of presentations and pairs it with live `slow_rel`, which is normalised to context homes.
  - It runs on every carved home. Filler and target homes sit low on that scale because of their role (the same artefact you removed from S6), so it can fire on a healthy filler.
  - Restrict it to band homes, use the 5th-percentile r0, and normalise against the same home or a matching role.
  - It has no calibration at all until a candidate life with r0 logging exists (R13b).
- **Gate discordance:**
  - The rule is lopsided: when monopole fails a rung the seed is replaced, but when unit0 fails one the study FAILs.
  - Estimate the per-seed rung failure rate from 16–24 monopole Gate lives on non-confirmatory seeds (about 1.5–2 CPU-h).
  - If it is 0 out of at least 20, keep zero tolerance. Otherwise use an exact one-sided McNemar test over the fixed 16 primary seeds, and replace seeds only for crashes.
  - Also run unit0 on dev seeds 102–104 (about 15 min). That replaces the B4 σ_Δ taken from n=4, whose SD interval runs from 0.57× to 3.7×.

### Gate-first staging
- **False PASS:** the staging is airtight.
- **False FAIL:** it is not. The Gate carries two harm tests (about 10% together) plus the discordance rule.
- **Stop rule:** stop if the Gate is FAIL or INCONCLUSIVE (R7). Either one makes an overall PASS impossible, so the 165 CPU-h of Cohort 1 could only add information about harm. As drafted, an INCONCLUSIVE Gate still launches Cohort 1.
- **No Gate-only scoring:** the analyzer has no Gate-only mode. `--cohort1-dir` is required, and it exits when there are no Cohort 1 runs. So Stage 2 can't be scored as written.

## 4. Analyzer, launcher, prereg

**Blockers**
- **R6. The git lock contradicts your own staging.**
  - Stage 3 commits the exposure JSON and the LEDGER line, which moves HEAD.
  - At Stage 4, both the analyzer and the extension launcher require HEAD == lock commit, so they refuse to run.
  - The only bypass is `--dev-dryrun`, and it also turns off the exposure lock, the convergence filters and the discordance check, and adds dev seeds.
  - Instead, accept HEAD when all three of these hold:
    - the lock commit is an ancestor of HEAD;
    - `git diff --name-only <lock> HEAD` touches only an allowlist (LEDGER.md and the exposure JSON path);
    - `git diff --quiet <lock> HEAD -- <code, analyzer, launcher, prereg>` succeeds.
  - Stamp dev-mode verdicts `DEV_` so they can't be mistaken for confirmatory ones.
  - Put run outputs and the numba cache outside the repo, or the tree goes dirty after the first launch.
- **R7. No Gate-only mode and no stop rule** (see §3). Also:
  - require every primary Gate seed to have a monopole attempt;
  - refuse `--cohort2-target-n` overrides, since choosing 8 or 16 after the fact picks a subset;
  - raise if the Gate directory is empty. A wrong path currently yields INCONCLUSIVE without warning.
- **R8. n is still not fixed.**
  - The analyzer uses every pair it finds across the primary, extension and replacement seeds.
  - Use exactly the first 8 baseline-valid seeds, in the order primary → replacement. If the committed exposure JSON calls for the extension, use the first 16, in the order primary → extension → replacement.
  - Every primary seed must have been attempted. Files for any other locked seed are an error.
  - As written, n can reach 24, and above 20 the sign-flip routine raises.
  - In full mode, also check the committed JSON's `valid_seeds` and git head, not just the fingerprint.
- **R9. The analyzer's environment isn't locked.**
  - `_probe_band_homes_isolated` builds the world from `HISTORY_VOCAB` in the analyst's shell. A different vocab gives different cue vectors, and the B1 numbers change silently.
  - The fingerprint check can't catch it, because exposure mode and full mode run in the same shell.
  - The kernel likewise follows whatever `ORGANISM_*` variables the shell has.
  - Before importing `lm_core`, hard-set the locked env (assign it, don't use `setdefault`), enforce E7, and raise if the run JSON's recorded environment disagrees.

**Major**
- **R10. The run records (provenance) are optional.**
  - The env comparison only runs `if "partb_env"` is present in both arms, and nothing checks the shared config against the locked one. So a pair that was run at the wrong P, or outside the launcher, passes.
  - Cohort 2 has no config comparison at all. `config` is in the E9 ignore list, and `--gate-base-cfg-json` can differ between invocations.
  - `run_probe` should write its own runtime record:
    - resolved KERNEL, SPARSE and NOISE_THREAD;
    - `sys.flags.optimize`;
    - numpy, numba and llvmlite versions;
    - `platform.machine()`;
    - git HEAD;
    - the law-trace counts.
  - The analyzer should require that record and check:
    - `extra` equals the locked dict plus `bank_target`;
    - P=256, K=8, d=32;
    - the Gate config, `per_cue` and `eval_reps` against the d1244 job (the launcher currently passes neither).
  - The launcher should:
    - clear inherited `ORGANISM_*`, `PROBE_*`, `HISTORY_*`, `NUMBA_*` and `PYTHONOPTIMIZE` variables;
    - refuse to overwrite existing artifacts;
    - copy each child's output to `<run>.log`;
    - keep an append-only manifest;
    - drop `--per-combo` and `--gate-base-cfg-json` in confirmatory mode;
    - make `law_trace_codes` required for the Gate.
- **R11. Errors are blamed on the wrong side.**
  - When the monopole arm's cert or artifacts fail, the candidate currently FAILs, and `extract_homes_from_life(pm)` crashes the analyzer outright. Treat these as baseline-invalid and replace the seed.
  - Config or provenance mismatches should abort as HARNESS_ERROR, not FAIL.
  - Candidate exceptions, NaN or miswiring stay FAIL_DEFECT.
  - With the exact kernel and fixed seeds, a rerun reproduces the same result, and a deterministic crash just recurs. So the prereg can allow re-running any killed job freely, as long as the manifest logs it.
- **R12. A6 is only half done.**
  - Role now comes from pos==0 wins, but `modal_cue` is still the overall modal cue.
  - A context home that also wins filler presentations gets a filler cue. The `ctx_rd_energy[...]` lookup then misses, `read_rel` becomes NaN, and B1(i-CL-ctx) FAILs on exactly the homes it exists to check. The isolated probe also presents the wrong cue.
  - Use the modal pos==0 cue for context homes.
  - Raise if `ctx_rd_energy` is empty, because a `train_rd` shape mismatch makes every `read_share` NaN.

**Minor:** N1 and N2 from §1, N3 from §1, and:
- **N4 Gate leak lookup:** `.get("eval", {})` crashes on None, and a schema mismatch gives NaN, which scores FAIL. The rehearsal will settle it. Also VERIFY the input format `gate.seed_rungs` expects.
- **N5 numba cache:** use a fresh, study-private `NUMBA_CACHE_DIR`, pre-warmed with the exact kernel only. `_steps` and `_steps_fast` share one `py_func`, and I can't rule out the on-disk cache mixing their entries.
- **N6 extension trigger:** base it on the monopole-side counts only. Right now the candidate's band-home counts also feed it. The effect is negligible at a 0.2% trigger rate, but cleaner.

**N7 Prereg text:**
- Change "≥8" to "=8 or =16".
- Change the B4 wording: it says the law trace is checked, but the code leaves it optional.
- Move Stage 1 before the lock.
- Add:
  - the stop-on-INCONCLUSIVE rule;
  - the descendant-commit rule;
  - where outputs and the cache live;
  - the manifest;
  - the exact analyzer invocation.
- Make σ for `no_filler` match: the prereg says 0.00259 and the table says 0.0031.
- Fix the claim wording.
  - B1(i-CL-all) is an isolated probe on candidate-trained bodies, not a live closed-loop test.
  - The live check, B1(i-CL-ctx), expects only about 1.7 homes at n=8 and often gets 0–1.
  - Claim live closed-loop rescue only if m ≥ 3, and always report m.

**N8 Archive hygiene:**
- 16 of the 54 cert records are duplicates.
  - `id_budget` relabels standin and allhold runs with new seeds (1301–1308) and a new P (256 instead of 512).
  - KL32_105_t5 and KL32_106_t4 each appear three times.
  - "A32l_1303" names three different files.
- This doesn't affect your margins, which correctly use the eight distinct d1244 lives.
- But `exact_in_scope_oc.json` lists no inputs. Pin every calibration input by path and SHA, and remove duplicates from the 33-life and 14-pickle sets.

## 5. Final verdict

**In-repo `bank_target` code: APPROVE-TO-COMMIT**, on the merged tree, after R14:
- Diff the runtime files between `f7b67e93c` and `9ffc3172d`.
- If any differ, rerun:
  - the 9 tests, with and without `-O`;
  - the P=2 smoke105/kg16 identity check against the new parent;
  - a Gate-101 law trace.
- Update `parent_commit`, rename d398 → d402, and grep for stale paths.

N1, N2, and the `run_probe` record and law-trace hooks can go into the lock commit.

**Prereg lock and staged launch: HOLD (narrow).** It lifts when all of these are done:
1. R1–R4 are in the analyzer, ideally with the decision logic moved into a pure `decide()` function.
2. R6–R12 are done.
3. The R13 rehearsal is done:
   - (a) Required: a reduced-P pair (for example P=16 on seed 105) and Gate seed 101, both arms. Run them through launcher → exposure-only → full → Gate-only, in dev mode.
   - (b) Recommended: the full-scale unit0 life on seed 1303, run before the lock. First record the frozen margin table's SHA in LEDGER. Use it only to fix harness bugs and to see how B1(ii) and S8 behave under the candidate.
   - (c) Analyzer unit tests on synthetic records: NaN, a missing arm, duplicates, a config mismatch, ties, inferiority, and the n cap.
4. R5: a regenerated OC JSON from a joint simulation. It should resample whole lives, with duplicates removed, and call `decide()` so the table matches the code. It must show:
   - P(FAIL | Δ=0 on all endpoints) ≤ 0.05;
   - P(PASS | Δ=−m on any one NI endpoint) ≤ 0.05;
   - P(PASS | equivalent), reported for you to accept. I recommend at least 0.8; R3's safety-only option gives about 0.9–0.95.

Send me the analyzer diff, the prereg diff and the new OC JSON, and I'll check them against these numbers. If the regenerated table misses one of them, that is when another full review is needed.

**What a PASS would then support:**
- unit0 removes slow-bell collapse open loop (k homes) and in isolated probes of candidate-trained bodies (k′ homes);
- live closed-loop rescue, only if m ≥ 3;
- recall, filler isolation and Gate behaviour are non-inferior at a 0.02 margin;
- read hygiene shows no inferiority beyond 10 pp, with the CI reported.

It would not support superiority, any claim that unit0's phase matters as opposed to power_ceiling, configurations outside the locked scope, or that mute homes matter for behaviour.