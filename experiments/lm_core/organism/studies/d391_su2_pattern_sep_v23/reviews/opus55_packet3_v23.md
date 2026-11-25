# Opus 5.5 Independent Adversarial Audit — Packet 3 (`su2_pattern_sep_v2_3/`)

- **Model:** `claude-opus-5-5` (1 independent agent, `--tools ""`)
- **Cost (USD):** `$4.0101786`
- **Usage:** `{"input_tokens": 2, "cache_creation_input_tokens": 272901, "cache_read_input_tokens": 34913, "output_tokens": 90999, "output_tokens_details": {"thinking_tokens": 80673}, "server_tool_use": {"web_search_requests": 0, "web_fetch_requests": 0}, "service_tier": "standard", "cache_creation": {"ephemeral_1h_input_tokens": 272901, "ephemeral_5m_input_tokens": 0}, "inference_geo": "global", "iterations": [{"input_tokens": 2, "output_tokens": 90999, "cache_read_input_tokens": 34913, "cache_creation_input_tokens": 272901, "cache_creation": {"ephemeral_5m_input_tokens": 0, "ephemeral_1h_input_tokens": 272901}, "type": "message"}], "speed": "standard", "fallback_credit": null}`
- **ModelUsage:** `{"claude-opus-5-5": {"inputTokens": 2, "outputTokens": 90999, "cacheReadInputTokens": 34913, "cacheCreationInputTokens": 272901, "webSearchRequests": 0, "costUSD": 4.0101786, "contextWindow": 1000000, "maxOutputTokens": 128000, "thinkingTokens": 80673, "cacheCreationEphemeral5mInputTokens": 0, "cacheCreationEphemeral1hInputTokens": 272901, "canonicalModel": "claude-opus-5-5", "provider": "firstParty", "costBasis": "list"}}`

---

# Adversarial audit: Promotion Packet 3 (`su2_pattern_sep_v2_3/`)

## Verdict: PASS-WITH-REPAIRS

The main findings hold up when I recompute them from the packet's own per-seed numbers:
- `prune_dfg` is rejected.
- Adaptive thresholds are necessary.
- Rewarding the pattern-separation step correctly (rather than with a borrowed reward stream) is necessary for action-selective sharing of registers.
- The baseline branch matches frozen v2.1 bit for bit.

I found no sign that the science code was changed or tuned.

The REPORT does have four defects, and each one tilts the story in a favorable direction. All four must be fixed before promotion:
1. **Test 3a:** a copying error in the reference row makes adaptive v2.2 look better than it is.
2. **Test 4:** a pre-registered prediction was falsified, and the REPORT doesn't say so.
3. **Test 3b:** a pre-registered endpoint was missed, and the REPORT doesn't flag it.
4. **Scope:** properties measured on v2.2 or `prune_dfg` are credited to `prune_dg`, which only Test 1 ever ran.

**What I could check.** I audited the packet as pasted. These were not in it:
- `PREREG_LOCK_orig_184034Z.json`, the original log, and the original runner
- the per-seed Test 2 detail fields, Test 5 per-seed collisions, and the yoked reward rates (all removed by compaction)

Per-seed accuracies are multiples of 1/144 (12 cues × 12 repeats), so I recomputed the paired statistics exactly in those units.

---

## 1. Provenance and lock transparency

**What holds**
- **Organism file unchanged.** `su2_organism_v23.py` has the same hash (`60727f66…`) in every place it is recorded. Retuning an arm between Run 1 and Run 2 would have changed at least one of the 53 printed metric lines, and none changed. That rules out silent retuning between the two runs.
- **The relaxed guard didn't matter.** The rerun ended with `git_unchanged=True` and `scratch_unchanged=True`, so loosening the git check had no effect on this run.
- **Determinism.** Test 6 shows `full_v2_2` gives bit-identical results in the main process and a spawned child process.

