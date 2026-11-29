# Referee report: Stage 1B `d413_self_gated_ode_credit_context` (W_seq v2.5)

**Scope:** I worked only from the seven pasted artifacts. I could not open files on disk, so I did not inspect `results_fresh.json`, `results_dev.json`, the determinism JSONs, `generate_report_locked_backup.py`, the dev scripts, or the seed-371 diagnostic. I recomputed all nine paired tests from the per-seed table in REPORT §6. Its values are exact multiples of 1/8, 1/10 and 1/12, so nothing is lost to rounding for SG1–SG3, S1, S2 and S5. Line numbers for `generate_report.py` come from the diff's hunk headers. Everything else is cited by function or variable name, because the pasted copies have no line numbers. I modified nothing.

## VERDICT: **REVISE**

- **The preregistered verdict, `PARTIAL_OR_FALSIFIED`, is computed correctly and has to stand.** Nothing done after the run can make seeds 361–380 `CONFIRMED`.
- **The statistics are correct.** Every p-value, Holm adjustment, W/T/L count, mean, median, IQR and CI I checked matches.
- **The reporting is not.**
  - REPORT.md never states plainly that a preregistered invariant failed.
  - It describes the post-run patch to a locked file inaccurately.
  - It overstates several controls and several "ZERO" claims.
- **Why REVISE and not REJECT:** these are disclosure and calibration defects. The data and the analysis hold up.

---

## CRITICAL ISSUES (blocking sign-off)

### C1. The SG4 failure appears only as a number, and the "0.0" maxima come from different windows than the failing audit

**What the report does:**
- Nowhere (claim box, SG4 bullet, §5, §7.1) does it say "SG4 FAILED", name seed 371, or give a cause.
- The bullet is titled "Zero EP Perturbation … — `20/20` Seeds". It lists `max_ep_grad_rel_err = 6.495…e-06` among the passing values, but the locked gate is `== 0.0 on 20/20 seeds` (`PREREG_LOCK.json` → `sg4_deterministic_invariant_gates`).
- "`all_invariants_pass = False` across `20/20` fresh seeds" is misleading. It is one aggregate boolean, failed by one seed out of twenty.

**Why the "0.0" values don't describe the failing window:**
- `max_onset_pulse_during_ep`, `max_refrac_inh_during_ep` and `max_gate_during_encode_ep` are read from `carving_stats`. Only `present_cue → ep_measure_and_write` updates them, so they cover training EP windows only.
- The audit probes in `eval_sg23_seed`, `eval_sg1_t2` and `eval_sg1_t4` throw away their own maxima: `ga, _, _, _ = cl_a.ep_measure(...)`.
- So §5's SG23 row puts `max oEP = 0.0` next to `rel err = 6.5e-06`. Those two numbers describe different windows.
- Your own diagnostic shows the onset term was nonzero inside an EP window. If 0.188 is the r_onset peak, the inhibition was about 22·(0.188−0.15)/0.85 ≈ 0.98; if it is the inhibition itself, it is still above zero.

**Root cause, from the code:**
- The SG23 probe hardcodes `cues[3]` (B) but uses `reg_ep = argmax(register_powers())`. That is the register of whichever cue came last, which is C's home when the final Phase-1b block was ordered `[(2,3),(2,4)]`.
- The probe also starts with no gap, race, tune or recall. The clamp jumps from C's phases to B's in the middle of the state, E_sens − ema crosses 0.45, and the onset pulse fires.

**Physics consequence (must be disclosed):** the onset detector fires on a change of cue *phase*, not only on an off→on energy edge. It stays silent during training EP only because the protocol puts ≥650 steps of gap, race, tune and recall between cue onset and EP. That bears directly on the "replaces gaps" claim (see M2).

This failure does not affect the SG1–SG3 statistics.

**Required:**
- Rename the claim-box header to something like: "Pre-registered outcome — NOT PROMOTABLE (SG4 FAIL: `ep_grad_rel_err = 6.495e-06 > 0` on seed 371; other gates pass)".
- Retitle the SG4 bullet.
- Add a pass/fail column to §5, and per-seed `ep_grad_rel_err` for all three audits to §6.
- State explicitly that the training-window maxima and the audit-probe window are different windows.
- Add a paragraph headed "Post-hoc diagnosis (exploratory; does not alter verdict)", and archive the diagnostic script, its output and their SHA-256 hashes.
- Do not argue anywhere that SG4 "effectively passed".

