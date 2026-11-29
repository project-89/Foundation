# Round-2 sign-off audit: Wave 6 Track 6B (`d410_working_context_freeroll`, W_seq v2.4)

## Verdict: PASS-WITH-REPAIRS

The repairs left are two text edits in the claim. No reruns are needed and no third audit round.

- **The science and statistics pass.** Every number I could recompute matches, including the 4 new §5 columns.
- **R1, the blocking check, is closed.** I read both dev scripts myself. They only ever touch seeds 101–105.
- **The other repairs:** R2–R7 and R9–R11 are fully done. R8 and R12 are partly done, and what is left is not blocking.
- **Two statements in the promotable claim are wrong and must be fixed before promotion:**
  - **N1:** "64 seeds", and "`False–340`" in §1. This is a scanner bug.
  - **N2:** "lit to the end of the window on 99/100 rollouts". This was my own Round-1 wording, and it was wrong.
- **Both are edits to `generate_report.py`.** The coordinator can confirm them by diff, checking that the frozen-code, lock and `results_fresh.json` hashes are unchanged.

---

## 1. Round-1 repairs

| # | Status | Evidence and what is left |
|---|---|---|
| **R1** | **Closed** | See the detail below. |
| R2 | Closed | `opposed = losses if positive else wins`, so the 20 negative D→A seeds count as 0 opposed. The claim now says "0 seeds opposite". Nit: the parenthetical "coincide at 2^(1−m)" is unconditional prose. Guard it with `_require(total_opposed_seeds == 0)`. |
| R3 | Closed, but the wording is wrong (**N2**) | Right-censoring is disclosed. Seed 349's quench interval [35.8, 60) is correct: 5×71.16 − 4×80 = 35.8. The exact time can't be recovered from per-seed means. |
| R4 | Closed | The report now covers burst discharge (1.79 against 2.0, peak 4.52), the `(1−clamp(v,0,1))` ramp, the gate confound, and that tests 4–5 measure preservation of d405's clearing. Two nits below. |
| R5 | Closed | Capture is now computed from the ablation records (100.0%, SD 0). "Distinct" and "Max Train-ITI `wc`" are labelled as shared with the intact arm. |
| R6 | Closed | Rail hits and teleports are now summed per seed across the sweep, both ablations, and T2 + T4 for all 3 W3 arms. Coverage is stated, and Hermiticity is qualified. Nit below. |
| R7 | Closed | The §3 table has distinct-home counts per arm. Seed 352's collision (A and C on register 14) is derived from homes `[14, 0, 14, 5]`. Nit below. |
| R8 | **Partial** | All the risky strings and the `-O` record are fixed; details and the leftover literals are below. |
| R9 | Closed | τ = 1/0.075 is now taken from the passive arm's config. Order-based shielding, the finite horizon, and the silent-50 `wc` of 0.781 are all in. |
| R10 | Closed | "Proves" is now "showing". `slow_bell` is out of the ruled-out list. The ablated arm is described as erasure plus capture, at chance. Nit below. |
| R11 | Closed | All 11 tests can now be recomputed from §5 (section 3 below). |
| R12 | **Partial** | 9 parameters are checked by code against d405's `config_default` for W1 active, M5 and M6, and "exact" is gone. Not compared: the **W1 passive** config (the comparator arm) and the mode-5 `refrac_*` homeostat parameters. The claim still calls mode 5 "d405's static-timeout FHN". Add both key sets to `verify_r12_d405_defaults`. Not blocking. |

**Nits:**
- **R4:**
  - "`v_down` … vanishing at v ≥ 1" has the wrong subject: it is `(1 − v_down)` that vanishes.
  - "T2 training-ITI stalls fall mostly in the closed-gate half" is my inference from step counts, not a logged value. Also, T2 sits right at the boundary (about 100–104 tu against a gate opening at about 101). W1 training is the clear closed-gate case. Label it inferred.
- **R6:** `x.get(ck)` followed by `if c is not None` silently skips a missing condition. Use `_require` instead.
- **R7:** collisions are only read from M6's homes, so "across all 3 W3 arms" is never checked arm by arm.
- **R8:**
  - **Now derived from data:** "P/B", register 13, "41.7%", "19/20", "6–12/12", `AMP_MAX`, `pm_units`, the largest Holm p and the seed-349 row. The `-O` byte-identity is now recorded in the manifest.
  - **Still literal:** "`3` unrelated studies" (twice), "`3/3`" and "`5/5`", `g_flux` 0.45, Φ₀ 2.0 and τ_flux 0.50, the `ctx_*` and `wc_*` values in §2, "across all `3` W3 arms", 200-tu, and 25/50 tu. Every one I can check agrees with the data: `dev_proto_w1234.py` M6 uses 0.45/2.0, and `dev_diag_w12.py` uses `wc_clear_rate` 0.033.
  - **Regression:** the Round-1 check `_require(non_distinct_w1_seeds == non_distinct_w1_pas_seeds)` was deleted, but the claim still says the P/B collision holds "in both W1 arms". Restore it.
