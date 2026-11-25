# Opus 5.5 Independent Adversarial Audit — Packet 4b (`v1_operator_g2_n1/`)

- **Model:** `claude-opus-5-5` (1 independent agent, `--tools ""`)
- **Cost (USD):** `$3.3026345999999998`
- **Usage:** `{"input_tokens": 2, "cache_creation_input_tokens": 196423, "cache_read_input_tokens": 34913, "output_tokens": 86213, "output_tokens_details": {"thinking_tokens": 77062}, "server_tool_use": {"web_search_requests": 0, "web_fetch_requests": 0}, "service_tier": "standard", "cache_creation": {"ephemeral_1h_input_tokens": 196423, "ephemeral_5m_input_tokens": 0}, "inference_geo": "global", "iterations": [{"input_tokens": 2, "output_tokens": 86213, "cache_read_input_tokens": 34913, "cache_creation_input_tokens": 196423, "cache_creation": {"ephemeral_5m_input_tokens": 0, "ephemeral_1h_input_tokens": 196423}, "type": "message"}], "speed": "standard", "fallback_credit": null}`
- **ModelUsage:** `{"claude-opus-5-5": {"inputTokens": 2, "outputTokens": 86213, "cacheReadInputTokens": 34913, "cacheCreationInputTokens": 196423, "webSearchRequests": 0, "costUSD": 3.3026345999999998, "contextWindow": 1000000, "maxOutputTokens": 128000, "thinkingTokens": 77062, "cacheCreationEphemeral5mInputTokens": 0, "cacheCreationEphemeral1hInputTokens": 196423, "canonicalModel": "claude-opus-5-5", "provider": "firstParty", "costBasis": "list"}}`

---

# Adversarial audit: Promotion Packet 4b (`v1_operator_g2_n1`)

## Verdict: PASS-WITH-REPAIRS

The packet can be promoted as three things:

- a confirmed falsifier (N1);
- a preregistered negative result for order-free rescue of G2;
- a bounded exploratory signal.

It cannot be promoted as written.

The arithmetic holds. I recomputed the means, SDs, t-CIs, Wilcoxon and Mann–Whitney tests, the Fisher value, the E1–E7 verdicts, the N2 counts and the S9 tallies, and all of them match `results.json`.

The EP machinery is genuine, and so is the N4 bit-identity check.

The main hypothesis failed its own preregistration:

- E2, E3, E5 and E7 all fail.
- `learned_g2` does not beat the rate-matched null even at α = 0.05.

REPORT.md lists those failures. It then softens them in three ways: an invalid headline statistic (Fisher p = 7.67e-8), a framing that is really just the base rate ("9/12 crossed over"), and several transcription errors. One of those errors is in the repository commit hashes (SHAs), and it may be hiding real changes to the v1 code during the fresh cohort.

---

## 1. Provenance and lock integrity

**What holds**

- **Lock timing.** The lock was written at 20:32:29Z, the same second `n4_v1` finished, so the same pipeline wrote both. Records are stamped when a run *ends*. The first fresh record is stamped 20:33:58Z and a `fixed_g2_perm` run takes about 72 s, so seed 221 started around 20:32:45Z, roughly 16 s after the lock. The order is correct. REPORT's "started 20:33Z" is an end time, not a start time.
- **Scratch-code pinning.** The SHA-256 hashes of `operator_organ.py` and `run_experiments.py` match across three places: the lock, the N4 provenance, and all 140 fresh records (exactly one unique value per arm).
- **Dev/fresh separation.** Tuning touched only seeds 101–105. The pooled fresh learned-arm mean (0.482) is above the dev mean (0.446), so there is no winner's-curse signature.
- **Parallelism.** 140 runs at about 73 s each is about 2.8 h if run serially. The aggregate was written at 21:58:24, so at least two processes ran in parallel. This matters for P1.

**P1 (serious). REPORT's SHAs contradict `results.json`.**

| Repo | REPORT | `results.json` provenance (20:30:05Z) |
|---|---|---|
| `foundation-lean-integrate2` (W2) | `ea49c956…`, clean | `2be72ef7…`, clean |
| `foundation-organism` | `24190250…` | `ea49c956…`, dirty (untracked pid file) |