### C2. The post-run patch to a locked file is described inaccurately

§1 says the patch only normalizes the `__main__` vs `run_d413` key. `generate_report_patch.diff` actually makes six changes:

1. **Tie handling in the verifier changed (`generate_report.py:65` and `:88`).**
   - `rankdata(np.abs(nz))` became `rankdata(np.round(np.abs(nz), 12))` in both the exact (DP) and meet-in-the-middle (MITM) Wilcoxon routines.
   - This only matters where diffs are float multiples of 1/12 and some diffs are negative. That is **SG3a**, the weakest primary test.
   - My reconstruction (assuming `joint_acc = k/12` as float64): float noise splits the 1/12 group into ranks {1.5, 3.5} and the 5/12 group into {7, 9}. The original verifier would have returned p = 78/16384 = 4.76e-3 against the stored 4.39e-3. That would have failed its own `≤ 1e-7` check.
   - The fix itself is legitimate: it brings the verifier in line with the locked runner's 1e-12 tie grouping. But it was not disclosed, and it touched the marginal primary test.
2. **The dev-script seed check was weakened (`:164–172`).**
   - A regex text search (`\b{s}\b`) became an AST scan for integer literals.
   - The AST scan cannot see seeds in strings (`["--seed", "371"]`), comments or docstrings. It also misses ranges whose endpoints sit outside 361–380, such as `range(360, 381)`.
   - §1(a) still says the dev scripts "contain `0` mentions of `361–380`". That sentence now rests on the weaker check. A check is normally changed because it failed, so please report what the original regex found.
3. **The generator no longer checks its own hash (`:336–340`).** It checks the backup's hash instead. That was unavoidable, but it means any later edit to the generator would go undetected.
4. **`__main__` key normalization (`:352–364`).** Disclosed, and sound, because paths and SHA-256 hashes are still compared.
5. **Table headers (`:765`, `:804`).** `||ΔW||` became `L2(ΔW)` and `|ΔC|` became `ΔC`. Raw `|` characters break the column count, so the locked generator would have failed its own `lint_markdown_tables` check.
6. **The disclosure prose itself (`:615–619`).**

Hunks 1, 2 (probably), 4 and 5 together mean the locked generator could not have produced a report at all (see M8).

**Required:**
- List every hunk in §1 with its purpose and effect, and quote the original regex hits.
- State that the authoritative preregistered p-values are the locked `run_d413.py` values in `results_fresh.json`, and that the patched verifier matches them within 1e-7.
- Confirm that the verdict logic (`prim_sig_w == 4 and sg4['all_invariants_pass']`) is unchanged. It does not appear in the diff, which is good.
- Regenerate the diff yourselves (`diff -u generate_report_locked_backup.py generate_report.py`) and check that the archived diff is complete.
- Confirm `sha256(backup) == 5e0d1a62…` and `sha256(REPORT.md) == e7c4ed81…`.

---

## MAJOR ISSUES

### M1. The SG3a shuffled control is mis-described, not matched, and not a null
- **What it actually does.** `_train_delayed_arm(shuffled=True)` permutes the *context labels* used to compute R (`shuf_contexts`). It does not permute R itself, which is what the "permuted episode `R`" label implies.
- **Why it is not a null.**
  - `shuf_contexts` is an independent reshuffle of a balanced 12/12 list, so it agrees with the true context on 2X of the 24 episodes, with X ~ Hypergeometric(24, 12, 12). That is about 12 ± 2.5 agreements.
  - The net correctly-aligned credit per seed, 4X − 24, is therefore centred on 0 with SD ≈ 5. Some seeds get net-correct credit and others net-inverted credit.
- **The data fit this.**
  - The shuffled arm is bimodal: 8 seeds score ≥ 75% (362, 364, 369–372, 378, 379) and 3 score ≤ 8.3% (361, 368, 374).
  - It ties SelfGated exactly on 6 seeds, four of them at 91.7%, and is ≥ SelfGated on 9/20 seeds.
  - The SG3a effect size is therefore a lower bound (the control is conservative), but the mechanism has to be disclosed.
