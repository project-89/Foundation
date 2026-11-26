I worked only from the pasted material. This session has no file tools and plan mode is on, so I changed nothing and couldn't write a plan file. **VERIFY** marks something that needs a grep or a short run in the worktree.

## Verdict: **HOLD**, but a narrow one that you can clear yourselves without a Round 4

- **In-repo `bank_target` code:** still **APPROVE-TO-COMMIT**.
- **What holds:** the PASS side is exact. The three-way rule is right, the per-life caps are gone, and the equivalent-case power is solid.
- **Why I can't lift the hold today.** The "tiny nits" option doesn't fit, because the first problem can move P(FAIL | Δ=0) from about 0.03 to about 0.25.
  1. **The Gate discordance rule isn't calibrated.** All 24 reference Gate lives pass every rung, so the OC can't produce a rung failure. But 0 failures in 24 lives doesn't show that failures are rare. The Round-2 rule "0 of ≥20 → keep zero tolerance" was mine, and it was too weak. 0/20 is quite likely (67%) even at a 2% per-seed rate, and at that rate zero tolerance gives about 0.28 false FAIL by itself.
  2. **The rehearsal's `DEV_FAIL_DEFECT` has no stated reasons.** R13(a) existed to surface harness bugs, so it hasn't passed until each reason is explained.
  3. **The OC JSON can't show it called the locked `decide()`.** It has no script path, no analyzer SHA and no RNG seed.
- Each of these has a pass rule in §3. If they come out as stated, lock and launch without sending it back.

## 1. Repairs R1–R14 and N1–N8

**Clean:** R1 (the Bonferroni level 0.05/6 is reachable at n=8, since 1/256 = 0.0039), R2, R7, R12, N3, N4, N6 and N8. N4 also closes the `seed_rungs` format question, because the rehearsal used it. Also clean: the rewritten D1 note, the D4 path, the freshness adjudication, and the S6 reproduction through the imported function. The rehearsal's law traces are pure, {0} and {1} including the cert, which is good evidence that the law reaches every `_run` call.

| Item | Status | Note |
|---|---|---|
| R3 | Code right; **claim text wrong** | (a) The prereg still claims read hygiene "shows no inferiority beyond 10 pp". That wording came from my Round-2 §5, and it is false under the safety-only design. Fix in T1 below. (b) The R3 test vector passes NI anyway (p_ni = 3/256), so it doesn't show that safety endpoints are left out of PASS. `decide()` is right by inspection. Use `[-0.10,-0.11,-0.09,-0.10,-0.12,-0.08,-0.10,-0.10]`: the shifted sum is 0, the endpoint is inconclusive, and the verdict must still be PASS. |
| R4 | Done; one note | **B1(ii) can never fire on its own.** Its second condition (`pc_rel` < 0.65 or non-finite) is the CL-all failure test on the same homes, so it adds no independent failure. Label it descriptive. The Gate rung rule is M2. |
| R5 | See §2 | — |
| R6 | Correct by inspection, **never executed** | Dev mode skips the dirty-tree, ancestor and allowlist checks, and R13(a) ran only in dev mode. See M4. |
| R8 | Done, with two analyst choices left open | (1) `--extension-active` can still be chosen after exposure was already met. (2) Replacement seeds can skip gaps: if 2817 is absent, 2818 is used. |
| R9 | Partial | The analyzer assigns the locked env but doesn't first clear other inherited `ORGANISM_*`/`NUMBA_*` variables. Its B1 probes also compile into the default numba cache, so the N5 concern applies to them too. |
| R10 | Partial | (1) `runtime_record.git_head` (C1) and `partb_env.git_commit` (C2) are recorded but never checked. (2) `per_cue`/`eval_reps` are compared with `gate.PER_CUE`/`gate.EVAL_REPS`, which is circular: compare with the literals 96/24. (3) **VERIFY** that `LOCKED_COHORT2_FCXP0KSL_CFG` equals the `config` field of one d1244 Gate life JSON. |
| R11 | Mostly | (a) A wrong law trace on the candidate arm raises `HARNESS_ERROR`. That is miswiring, so it should be `FAIL_DEFECT`, as R11 said. (b) With `n_valid = 0`, or a monopole life with no finite non-band context median, S8 returns `FAIL_DEFECT`. The first should be INCONCLUSIVE; the second should mark the baseline invalid. (c) An exception in the candidate-side probe crashes the analyzer instead of returning `FAIL_DEFECT`. (d) E9 (identical arms): the prereg says `FAIL_DEFECT`, but the code raises an uncaught `RuntimeError`. Make the code match the prereg. |
| R13(a) | Ran; reasons not checked | See M1. |
| R13(b) | Not run | It is still the only possible data on candidate-trained bodies at full scale (§2). |
| R13(c) | 8/8 | Gaps: the R3 vector above, and no test of `verify_git_lock` in confirmatory mode. |
| R14 | Done; **VERIFY** the scope | The prereg note covers `organism/*.py` and `scale/` only. The study also imports `studies/d1213_law`, `d1215_homeostasis`, `d369_history`, `d378_long` and `d388_vocab`. Run `git diff --stat f7b67e93c 9ffc3172d -- experiments/lm_core/` and confirm it is empty. |
| N1 | Claimed | Record the `grep -c "def __post_init__"` output in LEDGER. |
| N2 | Half done (off the study path) | `EventOrganism` keeps the default `"monopole"`, so `hasattr` is always True. The guard is dead code, and its comment ("no silent fallback") is wrong. Use a `None` sentinel or fix the comment. |
| N5 | Launcher done; analyzer not | See R9. |
| N7 | Mostly | Claim wording; see T1. |

## 2. Joint OC (`joint_oc_decide_v3.json`)