**Defects**
- **P1. The Lean commit hashes don't line up.** The REPORT says an outside agent committed `9a811025e` during Run 1. But the 19:41:14Z lock and both rerun snapshots record the HEAD of `foundation-lean-integrate2` as `2be72ef…`. Either `2be72ef` is a later commit on top of `9a811025e`, or the REPORT has the two hashes swapped. Fix it with a `git log` of that range plus the original lock's snapshot.
- **P2. The "guard-only change" can't be verified from the packet.** Provide:
  - the original runner (sha `bcd649…`),
  - a unified diff against the rerun runner,
  - a diff of the two lock JSONs (they should differ only in `locked_at_utc`, the runner hash, and the snapshot).

  If the original runner was overwritten, say so.
- **P3. "67/67 lines identical" needs qualifying.** The 67 lines are 53 data lines plus 14 constant section headers. They were compared at printed precision (3 decimal places; 4 for the SF1 rates). Run 1 never wrote `results.json`, so per-seed identity across the two runs is unverified.
- **P4. The 19:41 lock is not a pre-registration.** It is a rerun lock written after the authors had seen all the fresh-seed results. The pre-registration is the 18:40 lock. Anything the 18:40 lock didn't specify is post-hoc and must be labeled that way:
  - promoting `prune_dg`
  - the World-A/World-B stratification in Test 2
  - the vector-level and ramp diagnostics in Test 4
  - the "best fixed threshold" selection
- **P5. Seed freshness is claimed, not shown.** Add a list of the seed sets used in earlier work (v2.1, v2.2, Track 2c).
- **Hygiene.** Setting `os.environ["PYTHONDONTWRITEBYTECODE"]` inside the script does not affect the interpreter that is already running. So `exec_module` on frozen v2.1 can write `su2_organism_v2_1/__pycache__/*.pyc` unless the variable was exported in the launching shell. The file-hash audit would not catch a new directory.

**Answer to Q1:** I see no leakage or tuning of `su2_organism_v23.py`. Peeking at the analysis level was unavoidable, because Run 1's full output was visible, and it has to be labeled.

---

## 2. Statistical and arithmetic integrity

### What I recomputed

| Item | My result | Packet | Status |
|---|---|---|---|
| T1 ov0.90 `prune_dfg` ΔA2 | −74/1440 = −0.0514; 1 up / 8 down / 1 tie; p = 24/1024 | same | ✓ |
| T1 ov0.90 `prune_dg` ΔA2 | −5/1440 = −0.0035; 2 up / 3 down; p = 832/1024 | same | ✓ |
| T1 ov0.90 Holm (6 arms) | 0.0117, 0.078, 0.094, 0.1875, 0.3125, 0.8125 | same | ✓ |
| T1 `freeze_theta` ov0.80 / ov0.90 | −0.0292, p = 4/1024, Holm 0.0234 / −0.3833, all 10 down, p = 2/1024 | same | ✓ |
| T1 SDs (full A2 and B2 at 0.80; `freeze_theta` A2 at 0.80) | 0.0033 / 0.0577 / 0.0347 | 0.0034 / 0.0576 / 0.0347 | ✓ (rounding) |
| T2 `partner_drop` Δ; `worst_excl` Δ | −0.3, p = 256/1024; −0.125, p = 96/1024 | same | ✓ |
| T2 detail-table aggregates | mean gap 0.0447, max gap 0.0692, free registers 3.3 | 0.0446 / 0.0692 / 3.3 | ✓ (the table matches its aggregates) |
| T3b selectivity index, R24 / R20 | +0.625, all 10 up / +0.900, all 10 up | same | ✓ |
| T3b R20 B_after_B | +0.0437; 7 up / 2 down / 1 tie; p = 72/1024 = **0.070** | same | ✓ |
| T3a fixed-threshold rows (all 8) | — | — | ✓ |
| **T3a `full_v2_2` reference rows** | carved 12.3 / 12.2; fragmented cues 0.6 / 1.5; purity .997/.993 and .990/.990 | 12.0 / 12.0; 0.3 / 0.4; .998/.998 and .996/.997 | **✗** |
| T4 agreement rates from raw counts | 0.99166, 0.8858, 0.99996, 0.1054, 0.6662 | same | ✓ |