- **"Matched … update norm `0.332` vs `0.220`" is false.** The shuffled updates are 51% larger. Only ∫g_self (1.03 vs 1.04) and fast power at outcome are matched.
- **Required.**
  - Correct the description and drop "matched update norm".
  - Say in the claim box that SG3a fails the secondary sign test (Holm p = 0.057, W/T/L 11/6/3).
  - Add a zero-cost exploratory analysis. The per-seed agreement count A_s is fully determined by `default_rng(seed+92000)`, so no re-simulation is needed. Report A_s and its correlation with shuffled-arm accuracy; a positive correlation would actually *support* credit dependence.
  - A clean null (R independent of behaviour, or R replayed from another seed) belongs in a successor preregistration.

### M2. The "ZERO" language overstates what was removed: the clearing function moved, it did not disappear
The `ext_-8` and retry zeros are true, but configuration guarantees them. The counters only increment when `suppressed=True`, and every such flag is False. They are configuration facts, not empirical findings. What remains:
1. **Gaps still exist, and the onset mechanism depends on them.**
   - `run_gap` still inserts 60 steps before every cue with no cue drive, and with sensory↔hidden coupling, mouth coupling and `seq_scale` all set to 0.
   - The onset detector needs that off→on edge, and C1 shows it misfires without one.
   - "Replacing all external `-8` clearing gaps" should read "removing the −8 offset from the gaps".
2. **The onset pulse is itself a clearing clamp.** It is an internal excitability depression of up to −22 (`onset_strength`), deeper than the −8 it replaces, triggered by cue onsets the harness schedules. `max_onset_pulse_during_race` is computed and stored but not reported; report its magnitude and duration per cue.
3. **The −10 filing suppression is deeper than −8.** It is disclosed in §7.1 but belongs in the claim box.
4. **Release timing is choreographed by the harness.**
   - `delayed_context_branch_episode` sets `target_start_angle = π − (total_pre_release_steps + 260)·turn`, so the pacemaker gate opens just after Probe A.
   - The branch-commit latch (bc) and its self-gate g_self capture the branch register correctly only because of that alignment. If the gate opened during the probe, they would latch A.
   - Qualify "autonomous branching" accordingly.
5. **Per-window protocol switches.**
   - Mouth coupling is 0 during commit and distractors and 2.4 during probe and roll, so the harness decides when speech is possible.
   - `fat_charge`, `fat_inh` and `fat_rel_thresh` are overridden window by window.
   - `seq_scale = 0` during the Phase-2 inter-trial intervals.
   - Item 4 of §7.1 covers all this only in general terms. List the switches, and put a one-line scaffold summary in the claim box.

### M3. R is not computed "strictly from spoken mouth output"
- `score_branch_post_gate` caps the scoring window at `first_gate_open_sample + 225`.
- `first_gate_open_sample` comes from `w_roll["gate"]`, the organism's internal pacemaker gate g_roll. The environment is reading internal state to decide when to listen.
- R can also be 0 when nothing is spoken, so write R ∈ {+1, 0, −1}.

### M4. The home-labelling probes use teleports and different physics, and the "0 teleports" claim leaves them out
- `cl_p` and `cl_p4` call `present_cue(continuous_clock=False)`, which runs `set_pacemaker_phase(0.05)` on every cue.
- That is 8 teleports per seed for T2 (OFF and ON arms), 6 for T4 (M6 and M5) and 7 for SG23: 21 per seed, 420 in total.
- The probes also run `refrac_mode=0, wc_mode=0, bc_mode=0, onset_mode=1`. That includes the OnsetOFF arm, which is labelled by a probe with onset switched on.
- These probes define every scoring target (the home registers mA, mB, mC, …).
- The lock limits the teleport gate to "continuous-clock arms", so this is within the rules. The report still prints "`phase_teleports = 0`" and "`0` (all arms)" without that scope. Disclose it, and run a sensitivity check with a probe matched to each arm.