- **R10:** §2 states capture as a fact ("is captured by a subsequent non-context register"). It is inferred, so write "consistent with".

### R1 detail

- **The dev scripts only use dev seeds.**
  - Both `__main__` blocks call only `(101,102,103)` and `(101..105)`.
  - Neither script parses command-line arguments or contains any number from 341–360.
  - Their hashes (`6c016597…`, `31d99c87…`) match `dev_artifacts_sha256` in the lock.
- **No derived random-number streams collide.** A dev seed plus one offset could equal a fresh seed plus another offset only if the two offsets differ by 236–259. None of the offsets in the dev scripts (500, 700, 77000, 77100, 80000, 90500, 91000, 95000, 95500, 96000+Δ, 98000, 99500 and their 1xxxxx twins) differ by that much. So the dev runs never drew a fresh seed's cue or evaluation streams.
- **The other checks are clean:**
  - `results_dev.json` seeds are `_require`d to equal 101–105.
  - The W_seq studies (d394, d399, d405) and d406–d409 and d411 show 0 overlap.
- **Remaining gaps (not blocking):**
  - **(a) This is the cause of N1.** `_collect_any_seed_key` accepts any key containing "seed". In Python `isinstance(True, int)` is true, so booleans get in, and so do counts such as `n_fresh_seeds`. The printed minimum of `False` proves it. Including extra values can only create false overlaps, never hide real ones, so the 0-overlap result stands. But the count is wrong: the lock's scan found 55 real seeds.
  - **(b) The neighbour scan may be empty.** JSON counts per directory are not recorded. `d411` is untracked and may have no JSON files, which would make its "0 overlap" meaningless. `.py` files outside d410 are not searched. Record the per-directory counts and grep `*.py` in the W_seq and neighbour directories.
  - **(c) The three directories that reuse 341–360 are judged only by name.** These are `d313_fresh`, `d319_context_fresh` and `d400_frobenius_schur_control`. "Earlier" and "unrelated" come from the names; no file-time check was done, although R1 asked for one. The names suggest held-out confirmation runs or algebra controls, not tuning runs of W_seq code, so the disclosure is adequate.
  - **(d)** Seeds stored as strings or as dictionary keys are still missed.

## 2. Recommended checks

- **Clean-cache rerun: done.** The file is present, carries the lock SHA, uses `optimize=0`, and its seed record is bit-equal to the fresh run. But only the filename says the cache was empty. Next time, record `NUMBA_CACHE_DIR` and the starting file count in the determinism JSON and `_require` them.
- **`__init__.py` git check: done.** Both files are now among the 10 checked files.
  - Caveat: an empty `git status -- path` doesn't prove a file is tracked, because ignored paths print nothing. `git ls-files --error-unmatch` plus `git diff --quiet HEAD --` would prove it.
  - Separate confirmation: this session's starting git snapshot (HEAD `0a9d0eb49`) shows no modified or untracked `lm_core` files.
- **`python3` vs `python3 -O`: done.**
  - The manifest records both digests as `9b4ea3d5…`, which equals the `REPORT.md` artifact hash.
  - The `-O` child process reruns every check and prints the report, and the equality is `_require`d.
  - Nit: `REPORT.md` is written before that comparison runs.

## 3. The new §5 columns, recomputed by hand

| Column | Recomputed | Matches |
|---|---|---|
| W1 sweep 30/50 | **Means:** passive 148/320 = 46.25%, active 268/320 = 83.75%. These equal the §2.1 averages. **Diffs:** all 20 positive (smallest is seed 342 at +1/16); mean +37.50 pp, SD 15.443 pp. | ✓ |
| W2 accuracy given exit, intact vs ablated | **Intact:** 98.17% (17 seeds at 100%, plus 80, 91.7, 91.7), SD 4.98. **Ablated:** 42.765%. **Diffs:** all positive; mean +55.40, SD 15.88, CI [47.97, 62.83]. **Exits:** the only allocation that sums to 186 is again 6 for seed 343 and 12 for seeds 341 and 347. | ✓ |
| W2 ablated silent 50 | **Counts:** 132/160 vs 73/160, so +36.875 pp. **Diffs:** tie on seed 360, so 19/1/0; SD 18.794 and CI [28.08, 45.67]. Ablated-arm SD 18.26. | ✓ |
| W3 T4 mouth hops | M5 24.60, M6 72.71, difference +48.11, all positive. SD 4.459 from the rounded values, CI [46.02, 50.20]. | ✓ |