### Defects

- **S1 (material, favorable). The Test 3a reference row is wrong.** It doesn't match `results.json`. The paired fragmentation differences confirm the right values: fixed_085 minus full is −0.3 at 0.80 (so full = 0.6) and +1.3 at 0.90 (so full = 1.5). As a result:
  - the claim "carved_after_A = 12.0, zero fragmentation!" is false;
  - at ov = 0.80, `fixed_085` actually fragments *less* than adaptive (0.3 vs 0.6).

  The comparator rows are correct; only the reference row is wrong.
- **S2. Test 4's pre-registered prediction was falsified.** The pre-registration predicted that fixed 1.15 would fail equivalence under graded drive and masked noise. In fact `fixed_115_fails_prereg_equiv = false` in all five conditions. The REPORT's "Mechanistic limits confirmed" verdict hides this.
- **S3. Test 3b missed a pre-registered endpoint.** The R=20 target was a conjunction: overall_acc **and** B_after_B, each at p < 0.01. B_after_B came in at p = 0.070. The "DECISIVE PASS" label is wrong.
- **S4. The executive summary leaves out Holm.** `prune_dfg` is quoted at p = 0.0234, but its Holm-adjusted p is 0.094. For `prune_df` it is 0.078 and for `prune_fg` 0.19. None of the arms that drop `f` is significantly worse than full after correction. Their failure rests on the pre-registered −0.02 effect-size margin. That is legitimate, but the REPORT should say so.
- **S5. The sufficiency gate is weak.**
  - It rests on point estimates plus "p ≥ 0.05", which a low-powered test passes easily.
  - `prune_dg`'s bootstrap lower bounds are −0.0236 (ov 0.80) and −0.0201 (ov 0.90), both past −0.02. So non-inferiority is **not established**.
  - At ov = 0.80 only 2 seeds differ, so the smallest possible p is 0.5. The p-criterion can't fail there.
  - The gate verdicts were applied by hand. Test 1 has no script-computed boolean, while Test 4 does.
  - The "+0.5/8" collision threshold is ambiguous. `prune_dg` passes under either reading.
- **S6. Test 4 "statistically indistinguishable" needs qualifying.** Under graded drive the confidence intervals are [−0.038, +0.004] for A2 and [−0.002, +0.042] for B2, which go past ±0.03. The arm passes only on point estimates.
- **S7. Minor issues.**
  - The `_COMPACTION_DISCLOSURE` says per-seed diffs and sd/median/n were kept. Per-seed diffs don't exist in the paired blocks, sd and n are on the omitted list, and median is never computed.
  - The fixed_085 ov0.90 "overall … p = 0.00195" should be 0.0039; 0.00195 is the p for ΔA2.
  - SciPy's `method="exact"` Wilcoxon is not exact when there are ties or zeros.
- **Multiplicity.** The packet runs about 210 paired tests, and Holm is applied only to A2 within Tests 1 and 3a. With n = 10, the smallest possible exact p is 2/1024, so any Holm family larger than about 25 can never reject. The packet should declare its primary endpoints (the pre-registered ones) and label everything else descriptive. The headline effects sit at that floor with consistent signs on all 10 seeds, so their direction is robust.

---

## 3. Mechanism and code audit

### 3.1 Does `prune_dg` beat `prune_dfg` because `repel_lr` is load-bearing? Is it clean and minimal?