**What holds**
- **Criterion 2 is met.** The largest P(PASS | Δ=−m) is 0.050, on B4 `train_success_B`. The Monte Carlo SE is about 0.0035, and the sign-flip test is exact, so the true value is at most 0.05.
- **Criterion 3 is met and robust: 0.971.** Even if the arms were unpaired, every NI endpoint sits about 6 or more SEs inside its margin. The shortfall is essentially B1(i-CL-ctx): about 1.7 band context homes × the 0.018 null rate ≈ 0.03. That matches the OC's 0.029, which suggests the OC handles that term as described.
- **Criterion 1 is met only under the resampling model:** 0.029, upper 95% ≈ 0.034.

**Gaps**
- **Provenance.** Nothing in the JSON ties it to the locked `analyze_partb.py`.
- **The Gate rung term is zero by construction.** A Jeffreys predictive on 0 failures in 24 lives gives these chances of unit0-only rung failures among 16 seeds:
  - at least 1: about 0.22;
  - at least 2: about 0.07;
  - at least 3: about 0.02.
- **Candidate-trained bodies are assumed, not measured.** The CL-all, CL-ctx and S8 null rates for a working candidate are borrowed from monopole-trained bodies, because no full-scale unit0 body exists yet. The prereg should say so, or you can run R13(b).
- **Safety endpoints.** P(PASS | Δ=−0.20) ≈ 0.46. That is what safety-only means at n=8, and the claim text has to say it.

## 3. Before the lock

### Must do (each has a pass rule)

- **M1. Rehearsal reasons.** List `defect_reasons` and `inconclusive_reasons` for both DEV verdicts.
  - **Pass if** each reason comes from dev mode or reduced P: immature homes at P=16, or a Gate run with n=1.
  - **Otherwise:** if any reason would recur at P=256 (S8 pooled None, r0 missing, `ctx_rd_energy`, a cert failure, a crash path), fix it and rerun R13(a).
- **M2. Gate rung calibration.** For each rung, take its continuous statistic and threshold from the 24 reference lives, and find the smallest margin in pooled SDs.
  - **Option A:** if every rung clears its threshold by at least 4 SD, keep zero tolerance and put the margin table in the prereg.
  - **Option B, otherwise:** lock "FAIL_DEFECT if at least b unit0-only rung failures". Choose the smallest b for which an OC run, with the per-seed failure rate drawn from Beta(0.5, 24.5), keeps P(FAIL | Δ=0) ≤ 0.05. Expect b = 3 or 4. Report every rung failure either way.
- **M3. OC provenance.**
  - Add these fields to the OC JSON:
    - the OC script's path and SHA-256;
    - the analyzer's SHA-256, which must equal the locked file's;
    - the RNG seed and the numpy version;
    - a short model description: paired or unpaired, how −m is injected, and how the B1, S8, cert and rung terms are drawn.
  - Commit the script with the lock.
  - Regenerate the OC after any edit to `decide()`, including M2 and the R11(b) fix.
- **M4. Exercise the confirmatory git path.**
  - **Lock test:** in a temporary repo, test `verify_git_lock` in confirmatory (non-dev) mode:
    - lock commit plus an allowlisted commit → passes;
    - any other file changed → fails;
    - an untracked file → fails.
  - **Ledger path:** **VERIFY** with `git ls-files '*LEDGER*'` that the ledger is `LEDGER.md` at the repo root. If not, the Stage 3 commit will lock you out of Stage 4.
  - **Clean tree:** run the analyzer once, then confirm `git status --porcelain` is still empty, since `__pycache__` and numba `.nbi`/`.nbc` files may be written. The simplest fix is to set `sys.dont_write_bytecode = True` and `NUMBA_CACHE_DIR` (the study-private exact cache) at the top of the analyzer, before any imports.

### Fold into the lock commit (no review needed)

- **Prereg text:**
  - **T1:** "Read hygiene: inferiority beyond 10 pp was not detected. This is a safety test at α=0.05/6, which at n=8 catches a 20 pp deterioration only about half the time. Non-inferiority is not established. Point estimates and 95% CIs are reported."
  - **T2:** B1(ii) is implied by CL-all and is descriptive.
  - **T3:** State how E9 is classified, matching the code.
  - **T4:** The candidate-body null rates are assumed, unless R13(b) is run.
- **Close the analyst choices:**
  - in confirmatory mode, refuse any `--gate-discordance-mode` other than the locked one;
  - allow `--extension-active` only if the exposure JSON committed at HEAD shows `exposure_met == false` and `target_n == 8`;
  - require `--exposure-json` to be the locked path, and drop `extra_allowlist`.
- **Code fixes:**
  - R11 (a)–(c), plus the E9 fix in (d);
  - R10: check git head (the lock commit or an allowlisted descendant) on both cohorts, and compare with the literals 96/24;
  - R9: pop inherited variables by prefix before assigning;
  - R8: require contiguous replacement seeds, and cross-check the manifest (every launch has a file, and every file used has a `completed` event);
  - store non-finite fingerprint values as `None`, because NaN ≠ NaN after a JSON round trip and would raise a spurious `HARNESS_ERROR`;
  - replace the R3 test vector.

**Send it back to me only if** M2 forces a rule under which P(FAIL | Δ=0) stays above 0.05, or M1 turns up a full-scale harness bug that changes `decide()`. Otherwise make the single lock commit and launch as written: the Gate (n=16) first, and Cohort 1 only on `GATE_PASS_PROCEED_TO_COHORT1`.

**Recommended but not required:** R13(b), the full-scale unit0 life on seed 1303 (about 10.3 CPU-h). It is the only way to see the candidate-body B1 and S8 behaviour before seeds are spent.