### M5. With match-retry disabled, misfiled cues are not measured
- If the race winner fails `accept_bar` but another in-use register matches, the retry branch is now skipped.
- Key plasticity and EP then silently write to the wrong register (`register=winner`).
- "0 retries" therefore says nothing about misfiling. Add a per-arm misfile counter (winner ≠ best-matching home).
- The OFF arm's 762.5 mean filing steps imply one extra carving among its 20 seeds.

### M6. SG2, S1 and SG3b are close to true by construction; calibrate the wording
- **NoElig (SG2).**
  - `POST_BRANCH_DELAY_TU = 45.0` carries the comment "so fast registers are erased before t_outcome". The delay was chosen to zero out the instantaneous product.
  - Its update norm of 0.029 is weight decay alone, and its W_ctx separation is −0.014. It is effectively a no-learning arm.
  - SG2 shows "a trace beats no trace across a delay chosen to defeat the traceless rule". A dose-response over the trace time constant τ_e would say more.
- **Ungated (S1).**
  - The post-branch distractor is drawn at random from {B, C}, exactly the input that contaminates an ungated trace. It arrives after the branch, so it has decayed less by outcome time and dominates.
  - `elig_ungated_kappa = 1/38` is not matched in amplitude to the gated branch trace, and the update norms differ (0.410 vs 0.220).
  - S1 therefore mixes gating with normalization, and it tests robustness against one designed adversary.
- **Mid-delay wc reset (SG3b and S3).**
  - W_ctx reaches the dynamics only through `ctx_mod = f(Σ_k W_ctx[j,k]·wc[k])`. Zeroing wc removes the learned pathway's input by definition.
  - The ablation is still useful: it confirms no other channel (slow_bell, fast traces) carries context, since accuracy given exit drops to 50.23%, about chance.
  - Call it "confirms the designed pathway is the only one operating", not emergent mediation.
  - Also disclose that MidReset equals NoElig exactly on 16/20 seeds; both behave as bodies with ctx_mod ≈ 1.

### M7. The SG4 audit design is itself flawed (disclose now; fix only in a successor study)
- **T4 probe.** The last trained cue is `cues4[2]` (ep=17 gives the order [2, 0, 1, 2]), but the probe uses `cues4[0]` with `reg0 = argmax(...)`. It is cue-mismatched on all 20 seeds and passed only because of phase geometry. The variable name shows the authors intended cue 0's register.
- **SG23 probe.** It is mismatched on every seed whose last block was ordered `[(2,3),(2,4)]`, about half of them. That list can be computed from `default_rng(seed+90500)` without re-simulating; report "k/20 mismatched, 1 of k failed".
- **Only onset and refrac are actually tested.**
  - In `ep_measure`, `ctx_gain = 0` and `ctx_plasticity = 0`, and W_ctx = 0, so wc, bc and e_ctx have no path into the EP dynamics.
  - "refrac+onset+wc+bc+e_ctx active vs frozen" therefore tests only refrac and onset.
- **Fix it in a successor preregistration on new seeds.** Replay the actual training EP windows against a frozen shadow copy, and return the probe's own maxima instead of discarding them.

### M8. Process: the lock froze analysis code that had never been run
- `generate_report.main` refuses to run without `results_fresh.json` and both determinism files, so it could not be tried before the lock. It carried at least three fatal defects (C2).
- The §7.3 manifest lists `generate_report.py` as `622fe8…` without noting that the lock records `5e0d1a…`.
- The manifest also omits `generate_report_locked_backup.py`, `generate_report_patch.diff` and `audit_crosscheck_extract.json`.
- "Lock-time, fresh-run, and isolated subprocess `loaded_modules` match identically" is true only after the post-hoc key normalization. Say so.
- **Required:** add the missing files to the manifest, flag the hash mismatch, and commit a `PATCH_ADDENDUM.json` recording the patched hash, the diff hash and the UTC time.

### M9. "Only one fresh run" cannot be verified, and the diagnostic is not archived
- The lock was written 1.36 s before the fresh run started. Nothing is committed, nothing is anchored externally, and there is no ledger of run attempts.
- Every output embeds the lock's hash, which proves the results came after *this* lock. It cannot rule out an earlier lock and run that were deleted.
- Commit the lock, results, report and diagnostic now, and state how many fresh executions there were.