- **It is a clean single-factor contrast.** The two configs differ only in `repel_lr` (0.08 vs 0).
- **The REPORT never ran the direct contrast; I did (post-hoc).** At ov = 0.90, dg minus dfg per seed, in 1/144 units, is 0, 1, 18, 23, 2, 5, 7, 12, 1, 0. That is a mean of +0.048, with 8 up, 2 ties, and 0 down: exact p = 8/1024 = **0.0078**. At ov = 0.80 the difference is a single seed at −1/144, so `f` does nothing there. This direct contrast is the right evidence that `f` is load-bearing at 0.90, and it should replace the indirect argument.
- **The loss is localized.** It sits entirely in `A_cross_dup_0_3`, the older World-A cues whose twins arrive in World B:

  | Arm | A_cross_dup_0_3 |
  |---|---|
  | `prune_dfg` | 0.806 |
  | `prune_dg` | 0.940 |
  | `full_v2_2` | 0.948 |

  Within-A and independent cues are unaffected.
- **A testable mechanism (my hypothesis, worked out from the code constants).**
  - The threshold cap is `safe_cap = reg_pos_match − 0.065` ≈ 0.865.
  - The tightening target is `twin_match + 0.065`. At ov = 0.90 that is about 0.84 + 0.065 = 0.905, which gets capped. That leaves only about 0.025 of margin over the twin's typical match.
  - At ov = 0.80 the target is about 0.805, below the cap, so the margin is about 0.065.
  - Once the threshold is stuck at the cap, only key repulsion (`repel_lr`) can widen the gap.
  - To test it, log the fraction of threshold-tightening events that hit `safe_cap`, broken out by overlap.
- **Clean: yes. Minimal: no.**
  1. No leave-one-out was run on a `prune_dg` background. The dfg/df/fg results show the components interact, so single ablations on v2.2 don't carry over.
  2. Non-inferiority is not established (S5).
  3. `prune_dg` was picked after seeing results, from three fallback arms.
  4. Tests 2, 3b, 4, and 5 never ran `prune_dg`.

### 3.2 Test 2 (shared same-action pair revision)

- **The outcome is reported honestly.** The partner is retained on only 3/10 seeds, p = 0.25, not significant, and this is stated up front.
- **The cause is overstated.** Phrases like "100% deterministic", "exact geometric cause", and "fundamental geometric limit" go too far. What the data actually support:
  - Which twin gets revised is chosen at random by `crng`, so this is a randomized comparison.
  - Older-twin revisions kept the partner 3/3; recent-twin revisions kept it 0/7. Fisher's exact two-sided p = 1/120 ≈ **0.008**. This stratification is post-hoc, n = 10.
  - The proposed mechanism (gap ≈ 0 because the register tracks the recent twin) fits the logged gaps but was never isolated. `reg_pos_match` is a moving average (α = 0.25) of rewarded matches, so it would center on the recent twin even with `pos_key_lr = 0`. No arm ablates either piece.
  - `prune_dfg` gives identical per-seed outcomes, which shows `d`, `f`, and `g` play no part here.
- **"Split 5/10" is a misleading headline.** On seeds 235 and 240, the "split" evicted the *absent* older partner (partner accuracy after revision = 0). The honest breakdown is: clean split 3/10, harmful split 2/10, overwrite in place 5/10.
- **"Unrelated cues protected (0.025 vs 0.150)"** needs its p-value attached: p = 0.094.
- **Pairing caveat.** Which pair and twin get picked depends on each arm's own `modal_all` (the pool size can differ). So `full_v2_2` and v2.1 may revise *different* cues on some seeds. Report the revised cue per arm.
- **The detail table can't be checked against the packet.** Compaction removed its fields. Ship the per-seed `shared_pair_revision` records.

### 3.3 Is Test 3a fair? Is Test 3b free of confounds?

**Test 3a (fixed-threshold sweep)**
- **The right comparator is `prune_dfg`, not full.** In the code, repel and threshold tightening only run when `fixed_committed_theta is None`. So the fixed arms are effectively running on the `prune_dfg` background.
- **The dilemma survives that fair comparison, and the packet already has the numbers.** At ov = 0.90:
  - `fixed_085` minus `prune_dfg`: ΔA2 −0.123 (p = 0.0039), Δoverall −0.066 (p = 0.014)
  - `fixed_090` minus `prune_dfg`: Δoverall −0.095 (p = 0.002)

  Lead with these.