The p-values and Holm adjustments are unchanged from Round 1. Raw p is 1.907e-6 when 20 seeds differ and 3.815e-6 when 19 do. Holm-adjusted: W1 up to 7.63e-6, W2 5.72e-6, W3 9.54e-6. M6's last-lit SD recomputed from §5 is 1.977.

## 4. Hashes

- **Lock:** `98eb9e2c…` is identical in `PREREG_LOCK.json`, the manifest, the extract and `REPORT.md`.
- **Frozen code:** `03e94977…` and `6eeea3a6…` equal the lock's `frozen_code_sha256` and Round 1.
- **Dev artifacts:** `6c016597…`, `31d99c87…` and `1dbb19a2…` equal the lock's `dev_artifacts_sha256`.
- **Loaded modules:** all 12 match the lock's `loaded_modules` character for character. HEAD `0a9d0eb4…` equals the lock and this session's HEAD.
- **What I could not check:** the Round-1 values for `results_fresh.json` (`f823d713…`) and the two Round-1 determinism files. My Round-1 review didn't record them and the Round-1 report wasn't pasted. They are consistent with each other between the manifest and the report table. I'm taking "unchanged" on your word.

## 5. New findings

**Required before promotion (both in the claim block):**

- **N1: the seed count is wrong.** The claim says "disjoint from all `64` seeds", and §1 prints "`64` seeds `False–340`". To fix:
  - Skip booleans with `if isinstance(v, bool): continue`.
  - Only accept keys named `seed`/`seeds` or ending in `_seed(s)`, and skip keys starting with `n_`.
  - Print the clean count, which should be 55. Ideally `_require` that it equals the lock's `prior_wseq_seeds_found` list.
- **N2: "lit to the end of the window on 99/100 rollouts" is not established.**
  - `n_t4_rollouts_ge60` counts rollouts lasting **at least 60 tu**, not rollouts that reach the cap.
  - What is proven: 95/100 rollouts are at the cap (19 seeds with a mean of exactly 80.0, so all 5 of their rollouts reached 80).
  - Seed 349's four long rollouts sum to 355.8 − x, so they all reach the cap only if x = 35.8.
  - **Replacement wording:** "≥ 60 tu on 99/100 rollouts; at the 80-tu cap on all 5 rollouts for 19/20 seeds."
  - This needs changing in the W3 claim and in §3. The wrong wording came from my Round-1 R3 and my draft claim block.

**Recommended (not blocking):**

- **N3: in the silent condition, the reset is partly undone before release.**
  - At release, the committed slot's `wc` is 0.273 after the silent ablation, against 0.781 intact.
  - After the distractor ablation it is only 0.045, because X1 and X2 hold the fast registers.
  - Once `wc` is reset to 0 it stays there unless a lit register writes to it again. So some lit register re-seeds the slot in the second half of the delay, most plausibly the committed cue's own register.
  - Seed 360 loses nothing from the ablation (87.5% vs 87.5%).
  - **Implication:** the silent W2 contrast is a lower bound on `wc`'s role. Leftover fast-register activity carries some context in silent delays. My Round-1 draft wrongly said fast-register state did not carry the context; the report rightly left that sentence out.
  - This assumes "`wc` at release" is the committed slot, as in `dev_diag_w12.py` (`o["wc_at_release"][homes[ci]]`).
  - Suggested fix: one sentence in W2.
- **N4: restore the C3b sentence that was cut from §3.**
  - C3b has no homeostat. It also stays lit to 80 tu on T4 (80.00 ± 0.00, 63.96 hops) but fails ITI clearing.
  - M6 is the only arm that does both, which is what makes W3 meaningful.
- **N5: generator hardening.**
  - Restore the passive-arm collision check.
  - Check W3 collisions in each arm.
  - Derive the remaining literals from data.
  - Add the passive config and the `refrac_*` parameters to the R12 check.
  - Replace `.get` with `_require`.
  - Record JSON counts per directory, and file times for the three directories that reuse 341–360.
- **N6: the ablated accuracy given exit is slightly below chance.**
  - It is 42.76%, about 1.9 standard errors below 50% (SD 16.92, n = 20). That is not significant, so "at chance" stands.
  - Logging pre-commit `wc` in the next rung would show whether the previous alternating trial biases the next one.

## 6. Lock label after commit

Committing does not timestamp the lock retroactively, because the commit comes after the fresh run.

- **Label after commit:** "self-attested lock; artifacts committed at `<sha>` after the fresh run", not "committed lock".
- **What to commit:** the whole directory in one commit. That means the lock, both results files, the 3 determinism files, the generator, `REPORT.md`, the manifest, the extract and both reviews.
- **Then:** cite that commit SHA in DESIGN.

## 7. Sign-off

Once N1 and N2 are fixed, the claim can be promoted without another audit round.
