# Round-1 referee report: `d411_delayed_temporal_credit_v4` (`LM-TEMPORAL-CREDIT`)

**Scope.** I checked the pasted artifacts by hand: provenance log, lock, dev-sweep key fields, progress JSONL, REPORT, audit_extract, and the task, engine, runner and report-generator code. Two limits apply:
- I could not rehash files on disk in this session, so the hash-chain findings cover internal consistency only.
- `dev_sweep_d411_v4.py` and the full `results_d411_v4.json` were not provided. Per-action TEMPORAL-1 values were therefore not available; I worked from per-seed maxima taken over actions.

I edited no files. I found no arithmetic errors and no code bug that changes any verdict. The problems are in interpretation, and two of them are false or unsupported claims written into REPORT.md.

## Verdicts

| Record | Round-1 verdict |
|---|---|
| `TEMPORAL-1` | **SIGN-OFF PASS**. One clarification is needed but does not block. |
| `TEMPORAL-2` | **CONDITIONAL PASS: an unlocked addendum is needed** (M1) |
| `TEMPORAL-3` | **CONDITIONAL PASS: an unlocked addendum is needed** (M2, M3) |
| Overall v4 closure | **CONDITIONAL PASS: an unlocked, dated addendum is needed.** No rerun, no new seeds, and no edits to locked files. |

Every per-rung verdict follows correctly from its locked rule. The addendum corrects what the REPORT says those verdicts mean.

## 1. Provenance and hash chain

These checks pass:
- **Timeline:** dev sweep finished 19:15:47, lock 19:16:39, run started 19:16:50, run finished 20:21:05.
  - Adding up the 20 `elapsed_sec` values in the JSONL reproduces every `finished_utc` to within 1 s.
  - 19:16:50 + 3854.95 s = 20:21:05.
- **Lock hash:** the lock SHA in the manifest matches `results.prereg_lock_sha256` and the audit extract. The engine SHAs embedded in the dev sweep match the lock for both engine files.
- **Seeds:** the seed sets (101–105, 601–620, 621–640, 641–660) do not overlap.
- **Determinism:** the maximum difference across opt0, opt1 and the results file is 0.0.
- **Cross-file spot checks:** rows 641, 653 and 656 agree between the JSONL and §9.1. The `EP_TD_noSR` post-revaluation mean computed from the JSONL is 1.575/20 = 0.07875, which matches.

Minor findings, none blocking:
- **m1. The chain is self-attested.** The lock was not anchored externally (for example by a git commit or timestamp before the run). The overwrite guard can be bypassed by deleting the file. `run_fresh` appends to an existing progress JSONL rather than refusing, although the report's exact-equality check on seeds would catch a leftover partial run.
- **m2. Gaps in the manifest:**
  - The determinism snapshots are not in it.
  - The dev JSON does not embed the hash of `dev_sweep_d411_v4.py`, so nothing proves that the locked dev script produced that JSON.
  - `all_hashes_match` is the literal `True`. It is safe because any mismatch raises an error first, but it is not computed, which is a small N5 nit.
- **m3. Engine docstring is wrong.** It claims "<0.35% non-conv on dev seed 101", but the dev profile shows 0.4125% at Δ=2.

## 2. Arithmetic I recomputed (all of it reproduces)

**Primary contrasts:**
- **Means:**
  - TC1 = 0.84775 − 0.25375 = 0.5940.
  - TC2 = 0.5915.
  - TC3 = 0.7875 − 0.10775 = 0.67975.
  - TC4 = (0.5365 + 0.5510 + 0.56075)/3 = 0.54942.
- **TC5 from the per-seed rows:**
  - The differences sum to 17.08, giving a mean of 0.854.
  - The `EP_SR` post-revaluation values sum to 17.995: mean 0.89975, median 0.9975.
  - `EP_MF_Q` post-revaluation: 0.915/20 = 0.04575.
  - t-CI: 0.854 ± 2.093 × 0.05083 = [0.7476, 0.9604].
- **Exact DP permutation test:** 2/2²⁰ = 1.907e-6. Holm ×5 gives 9.537e-6 for all five (cumulative max over ties). The sign-test p values match.
- **Leave-one-out:**
  - TC1 minimum = (11.88 − 0.865)/19 = 0.5797.
  - TC5 minimum = 16.08/19 = 0.8463 and maximum = 16.84/19 = 0.8863.
  - Leave-one-out Holm p = 5 × 2/2¹⁹ = 1.907e-5.