- **Adaptive's advantage is not "zero fragmentation"** (see S1). It is A2 at ov = 0.90 plus avoiding World-B starvation.
- **"No single fixed threshold works" holds only over {0.85, 0.90, 0.93, 0.96}.** The gap between 0.85 and 0.90 is exactly where a compromise value would be (0.85 gives A2 0.804, 0.90 gives B2 ≈ 0.75). The maturity gate (key weight ≥ 220× birth trace) was also never swept.
- **The self-match formula is off.** For a unit 4-vector with σ = 0.22 noise, renormalized, E[cos] ≈ 1 − 3σ²/2 ≈ 0.93. The REPORT's 1/√(1+4σ²) = 0.915 counts a radial component that renormalization removes. Replace both with the empirical `reg_pos_match` distribution, which is already logged.

**Test 3b (yoked-reward control)**
- **The yoking design is sound.** It keeps the cohort's overall reward rate while breaking the link to whether each answer was correct. Per-seed rate mismatch can't be checked from the packet.
- **Confound (verified in the code).** When the yoked pattern-separation reward is 0, the code sets `ep_scale_per_reg[m] = mismatch_ep_scale`, and that value then multiplies the true-reward Answer EP update `dQ_mh`. So the donor's stream controls how strongly Answer EP updates the flagged registers. "EP keeps the TRUE reward" is true of the sign of the update, not its size. Yoking on an arm with `g` off removes this, and `prune_dg` is such an arm.
- **At R = 24, adaptive gating gains no accuracy over `fixed_085`** (both 1.000). The yoked arm's 0.933 is *worse* than an arm with no adaptive gating at all. That shows wrongly rewarded plasticity is harmful; it doesn't show gating helps accuracy at R = 24.
- **The accuracy benefit only appears at R = 20.** The cleanest evidence is `prune_dfg` minus `fixed_085`, which compares identical backgrounds with `g` off in both: +0.083 overall, all 10 seeds up, p = 2/1024. I computed this from the per-seed A and B values.
- **"Isolated from every other component of the architecture" is too strong.** Yoking shows the whole pattern-separation reward channel needs correct reward. It does not single out which component.

### 3.4 Does Test 4 honestly characterize both the resilience and the failure boundary?

- **Resilience is understated.** The fixed 1.15 threshold passed the pre-registered equivalence criterion in 5/5 conditions. Under graded drive: per-site agreement 0.9917 (above the 0.99 cutoff), |ΔA2| = 0.015, |ΔB2| = 0.017. The pre-registered failure prediction was **falsified**, and the REPORT must say that.
- **The failure boundary is real but post-hoc:**
  - 2,868 sites missed (0.83% of sites)
  - settle vector agreement 0.886
  - vector agreement at each competition step 0.557
- **The 31.83-step ramp is a censored mean, not a ramp time.** `first_agree_step` is set to 75 whenever the mask vector *never* agrees. So 31.83 mixes real ramps with never-agree cases.
  - Sites with drive scale below about 0.32 settle below 1.15 on their own (r³ + 0.35r = 6s gives r = 1.15 at s ≈ 0.32), so they never cross.
  - Report the censored fraction and the median ramp among calls that do agree.
- **The nominal ramps are simple.** 6 / 12 / 3 steps at 1× / 0.5× / 2× drive follow directly from 1.15 / (dt·|drive|) plus damping.
- **"Hard SNR floor" rests on one global extreme:** minD 0.924 vs maxU 0.925 in the explicit-mask graded run. Call it an observed overlap.
- **"maxU 0.902 higher than dev 0.67" compares unlike things:** a global maximum against what looks like a typical value. The fresh mean of the per-settle maximum is 0.609.
- **Scope gaps.**
  - `j_local` only ran on `full_v2_2`.
  - `prune_dg` combined with the local amplitude mask was never run.
  - The claim that `sensory_mu = −0.35` is "required for SF1" is untested: there is no arm with μ = +1 and the local amplitude mask.
  - Test 1 only shows μ isn't needed for separation under a drive-derived mask. At ov = 0.90, μ = +1 is nominally *better* (+0.013, not significant).