Each repo's REPORT HEAD is a later commit. That fits both worktrees advancing while the cohort ran: W2 moved `2be72ef → ea49c95` while organism moved `ea49c95 → 24190250`. This is the drift you asked me to check for.

The fresh records do not log the `lm_core` HEAD or a tree hash. Each `factor` process imports `lm_core` when it starts, and at least two processes started at different times. So different arms may have run against different v1 code. N4's bit-identity check covers only `2be72ef`.

To resolve it:
- `git reflog --date=iso` on W2 for the 20:30–21:58 window;
- `git diff 2be72ef ea49c95 -- experiments/lm_core/organism`;
- the start time of each fresh process.

If the organism code changed and any fresh process started after the move, the cohort ran on mixed v1 code and needs a re-lock and a rerun on new seeds.

**P2. `dev_tune.json` cannot be reproduced from the locked code.**
- Six of its eight candidate names do not exist in `DEV_CANDIDATES`. That includes the selected `S1_ch1_g07_lrc50_lrop35`.
- The key `cdisk_ch1_g25_lrc15_wd12_ic10` silently resolves to `LEARNED_PHASE_CONFIG` (circle, γ = 0.7, lr_c = 0.5). The name misdescribes the config.
- Some candidates use J = 1.8, neg_scale = 0.8 or J_damp = 1.0, which the locked runner cannot express.
- The values are 3-decimal hand transcriptions.
- `dev_precheck.py` passes `sep_c=` to `verify_ep_gradcheck` and to `OperatorBondOrgan`. Neither accepts it, so the script raises a `TypeError` against the locked code.

So tuning ran on earlier, unlocked code that had a pairwise dispersion term (`sep_c ∈ {0.03, 0.08}`), which was later removed. The claim "zero pairwise dispersion hack" is true of the final config only. Disclose the history and archive the hashes of the earlier versions.

**P3. S1/S2 and S9 ran before the lock and carry no code SHA.** S1/S2 ran 19:23–20:00Z and S9 ran 19:07–19:20Z. One thing partly mitigates this: the fixed-config J = 1.6 test results per seed, `[0.458, 1, 0.910, 1, 1]`, are identical across S1/S2, S9's pre-stream G2 score, and dev_tune's fixed baseline. The fixed code path was stable. These are still unlocked dev diagnostics and must be labelled that way.

**P4. Environment overrides.** `ORGANISM_SPARSE=0` and `ORGANISM_NOISE_THREAD=0` change v1's numerical path. Any "real v1" claim applies to this mode only.

**P5 (minor).** `gradchecks.boltzmann_n_ch2` is actually the n_ch = 1 complex-disk run at γ = 2.5.

---

## 2. Statistical and arithmetic integrity

### Reproduced independently

- **Fresh-cohort means:** `fixed_g2_perm` 0.16076, CI [0.108, 0.214]; `learned_g2` 0.4625, CI [0.296, 0.629], 5 perfect; `learned_g2_perm` 0.50174, CI [0.317, 0.686], 7 perfect.
- **E4 (paired Wilcoxon):** n = 18 non-zero, W+ = 157, W− = 14, tie-corrected variance 527.0, z = 3.115, one-sided p = 9.2e-4.
- **E7, G2 arm:** W+ = 129, W− = 61, z = 1.369, p = 0.0855.
- **Fisher:** C(40,12)/C(140,12) = 7.67e-8. The arithmetic is right; the test is not (see 2a).
- **N2 categories:** 3 / 8 / 9; the 9/9 ±2 count is correct.
- **S9:** 27 triggers / 19 flips; 376 triggers / 147 of 200 checked; 5 triggers / 1 flip.
- **S1/S2 table:** exact.

`n64_cap32` and `n256_cap32` both total 27 triggers and 19 flips. The per-seed counts differ (`[6,15,2,4,0]` vs `[3,8,9,4,3]`), so this is a coincidence, not duplicated data.

### Transcription errors (REPORT vs `results.json`)