### M10. Table error in §4
For `MidDelay_WC_Reset`, `_sg23_row(..., tr=None)` prints `Train W_ctx Sep = 0.000`. That arm *is* the trained SelfGated body (+0.983), ablated only at evaluation. Print "+0.983 (same body)" or "—".

### M11. SG1 and S4 claims go beyond what was tested
- **S4 does not test the onset pulse.** It compares refrac mode 6 against mode 5 with onset = 1 in both, which replicates d410. Showing that onset *preserves* free-roll needs M6 with onset on vs onset off.
- **M6 is at the window ceiling.** It hits the 80-tu window limit on 19/20 seeds, so 79.58 tu is a lower bound.
- **"Exact `A4c` failure regime" is unverified** against d405's configuration.
- **The OnsetOFF arm is bimodal, not uniformly collapsed.** Four of 20 seeds score ≥ 60% (361, 369, 370, 374).

---

## MINOR ISSUES / POLISH

1. **Nested backticks.** `_fmt_diff` output, which already contains backticks, is wrapped in backticks again in the claim bullets, so rendering breaks.
2. **Seed-range wording.** "(`101–360`)" reads as a contiguous range; the prior seeds are {101–105, 201–210, 301–360}.
3. **"Unrelated" studies.** Seed reuse in d321, d325, d329 and d404 (15/20 seeds) is called "unrelated" without checking. If those studies grew bodies with `Body.grow(structure_seed=seed)` at the same size, the same body instances were seen before. Say "fresh within the W_seq lineage". The scanner also reads only `seed` and `seeds` keys.
4. **`python3 -O` invariance of REPORT.md is asserted, not shown.** There is only one report hash, and the extract records `optimize = 1`. Record the hash from both runs.
5. **"Independent verification" is overstated.**
   - DP and MITM share the same ranking pipeline, so they are not independent on tie handling.
   - The tie-free scipy cross-check ran 0 times.
   - The tie thresholds are inconsistent: 1e-12 for dropping zeros, `round(…, 12)` for ranking, `round(…, 10)` for the tie-free check.
   - A sign-flip permutation test would be a genuinely independent check.
6. **p-value rounding.** The runner rounds p to 8 decimal places (1.9073e-6 becomes 1.91e-6). Round to significant figures instead.
7. **Assert audit scope.** The AST zero-assert check covers the 6 study files but not the 10 imported `lm_core` modules.
8. **Determinism evidence is thin.**
   - It covers 1 seed out of 20.
   - Re-running under `-O` proves little when there are no asserts to strip.
   - Clear `.numba_cache` before any replication.
9. **Column label.** "`SG23 Dist`" actually means distinct homes; rename it.
10. **Stale or falsified text in code.**
    - `seq_organism_v2_5.py` docstrings still say "~25–30 tu" and default `post_branch_delay_tu = 24.0`.
    - They still claim "preserving exact zero EP perturbation", which this run falsified.
    - A leftover "NO: keep zero -8 steps everywhere!" deliberation comment remains in `eval_sg1_t2`.
11. **`acc_given_exit` returns 0.0 when no trial exits.** Use NaN or exclude the seed. It changes nothing here.
12. **Irrelevant numbers in §4.** ∫g_self is shown for NoElig and Ungated, which never use it.
13. **Missing evidence for the quench and the latch clearing.** Report the worst case `max_fast_pow_at_outcome_max` together with `LIT_THRESHOLD`. Also report how fully wc and bc clear between Phase-2 episodes (`iti_max_wc_after`, `iti_max_bc_after`).
14. **S2 is confounded with elapsed time.** The base arm is evaluated at the end of Phase 1, the trained arms after 24 more episodes. NoElig is the time-matched baseline.
15. **The no-reset claim is not stress-tested.** Each episode spans about one pacemaker cycle (200 tu), so e_ctx carryover is e^(−200/38) ≈ 0.5%.
16. **Numerics.** The "continuous-time ODE" is explicit Euler at dt = 0.01 with hard clips. A dt-halving check would support the label.
17. **"ZERO neural networks".** The body is an oscillator network trained by Equilibrium Propagation. "No artificial-NN function approximators" is more accurate.
18. **Dev runs were too small.** Five dev seeds could not detect a ~1-in-20 SG4 failure, and the dev ShuffledOutcome result (33.3%) differs sharply from fresh (57.5%). Mention both.
19. **Verdict label.** Rename the verdict string to "PARTIAL (SG4 FAIL)".
20. **Coarse evaluation.** 12 trials per arm per seed means 8.3% steps and many ties; say so.