### 3.5 Is Test 6 (state-level parity against frozen v2.1) airtight?

**Yes, for the M3 scope.**
- The baseline branch is bit-identical on `Q`, `key_weight`, `q`, and `bells` at four checkpoints.
- Those checkpoints include evaluation passes, which change `q` and `bells`, so the random-number usage and the evaluation path also match.
- Accuracies are equal.
- Main process and spawned child agree, including a re-import that loads the numba cache.
- `reg_theta` stays at 0.48.
- The config is the same one the `v2_1_baseline` arm uses in Tests 2 and 3b.

**Limits (not defects):**
- It checks only the v2.1-compatible branch, which is by design.
- It covers 2 seeds, the stress world, R = 24, and nominal drive. Rare branches (the `dtg` clamp, the `amp_max` clip) may not have been exercised.

### 3.6 Other code notes

- **`freeze_theta` doesn't isolate the threshold from selectivity.**
  - The selectivity penalty is `slope·(reg_theta − match)`. With `reg_theta` frozen at 0.55, it is effectively off. So `freeze_theta` removes mechanism 3 as a whole, not "the threshold while keeping selectivity."
  - It also sets off a cascade: 165 repel and EP-damp events, against 18.9 in full at ov = 0.90.
  - The necessity conclusion stands; "cleanly isolating" does not.
- **No logic bugs found** in:
  - stimulus pairing (world random-number usage is identical across arms; evaluation random-number streams are fixed)
  - the permutation and Holm code
  - the reversed (B→A) bookkeeping (the labels are misnomers, but the mapping is correct)

---

## 4. Verdict: **PASS-WITH-REPAIRS**

### MUST-FIX before Foundation promotion

1. **Test 3a.** Correct the `full_v2_2` reference rows from `results.json`, remove "zero fragmentation", and lead with the matched comparison against `prune_dfg`.
2. **Test 4.** State that the pre-registered failure prediction was falsified (5/5 pass), label the vector-level and ramp metrics post-hoc, and explain the censoring in the 31.83 mean.
3. **Test 3b.** Report the missed R=20 B_after_B endpoint (p = 0.070), disclose the EP-damping confound, and drop "isolated from every other component."
4. **Scope.** `prune_dg` has Test 1 evidence only. Do one of the following:
   - (a) Restrict the Test 2–5 claims to v2.2 (or `prune_dfg`), **or**
   - (b) Run a fresh confirmatory on seeds 241–250 covering `prune_dg` in:
     - Test 3b, including yoking on `prune_dg`, which also removes the confound
     - Test 4: nominal and graded drive with `j_local`
     - Test 5: R = 24 and R = 28
     - Test 2
5. **"Minimal" → "reduced sufficient".** Also:
   - state that non-inferiority is not established by the confidence intervals
   - compute the gate verdicts with a script
   - show Holm-adjusted p wherever a raw p appears in the summary
   - add the direct dg-vs-dfg contrast, labeled post-hoc
6. **`sensory_mu`.** Delete "proving … required for SF1 amplitude gating" and "sole functional role"; it is untested here.
7. **Test 2.** Remove the determinism and "fundamental limit" language, use the clean / harmful / overwrite breakdown, add the post-hoc Fisher test, attach p = 0.094 to the protection claim, and ship the per-seed revision records and the revised cue per arm.
8. **Provenance.** Reconcile the Lean commit hashes, ship the original runner, the runner diff, and the lock-JSON diff, clarify what "67 lines" means, and label the 19:41 lock as a rerun lock written after seeing results.

### NICE-TO-HAVE