**Secondary contrasts:**
- **BH (m = 45):**
  - 27 contrasts sit at the 1.907e-6 floor, giving q = 3.179e-6.
  - S2, rank 32: 1.0071e-3 × 45/32 = 1.416e-3.
  - S39, rank 33: 0.045225.
  - S14, rank 36: 0.37319.
  - S4 and S8 share q = 0.67447 through the cumulative minimum.
  - S5, rank 45: 0.88245.
- **BY:** H₄₅ ≈ 4.3949, which gives S2 = 6.224e-3 and S39 = 0.1988.
- **Rank structure:**
  - S32's 4/2²⁰ means its single negative difference has rank 1.
  - S9's Wilcoxon statistic of 1.5 is consistent with 6/2¹⁸.

**Internal consistency:** pre-revaluation new-viable accuracy equals 1 − Hop-1 viability exactly for `EP_SR` (0.06525), `EP_TD_noSR` (0.0705) and `EP_SR_LaggedCritic` (0.472). They share a held-out set and an evaluation procedure, so this match is reassuring.

## 3. TEMPORAL-1

**Your direct question: no seed exceeded `rel_002 > 1e-4`.**
- The audit extract reports `n_quad_checked_cost_actions = n_quad_checked_score_actions = 0` for both the initial and the trained body.
- That is 0 of 320 action-checks (20 seeds × 4 actions × {cost, score} × {W0, W_trained}).
- The quadratic-ratio branch was never used.

**This does not weaken the verdict.** The part of the rule that actually decided the outcome was the branch selector, `rel(0.002) ≤ 1e-4`. That is 10× stricter than v3's `rel(0.002) ≤ 1e-3`.
- The largest observed `rel(0.002)` is 6.79e-5 on the initial body and 8.66e-5 on the trained body, a 13% margin.
- The fallback condition `rel(0.001) ≤ 1e-3` is close to automatic once the selector is met.
- In short: EP matches finite differences to within 1e-4 relative on every action and body, with cosine ≥ 1 − 2.5e-10.

**O(β²) scaling shows up descriptively, but it was not the pre-registered test.**
- Per-seed max-over-actions ratios `rel_004/rel_002` (score, W0) run from 3.32 (seed 642) to 4.44 (seed 643), and 19 of 20 fall in [3.5, 4.5].
- The 0.002→0.001 ratios run from 1.73 to 4.23. That pair sits on an additive finite-difference floor of a few ×1e-6, roughly settle tolerance /(λ_min·ε), which is the reason the 1e-4 branch threshold exists.
- Caveat: these are maxima over actions and may come from different actions at each β. The per-action ratios should come from the results JSON.

**m4. The uncentered mutation is fragile.** Its maximum cosine is 0.9857 against a 0.99 threshold. Whether it can discriminate depends on how peaked the softmax is at that state, not on whether the code is correct, so a near-deterministic body could fail TEMPORAL-1 for the wrong reason. It did not happen here. A future gate should test the mutation at more than one state.

**Required clarification.** Change the wording from "exact O(β²) scaling gate confirmed" to: "confirmed through the pre-registered parity branch; quadratic branch used 0/320; ratios descriptive and post hoc."

## 4. TEMPORAL-2

The statistics are correct and the verdict follows the rule. What the rung actually establishes is narrower than the REPORT suggests.

**M1. A hardcoded false claim.** The note under §4 says that "graded causal dependence is established by kappa in {0.25, 0.50} (S10, S11)". This is wrong:
- S11 is null (+0.020, p = 0.35).
- The κ response is flat and not monotone: κ = 0.25 gives 0.8275, κ = 0.50 gives 0.8220, κ = 1.0 gives 0.8478.
- S10 compares κ = 0.5 against κ = 0, which is learning versus no learning.
- The sentence is a fixed string in `generate_report.py` that would print whatever the data showed, which goes against the spirit of N5.

**The actual mechanistic finding (this belongs in the addendum).** Every Task-A condition falls on a single curve of effective learning rate, `lr_eff = lr·γ_e^Δ·κ`:

| `lr_eff` | 1.6e-5 (Δ32, γ0.8) | 5.6e-4 (Δ16 / Δ0 scaled) | 6.9e-4 (Δ32, γ0.9) | 2.0e-3 (κ0.25) | 8.2e-3 (Δ4) | 2.0e-2 (Δ0 / Δ32, γ1.0) |
|---|---|---|---|---|---|---|
| accuracy | 0.344 | 0.763 / 0.762 | 0.791 | 0.828 | 0.848 | 0.8635 / **0.8637** |