---

## VERIFIED STRENGTHS

- **Statistics, recomputed exactly:**
  - SG1: diff sum 1280, mean +64.00 pp, SD 30.33, CI [49.80, 78.20], median 80, IQR [67.5, 80], p = 2/2^18.
  - SG2: 97/240 = +40.42 pp, W/T/L 20/0/0, median 5/12.
  - SG3a: rank sum 105, W− = 10, 36 subsets, p = 72/16384 = 4.39e-3. Sign test 940/16384 = 0.0574.
  - SG3b and S1: both 91/240. This is a coincidence, not a copy error: the per-seed vectors differ and both control means are 102/240.
  - S2: 106/240. S3: 94.19 − 50.23. S4: mean 50.405, median 51.0.
  - S5: 687.5/20. The single loss (seed 367) holds the unique smallest rank, giving p = 4/2^19; sign test 40/2^19.
  - Holm step-down is correct in both families, and REPORT agrees with `audit_crosscheck_extract.json` on every value.
- **SG3a survives a different tie rule.** With Pratt's zero handling, p = 154/16384 = 9.4e-3, still significant after Holm.
- **Hash chain is consistent.**
  - The manifest matches the lock for the simulator, the runner, the dev scripts, `results_dev.json` and all 12 P2 modules.
  - The lock's SHA-256 matches the extract.
  - `results_fresh.json` and both determinism files embed the lock hash, so they provably post-date this lock.
- **Seeds are disjoint.** 75 prior seeds (5 + 10 + 60), 0 overlap.
- **Random-number streams don't collide.** No two derived streams in `run_d413` or `seq_organism_v2_5` coincide. The RNG offsets differ by multiples of 100, and fresh and dev seeds differ by 256–279.
- **The verdict was handled honestly.** The `== 0.0` gate was not relaxed, the verdict logic is untouched by the patch, and `PARTIAL_OR_FALSIFIED` is what the report prints.
- **The learning rule is what it claims to be.**
  - There is no `g_commit` parameter, no backward pass, and no trajectory tape in the update.
  - `apply_delayed_reward_local` reads only `e_ctx(t_outcome)`, and e_ctx is never reset.
  - W_ctx ≡ 0 after Phase 1 is enforced with `_require`.
  - ∫g_self ≈ 1.04 per episode indicates one latch event, and the post-branch ∫g_self of 0.07 shows the first-in shielding works.
- **Good paired design.** Arms share common random numbers (the training generators and the evaluation `rng_offset`), and every arm is cloned from the same Phase-1 body.
- **Training-window EP isolation is well supported** (post hoc; it cannot change the verdict).
  - The onset and refrac terms enter only as thresholded subtractions from the excitability, and the in-kernel maxima over training EP windows are exactly 0.0.
  - wc, bc and e_ctx are structurally cut off from EP, and the T2 and T4 audits give exactly 0.0.
  - So training EP was bit-equivalent to a frozen counterfactual; what failed is the audit probe.
- **Some disclosures are already right.** §7.1 discloses the −10 filing suppression, the two-phase split and the protocol timing, and the lock is honestly labelled self-attested.

## MINIMUM FOR SIGN-OFF

1. Fix C1 and C2 completely.
2. Make the corrections in M1–M4 and M10, and move M2's scaffold summary into the claim box.
3. Report the two zero-cost exploratory tables, both labelled exploratory: shuffle agreement A_s per seed (M1) and the list of seeds whose audit probe was mismatched (M7).
4. Commit the diagnostic, the locked backup and the diff, with their hashes.
5. Make every audit-protocol fix only in a successor preregistration on new seeds, never on 361–380.