- Leave-one-out on `prune_dg`, which would earn "minimal".
- `freeze_theta` run on a `prune_dg` background.
- Fill in fixed thresholds 0.86–0.89, sweep the maturity gate, and use the empirical self-match distribution.
- Test 2 mechanism ablations: `pos_key_lr = 0`, and freezing the `reg_pos_match` moving average during World B.
- Log how often threshold tightening hits `safe_cap`, to test the 3.1 hypothesis.
- Extend Test 6 to all 10 fresh seeds plus Open #4 at R = 20; set `sys.dont_write_bytecode = True` in-process and check `su2_organism_v2_1/__pycache__`.
- Report per-seed true vs donor reward rates for the yoked arm.
- Move to n = 20. Many ov=0.80 contrasts turn on seeds 235, 237, and 238, and the R=28 test has only 3 informative seeds, so its p-value can't go below 0.25.
- Fix the inaccurate compaction disclosure, and label the Wilcoxon p-values approximate.

### Promotable claim for `project-89/Foundation` (after the text repairs, with no new runs)

> **SU(2) organism pattern separation: confirmed on one fresh cohort (seeds 231–240, n = 10, paired, exact 2¹⁰ sign-flip tests).** Q2-Stress (24 cues, two phases, near-duplicate overlap 0.80/0.90, R = 24) and Open #4 (R = 24/20), drive-derived sensory mask unless stated.
> 1. **Reduction.** Removing `carve_only_uncommitted` and `mismatch_ep_scale` from v2.2 ("v2.3-dg") showed no detected loss in A_after_B: −0.008 [−0.024, 0.000] at ov 0.80 and −0.003 [−0.020, +0.010] at ov 0.90. It passed the pre-registered point-estimate sufficiency gate, but non-inferiority at −0.02 is not established. Also removing `repel_lr` failed the gate at ov 0.90 (−0.051; raw p 0.023, Holm 0.094). v2.3-dg beat it on 8/8 informative seeds (post-hoc, p 0.008). v2.3-dg is a sufficient reduced configuration; it has not been shown to be minimal.
> 2. **Adaptive thresholds (v2.2).** Freezing the reward-adapted per-register thresholds collapses A_after_B at ov 0.90 (0.979 → 0.595, Holm p 0.012). None of four fixed thresholds {0.85, 0.90, 0.93, 0.96} (with `pos_key_lr` on) matched adaptive v2.2 at both overlaps. At ov 0.90 the best one (0.85) trails v2.2 by 0.094 overall (p 0.004), and trails the matched-background adaptive arm by 0.066 (p 0.014).
> 3. **Reward contingency (v2.2).** Giving the pattern-separation plasticity a yoked donor reward stream lowers the action-selectivity index from 0.875 to 0.250 (R 24) and from 0.875 to −0.025 (R 20), p 0.002 each, and lowers overall accuracy at R 20 by 0.082 (p 0.002). Answer EP keeps the true reward sign, but mismatch damping follows the yoked stream. The pre-registered R 20 B_after_B endpoint was not met (p 0.070).
> 4. **Parity.** The kernel's v2.1-compatible branch is bit-identical (`np.array_equal`) to frozen v2.1 on Q, key_weight, q, and bells through init, World A, World B, and revision (seeds 201 and 231; in-process and in a spawned child).
>
> **Open limitations (measured on v2.2, not yet on v2.3-dg):**
> - Revising one twin of a shared register keeps the partner on 3/10 seeds (v2.1: 0/10; p 0.25). All three were revisions of the older twin (3/3 vs 0/7; twin chosen at random; post-hoc Fisher p ≈ 0.008). The mechanism has not been ablated.
> - Local |q_s| > 1.15 gating passed the pre-registered mask-equivalence criterion in all five input conditions, falsifying the pre-registered failure prediction. Under graded drive, post-hoc settle-vector agreement is 0.886 with 2,868 missed sites. Its dependence on `sensory_mu = −0.35` is untested.
> - With zero spare registers (R 24), last-phase collisions occur (0.4 of 8 near-duplicate pairs). R 28 removed all of them (0/80) and repaired all three affected seeds (p 0.25, underpowered).

If option 4(b) runs and passes, the "(v2.2)" and "measured on v2.2" qualifiers can be changed to v2.3-dg.