| Item | REPORT | Data |
|---|---|---|
| N4 `train_acc` | 0.858333 == 0.858333 | **0.9 == 0.9** |
| Repo HEADs | see P1 | see P1 |
| v1 hardest-cue wins | 0–5/96 | `[5,0,15,0,2]` → **0–15/96** |
| Min gap on perfect seeds | ~85° | **59–87°, mean ≈ 73°** |
| S9 flip rate given trigger | 70.4–73.5% | also **20.0% (1/5)** at n64 uncapped (omitted) |
| "~30% of fresh seeds" | seeds | **12/40 runs**; 11/20 seeds had ≥1 success |
| E7 | "borderline" | G2 p = 0.086 is **8.6× the bar** |
| Your brief: "cos ≥ 0.999996 at init" | — | at init: **0.99992** (all parameters) / 0.99997 (readout angles only); trained readout-angle cosine is 0.99999 on some seeds |

### Invalid or overreaching inferences

**2a. Fisher 12/40 vs 0/100 is invalid as a headline.**
1. It was not preregistered.
2. The arms share seeds, so the 140 runs are not independent. Seed 225 counts twice, and its two runs are near-exact copies (see 3a).
3. Three of the five "control" arms cannot reach ≥ 0.95 by construction: `fixed_g2_perm`, XOR, and the random table. That pads the denominator.

A defensible replacement, computed from the logged per-seed values and labelled post hoc:
- 11 of 20 seeds produced at least one exact solution across the two learned arms, against 0 of 20 across the two reward-null arms. Exact one-sided sign test: p = 2⁻¹¹ = 4.9e-4.
- Per arm against the rate-matched null: 5/20 vs 0/20 (exact McNemar p = 0.031) and 7/20 vs 0/20 (p = 0.0078).

**2b. "Crucially, 9/12 started in the wrong order" is just the base rate.** With i.i.d. uniform initial angles, the starting cyclic order falls into one of 3 dihedral classes with equal probability. So 2/3 of runs start "wrong"; the observed 9/12 (75%) is unremarkable.
- P(end in target order | started wrong) = 14/27 = 52%.
- P(end in target order | started right) = 6/13 = 46%.
- The initial order has no detectable effect.
- Ending in the target order happened in 20/40 learned runs and 18/40 null runs (random-reward 8/20, rate-matched 10/20). Order alone is not a signal; only order plus separation plus an exact test score is.

**2c. "Partially rescues BOTH" overstates.**
- `learned_g2` vs the rate-matched null: p = 0.086. That fails the preregistered 0.01 and also misses 0.05.
- `learned_g2` vs XOR: p = 0.063. This module cannot represent XOR at all. A rank-1 U(1) shift preserves the cyclic order of the arcs, so all three XOR involutions would have to be fixed-point-free rotations of a 4-cycle, and Z4 has only one. G2 does not beat a structurally impossible task at 0.05.
- Only `learned_g2_perm` clears the rate-matched null at 0.05 (p = 0.034).
- E4 compares against a baseline that cannot represent the target. It is a contrast that holds by construction, not a measure of rescue.

**2d. Multiplicity.** REPORT bolds 13 secondary tests that were not preregistered. Applying Holm across them leaves only four:
- both `U_ops` ablations (3.0e-4, 4.3e-3);
- E4 (9.2e-4);
- `fixed_g2_perm` below the null (two-sided 2.8e-3).

None of the learned-vs-null, learned-vs-table or learned-vs-XOR contrasts survive.

**2e. "Roughly half of v2's 0.81 depended on the prior" is unsupported.**
- 0.808 comes from a different cohort (seeds 201–220).
- There is no `fixed_g2` arm on seeds 221–240.
- The learned arms differ from v2 in four ways at once: n_ch (2 → 1), loss (MSE → Boltzmann), γ, and lr_c.

The drop from 0.81 to about 0.48 mixes removal of the prior with those architecture changes. The within-seed dev contrast (fixed G2 0.874 vs fixed G2_perm 0.164) supports "readout order matters". It does not support "half".

**2f. N2 is inflated by degenerate grids.** `classify_action_grid_4x4` counts non-bijective grids as Z4-additive (merged rows or columns, even an all-zeros grid). On that definition:

| Arm | "Z4-additive" grids |
|---|---|
| XOR | 11/20 |
| random table | 10/20 |
| rate-matched null | 15/20 |

The XOR errors in aggregate are exactly 25/25/25 across bit-0, bit-1 and both — uniform.

With a bijectivity filter, my read of the logged grids gives:
- XOR: 3/20 (seeds 221, 225, 229);
- random table, rate-matched null, random-reward null: 0/20 each.

That is the defensible N2 claim. The ±2 prediction holds on the two bijective fixed-order XOR grids (5 of 5 errors). Seed 237's h is degenerate. Given exact additivity, the ±2 result is close to forced by the algebra, so it is a consistency check, not a discovery.

**2g. The J-sweep claim "costs v1 ~7 pp (0.953 → 0.882)" uses the wrong baseline.**
- 0.953 is v1 trained alongside the op module at J = 0.4, not unmodified v1.
- The trend is non-monotone: J = 0.8 gives 0.838, which is lower than J = 1.6.
- On seed 101, unmodified v1 scores 0.900 (N4), exactly equal to J = 1.6 with the op switched off.

**2h. The bottleneck attributions (a) and (b) in REPORT §7 are hypotheses, not findings.**
- Perfect results in G2 and G2_perm overlap on only 1 of the 11 successful seeds. Independence predicts about 1.75, so there is no shared seed-level driver such as v1 failing particular cues.
- 5 of the 10 `learned_g2` runs that ended in the target order still are not exact.
- "v1 fails cues on ~60% of seeds" was never measured in the fresh cohort.

---

## 3. Physics, EP fidelity, S₄ equivariance

**3a. Equivariance: genuine for the op module.**

The code supports it:
- The initial angles are i.i.d.
- L₊, L₋ and the mouth coupling are all permutation-symmetric in the labels.
- No label-indexed constant appears in the learned path.
- The initial readout angles are identical by label across arms (same `op_rng`, drawn after U, R and W), so the arms are paired.

The data support it, within limits:
- G2 vs G2_perm paired difference: −0.039, 95% CI [−0.314, 0.236]. That is consistent with equivariance but only excludes asymmetries larger than about 0.3.
- The strongest evidence is seed 225. Its G2 and G2_perm final phases are the exact π-relabeling of each other, rotated by 69.93°, for all four labels, to within 0.01°. This holds even though the realized reward rates differ (0.909 vs 0.958). Seed 227 shows the same pattern within about 1.5°.

**One channel was not audited: v1's `action_codes`.** If `make_factor_world` gives them cyclic structure, a residual order prior enters through the mouth. A one-line Gram check settles it.

**3b. Two built-in priors remain.**
1. The hard-coded half-split router, matched to `make_factor_world`.
2. Rank-1 U(1) phase addition.

"14 parameters" leaves out the learned half-key banks (2 × 8 × 32 entries) and the fixed routing rule. The claim must name both priors.

**3c. The EP gradient is correct.**
- The readout angles c enter only the cost C, so the free equilibrium s* does not depend on c, and dL/dc = ∂C/∂c(s*).
- The symmetric estimate, ½[∂C/∂c(s₊β) + ∂C/∂c(s₋β)], is O(β²)-accurate. The code implements exactly this.
- In both relaxation kernels, the nudge equals −β∂C/∂ō with the correct sign.
- The ideal gradcheck reaches cosine 1.0000000000.

Two caveats:
- The log-sum-exp term *is* the anti-collapse repulsion. It is principled, but "zero dispersion" should read "no hand-added dispersion term".
- `fixed_g2_perm` training residuals reach 8.5e-3 (free) and 1.6e-2 (nudged). The v2 config does not converge within 250 steps on some reads. This is disclosed.

**3d. Locality and reward-only learning: confirmed.** `ep_update` consumes only the slot ids, the free state, the action v1 emitted, and a binary reward. It never touches the rule or the target.

v1 queries the reward once per trial. The realized null reward rates (0.254 and 0.856) match their p values; repeated queries would push the returned reward above p.