- A 32-step delay with γ = 1 costs nothing compared with Δ = 0.
- Exposure to distractors has no measurable effect.
- The commit-gated trace is a 144-float digital copy of the commit-slot EP score. That makes it fully protected from fast-phase erasure, because it never lives in the fast phases.
- This is a clean positive result and also a deflationary one. TEMPORAL-2 shows that forward, bond-local, discounted REINFORCE works through the EP identity. It does not test whether the body holds memory.
- S5's null fits pure learning-rate attenuation. Equivalence is not established, because no margin was pre-registered; the CI excludes differences larger than about 0.035.

Minor findings:
- **m5. S4 and S5 are not exact within-body comparisons, contrary to the engine docstring.** W0 and the prototypes are shared across conditions. The training stream, the held-out set (rng keyed on `delta`) and the action uniforms (`delta_val*131`) all change with Δ.
- **m6. The primary controls are low bars.** NoElig, LaggedElig and TraceZero all receive no causally aligned signal by construction, and all land at k/8 chance. TC1, TC2 and TC4 show that alignment and the trace are necessary. They say nothing about the substrate.
- **m7. N2 is only partly met.**
  - Mean non-convergence is ≤ 0.33% everywhere.
  - The per-seed maximum exceeds 0.5% in 11 of the 14 listed conditions, up to 1.366% for Task A `EP_SR`.
  - In the 10000-step sensitivity runs, single seeds move by one cue: seed 641 goes from 0.750 to 0.875 and seed 642 from 0.750 to 0.690. This cannot flip any primary (the smallest per-seed TC1 is 0.22), but per-seed values are numerically fragile at about ±0.125.
- **m8. `BPTT_Ref` does no temporal credit assignment in Task A.** Its policy gradient is advantage × ∇log p at t=0 from a stored episode, so it is an offline-replay ceiling rather than a temporal-credit reference. S9 compares function approximators.

## 5. TEMPORAL-3

The statistics are correct and the verdict follows the rule. The critic-level vs policy-level separation and the reporting of fixed-reward nulls ("no detectable separation, not equivalence") are honest and responsive to N3/N4.

**TC3 is not SR-specific.**
- Plain `EP_Elig` achieves the same result: S15 = −0.0075 (not significant) and S18 = +0.687.
- During fixed-reward training, M_SR enters only through the policy-weighted baseline V̄(z₁). A baseline does not change the expected gradient, so the nulls S14, S15, S17, S24 and S25 are expected by construction (m9).

**M2. TC5's comparator is guaranteed to fail by the protocol design.**
- Phase R1 rewrites only `w_R`. `EP_MF_Q` never reads `w_R`, and its Q values encode the old reward.
- Its offline consolidation can therefore only reinforce the old routes. Its "non-zero update norm" points the wrong way.
- That makes TC5 a contrast of "SR-guided distillation works" against an anti-trained floor. It does not show that M_SR is necessary.
- The dev sweep already showed MF_Q post-revaluation at 0.01/0.03/0/0/0 against PermutedM at 0.31/0.25/0/0.25/0.26. The primary was therefore chosen, with dev data in view, as the least stringent comparator available.

The claim survives once it is re-anchored on S28:
- `EP_SR` vs `EP_SR_PermutedM`: +0.606, 20/20 positive, BH q = 3.2e-6.
- The comparison is matched on norm, start body W_sr, revalued `w_R` and replay stream.
- That is the evidence that M_SR is necessary.

**The chance floor is missing.** Under the Latin square, any cue-blind action gives 0.5 new-viable accuracy.
- Post hoc and unadjusted: `EP_SR` post minus 0.5 is positive on 19 of 19 non-zero seeds, mean +0.400, DP p = 2/2¹⁹ = 3.8e-6.
- By seed: 14 of 20 reach ≥ 0.995, 4 of 20 reach 0.75, and 2 of 20 (650 at 0.500, 652 at 0.515) show no cue-specific revaluation beyond the cue-blind level.
- MF_Q (0.046) and PermutedM (median 0.25) both sit below chance because they start from an entrenched body.

**M3. The "latent learning" prose is overclaimed.**
- The M_SR update target z₁ + γz₂ contains no reward term, so reward-free transition learning is guaranteed by construction rather than "remarkable".
- `EP_SR_LaggedCritic` reaches 1.000 on 20 of 20 seeds while `EP_SR` reaches 0.900. That gap points to a ceiling on `EP_SR` that was not tested. Candidate causes:
  - Exploration coverage: `EP_SR` takes old-viable routes 93.5% of the time, and its minimum (x₀, u₁) visit count has median 5.5 and minimum 0.
  - Body entrenchment, against a near-random lagged body.