**3e. N4 is a real test.**
- `_op_clamped_branch_calls` increments only inside the override, and it equals `factored_reads` (1,316/1,316).
- All 11 state digests are equal.

Limits:
- It covers one seed and the v2 config.
- It proves that zero drive is equivalent to unmodified v1. It does not prove the current is injected in the right place. That evidence comes from S1 (held-out 0.000 with the op switched off, 0.90 with v1's mouth–hidden couplings zeroed) plus the slice assertion.

**3f. Counterfactual hygiene is incomplete.**
- `evaluate_direct_counterfactuals` and `_paired_mouth_flip_check` restore only 4 of the 11 arrays that the N4 digest lists. `amp_mean`, `key_weight`, `ctx_w` and the filing counters are not restored.
- The "v1_zeroed = true op" condition cuts only the mouth↔hidden blocks of C. The sensory→mouth and mouth→mouth couplings stay in place.

**3g. S9 reports the rate honestly but mischaracterizes the mechanism.**
- 26 of 27 and 376 of 376 triggers fired on slots carved from the random stream itself, not on G2 slots. My likely explanation: `_match_half` accepts a match on ≥4 overlapping masked entries, so unrelated cues merge into shared slots and fan out.
- A flip rate of 70–74% is what you expect when a random-phase current overrides v1: with 4 labels, about 3/4 of overrides change the action. This shows the op current dominates whenever it fires. It says nothing specific about trained knowledge.
- The Set A result (0/720 triggers) is guaranteed by the design. Six independent cues give each half-slot exactly one partner, so `is_factored` can never fire.
- The test the docstring promises — Set A flips *after* a random stream — is not implemented. `org_A_test` is a plain copy of the trained organism.

**3h. Current dominance and the nulls.**
- In the learned arms the op current I_op is about 2.06 RMS against v1's 0.63. W saturates near σ_max ≈ 2.21 on perfect seeds.
- The random-reward null has I_op = 0 on 17 of 20 seeds. It is effectively a v1-alone null. Only the rate-matched null tests a loud, uninformed op.
- That null's p = 0.85 is matched to v2's training reward rate. The learned arms' realized rate is 0.76–0.78.

A mechanistic pointer: at J = 0.4, the op scores 0.906 held-out when evaluated alone, because it learned as v1's student. In the learned arms the op dominates from early training and teaches itself. This is a plausible source of the local-minimum traps.

---

## 4. Verdict and repairs

### MUST-FIX before Foundation promotion

1. **Resolve P1.** Pull the reflog, diff `lm_core/organism` between the two W2 commits, and get each fresh process's start time. Record the `lm_core` tree hash in every run record. If the cohort ran on mixed v1 code, re-lock and rerun on new seeds.
2. **Correct every transcription error** in the table in §2.
3. **Replace the Fisher p = 7.67e-8** everywhere it appears (Verdict 2, §4, §7) with the per-seed exact sign test, labelled post hoc.
4. **Drop "9/12 crossed over"** as evidence. Report the conditional end-order rates and the null end-order rates instead.
5. **Reword the rescue claim:**
   - G2 fails against the rate-matched null and against XOR.
   - E7 is not borderline.
   - E4 is a contrast that holds by construction.
   - Either remove the bold from the secondary tests or Holm-correct them.
   - Label bottleneck attributions (a) and (b) as hypotheses.
6. **Delete "roughly half of 0.81"**, or support it with the in-cohort arms (NH-1).
7. **N2:** apply a bijectivity filter, report the aggregate 25/25/25 errors, and restate ±2 as a consistency check on seeds 221 and 229.
8. **S9:**
   - State that the triggers fire on newly carved slots.
   - Include the 20% cell.
   - State that ~75% is the random-override expectation.
   - Either implement the post-stream Set A test or retract the "trained memories" framing.
9. **Counterfactual hygiene:** for both S1/S2 and the S9 flip checks, either show that the full digest is unchanged across `evaluate` and `respond`, or run each condition on a pickled copy. Qualify "v1_zeroed".
10. **J-sweep:** add an unmodified-v1 baseline on seeds 101–105, or drop the "~7 pp" claim.
11. **Disclose** P2 (unlocked dev history, removed `sep_c` term) and P3 (unlocked S-series). Fix the `boltzmann_n_ch2` label.
12. **Scope the claim:** name the router and phase-addition priors and the environment flags, and give the rate-matched null's realized-rate mismatch.
13. **Verify** v1 `action_codes` have no cyclic structure before claiming "zero output-order prior" for the whole organism.

### NICE-TO-HAVE

1. Add clearly labelled post-lock arms on 221–240: `fixed_g2`, and learned-phase with c initialized at the quadrant (prior present, everything else equal). Together these split the 0.81 → 0.48 drop into its two causes.
2. Preregister the per-seed sign-test endpoint on a new cohort (n ≥ 40) to upgrade the exploratory claim.
3. Run learned-phase at J = 0.4, or with a ramped J, and score the op alone, to test the "student" hypothesis.
4. Rerun the rate-matched null at p ≈ 0.77.
5. Run the identifiability audit on the 221–240 splits.
6. Repeat N4 at the learned config and on a second seed.
7. Log masked overlap counts at S9 triggers, and raise `_match_half`'s minimum overlap.
8. Compute a per-seed π-twin distance as an equivariance diagnostic.
9. Stop applying `ci95_t_clipped_01` to RMS, degrees and seconds. It currently produces intervals like [1.407, 1.0].
10. Record per-run start times, and anchor the `PREREG_LOCK` hash in a commit.

### Promotable claim (conditional on P1)

> **Packet 4b: output-order prior falsifier (v1 + operator organ, fresh seeds 221–240, n = 20, preregistered 2026-11-25T20:32:29Z).**
>
> Scope: real v1 `Organism` (`lm_core` @ ‹pinned SHA›; `ORGANISM_SPARSE=0`, `NOISE_THREAD=0`), coupled at J_mouth = 1.6 to an operator organ. The organ has a hard-coded half-split slot router and a rank-1 U(1) phase-addition module.
>
> 1. **Confirmed (E1).** v2's fixed quadrant readout c_a = e^{iaπ/2} cannot express the non-affine relabel π = [0,2,1,3].
>    - Held-out accuracy is 0.161 [0.108, 0.214], below chance.
>    - The same readout scores 0.874 on the unrelabeled rule (dev, paired).
>    - v2's G2 generalization relied on a built-in output-order prior.
> 2. **Preregistered negative.** Four learned readout phases were tested: i.i.d. uniform initialization, local reward-only two-phase symmetric EP on a Boltzmann readout energy, and EP–finite-difference cosine ≥ 0.9999 at both initial and trained states.
>    - G2: 0.463 [0.296, 0.629]. π-relabeled: 0.502 [0.317, 0.686].
>    - The two are indistinguishable (paired difference −0.04 [−0.31, 0.24]), as S₄ equivariance predicts.
>    - They fail survival (E2/E3), rule specificity over XOR (E5), and superiority over a reward-uninformed null at p < 0.01 (E7: G2 p = 0.086, π p = 0.034).
>    - Order-free rescue of G2 is **not established**.
> 3. **Exploratory (post hoc, reviewer-computed).**
>    - 11 of 20 seeds produced an exact 16/16 solution in at least one learned arm, against 0 of 20 in the reward-null arms (exact sign test p ≈ 5×10⁻⁴).
>    - In those solutions, the learned phases sit in the rule's cyclic order with gaps of 59–118°.
>    - Permuting the learned operators destroys them (paired p = 3×10⁻⁴ for G2, 4×10⁻³ for π).
>    - Label-order-free cyclic readout learning occurs in about 30% of runs. It is unreliable, and two priors stay built in: the router's factorization and phase addition.
> 4. **Integration hazards.**
>    - The I_op = 0 path is bit-identical to v1 (seed 101, 1,316 op-branch reads).
>    - At J = 1.6 the op current dominates the mouth (v1-only held-out: 0.000).
>    - When the router fires on non-G2 cues, it changes v1's action in about 70–74% of checked cases (20% in one n = 5 cell). That is close to the 75% expected from a random override.
>    - The trigger rate reaches 1.84% under uncapped 256-cue load.
>    - Mouth arbitration is unsolved.