- The REPORT's "therefore" is not supported by any test.

Minor findings:
- **m10. `EP_TD_noSR` is a zero-update null by construction.** Its Q values do not depend on the action, so its advantage is always 0.
  - Its post-revaluation still differs from pre (+0.008 mean) because the 400 offline `W_DECAY` steps shrink W to 0.9995⁴⁰⁰ ≈ 0.819 of its value.
  - That shrinkage happens in every arm, but the update-norm column leaves it out.
- **m11. A third harness port is undisclosed.** The offline replay is a fresh stream of samples drawn from the true Hop-1 codebook. It should be disclosed alongside `g_commit` and the Hop-2 timing ports.
- **m12. Low per-seed resolution.** Revaluation accuracy can only take values in steps of 1/4 (there are 4 Hop-1 prototypes).

## 6. Findings ledger

| ID | Class | Rung | Finding |
|---|---|---|---|
| — | **C** | — | None |
| M1 | **M** | T2 | Hardcoded "graded causal dependence" claim. The κ response is flat and S11 is null. |
| M2 | **M** | T3 | The TC5 comparator fails by protocol construction and was chosen with dev data in view. M_SR necessity rests on S28. The 0.5 chance floor is not reported. |
| M3 | **M** | T3 | The "Remarkably… therefore" latent-learning prose is overclaimed. It hides a ceiling on `EP_SR` from exploration or entrenchment. |
| m1–m3 | m | all | Self-attested chain, manifest gaps, `all_hashes_match` literal, docstring non-convergence figure |
| m4 | m | T1 | Uncentered mutation margin is 0.004 and depends on softmax state |
| m5–m8 | m | T2 | S4/S5 streams are keyed on Δ; controls are low bars; N2 met only on means (11 of 14 maxima > 0.5%); `BPTT_Ref` is not a temporal-credit reference |
| m9–m12 | m | T3 | Fixed-reward SR is inert by construction; TD_noSR is a zero-update null and decay shrinks W by 18%; harness replay port; 1/4 resolution |
| m13 | m | all | S16 ≡ S15 and S23 ≡ S22 (the `EP_SR_matched_ge` result is a copy, so effective m is 43 not 45, which is conservative). S30 reports `t_stat = 0` when sd = 0. `is_physical_organism: true` is generous for arms whose only memory across the delay is a digital buffer. |
| (T1 note) | m | T1 | The quadratic branch was used 0/320 times. Confirmation came from the parity branch. |

## 7. Required addendum

The addendum should be a single new, unlocked, dated file, for example `ADDENDUM_v4_round1_2026-11-27.md`. Optionally, a post-hoc script can read `results_d411_v4.json` without modifying it and write to a separate output file. Do not change the lock, the code, the results JSON, or REPORT.md. The addendum needs to cover:
1. **M1:** retract the κ "graded dependence" sentence and give the effective-learning-rate reading from §4.
2. **M2:** re-anchor M_SR necessity on S28, describe TC5 as distillation versus a guaranteed floor, and add the post-hoc comparison against the 0.5 chance floor, including the 2/20 cue-blind-level seeds.
3. **M3:** reframe the LaggedCritic result as by construction, and name the exploration/entrenchment ceiling on `EP_SR` as untested.
4. **TEMPORAL-1 clarification:** state that confirmation came from the parity branch, and list the per-action `rel_004/rel_002` ratios as a post-hoc descriptive.
5. **Disclosures:**
   - m5 (S4/S5 streams keyed on Δ).
   - m7 (non-convergence maxima and per-seed fragility).
   - m10 (W_DECAY shrinkage during consolidation).
   - m11 (the replay port).
   - m9 (fixed-reward SR is inert by construction).

Once the addendum covers these, I expect TEMPORAL-2, TEMPORAL-3 and the overall closure to reach SIGN-OFF PASS in Round 2.

## 8. Next design (not blocking)

- Make a norm-matched, transition-misaligned critic the primary comparator. Pre-register the cue-blind floor and equivalence margins (TOST) for delay-equivalence tests.
- Match exploration between SR arms, or report coverage as a covariate.
- Replace the digital per-bond buffer with a slow physical variable on each bond, so that TEMPORAL-2 actually tests whether the substrate holds memory.
- Remove the harness timing and replay ports one at a time.
- Test mutation discrimination at several states.
