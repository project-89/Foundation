# Audit Round 2: `d416_continuous_curiosity_probe`

## Verdict: **REVISE AND RE-AUDIT**

The addendum fixes most of Round 1 honestly, and its numbers are accurate. Every numeric claim I checked against `r1_audit_diagnostics.json`, `audit_extract.json` and `dev_sweep_d416.json` matches, with two small exceptions (m2, m5). The items Round 1 couldn't check now also match the diagnostics: the §3 faithful counts, Q values, z-traces, the shuffled gate rates and q̂ (0.085 and 0.5180), and `max_drop` (3.91e-14).

Four problems remain. Three are about provenance, and one of them comes from the addendum itself:

- **Critical (C1):** the addendum says the gradient-check eligibility rule in the locked engine was "added post-dev". If so, the locked dev artifact and the locked code no longer agree.
- **Major (M1):** one provenance artifact was overwritten after the fresh run, and this is not disclosed.
- **Major (M2):** the lock-integrity statement claims more checking than the script does.
- **Major (M3):** the Part C faithfulness explanation is contradicted by the addendum's own counts.

None of this needs new fresh seeds.

**Scope:** I worked only from the pasted files. I ran nothing, hashed nothing and edited nothing. "Verified" below means I recomputed the number from the pasted artifacts.

## What holds in Round 2

- **The w³ → w² covariance fix is correct.** For `Ŵ = A⁻¹ΦᵀWy`, the variance is `A⁻¹ Σ w²σ²φφᵀ A⁻¹`.
  - The new 0.25 coefficient is also right. The decision statistic is `(y − m̂)·d̂` with `m̂ = (f̂₁+f̂₂)/2`, so its variance is `σ² + ¼φᵀ(C₁+C₂)φ`.
  - `CorrectedSandwichDishBody` differs from the locked code only in the covariance formula and the `ep_coef` coefficient.
  - The effect is tiny: q̂ moves by at most 0.008, CC1 by at most 0.012 (about 3 episodes), and the probe rates stay at 1.000/0.000.
- **The arithmetic checks out.**
  - The Bayes figures `4q − 3.35`, `4q − 2.35`, `q − 0.35`, 0.0596 and 0.0298 are correct.
  - `CC3 = ½ × CC3s_Gate_Minus_AlwaysProbe_LowStakes` holds on all 20 seeds.
  - The deduplicated m = 7 BH/BY values reproduce. They are the 7 secondaries left after dropping the 5 that copy other contrasts (Round 1's M1). With H₇ = 2.5929, I get 2.67e-6, 4.45e-6 and 3.62e-5 for BH, and 6.92e-6, 1.15e-5 and 9.40e-5 for BY.
  - The oracle-plan and plan-conditional viabilities match their formulas.
  - CC4's leave-one-out wording (m2) is now right: 2/2¹⁹ when 41619 is dropped, 4/2¹⁹ otherwise.
- **The observation-permuted control works as a no-information baseline.** Accuracy is 0.506, mean CC2 is +0.003, and CC3 has no positive seeds (0/7/13).
- **The CC3 retractions are clear.** The narrowed claim — q̂ fell inside (0.5875, 0.85) in 20/20 seeds, at the per-episode level since the gate rates are exactly 1 and 0 — is supported.
- **Lock hashes match.** The diagnostics recomputed all 8 locked hashes, and every one matches `PREREG_LOCK.json`.

## Status of Round-1 findings

| R1 item | Status | Note |
|---|---|---|
| C1 | Resolved | Claim narrowed; identity, ceiling and comparator rows added. The ceiling covers one dish variant only (m1). |
| C2 | Resolved | Fix and sensitivity rerun are correct (m7). |
| M1, M3, M4, M10 | Resolved | |
| M2 | Resolved | The "near Bayes ceiling" comparison uses the more favourable dish variant (m1). |
| M5 | Resolved | q̂ can never fall below 0.5 (m8). |
| M6 | Partly | "Full-channel 2/20" is wrong (m2); the argument leans on the strict faithfulness count (M3). |
| M7 | Disclosed, but the disclosure reveals C1 | |
| M8 | Partly | The span(U) measure was not computed, and the offered explanation is contradicted (M3). |
| M9 | Mostly | Accuracy-only and plan-conditional viability added. The blind-arm effect and antipode errors are not discussed (M3, m10). |
| m1–m4, m6–m13, m15, m16 | Resolved | |
| m5 | Text resolved | The "programmatic verification" reads an overwritten file (M1). |
| m14 | Partly | The tie-break claim is asserted, not shown; the double rounding is not addressed. |

## CRITICAL

### C1. The addendum reports a post-dev change to the locked eligibility rule, so the locked dev artifact may not match the locked code.

**What the addendum says.** Its M7 paragraph states that SO8 cfg 2 and 3 "failed the finite-β gradcheck eligibility gate (because tight convergence on E₊ shrank ‖R_tan‖ to ~1e-5 before the near_stationary rule was added post-dev)."

**What the locked artifacts show.**
- The locked `d416_lie_engine.py::_grade_block` contains `near_stationary_pass`, and its hash matches the lock.
- The locked `dev_sweep_d416.json` records SO8 cfg 2 and 3 as `all_gc_pass: false`.
- The dev JSON was written at 21:27:39 and the lock at 21:31:50. If the rule came "post-dev", it was added in that window, or the lock bundled a dev JSON produced by an older engine.

**The locked rule would probably have accepted cfg 3.**
- In the fresh run, the SO8 E₊ adapted finite-β gradcheck has `abs_err` 1.9e-7 at ‖R_tan‖ 4.75e-4.
- If that error floor holds at ‖R_tan‖ ≈ 1e-5, then rel ≈ 0.02. That fails the relative test (limit 0.015).
- It passes the near-stationary test: both norms are ≤ 5e-5, abs ≤ 5e-7, and cos ≈ 0.9998 ≥ 0.999.
- The locked selection procedure would then probably choose SO8 cfg 3 (0.9596 > 0.9510), not the locked cfg 1.

**Consequences.**
- The lock certifies a code-plus-artifact pair that was probably never run together.
- SO8's locked hyperparameters are probably not what the locked procedure selects.
- The addendum's §5 calls itself a complete protocol-deviations register, but it doesn't list this.
- The same question applies to the dish retune disclosed in Round 1's m6(i), for the dev JSON's Parts A/B block.

**What it does not do.**
- No fresh data were involved; everything happened before the lock.
- Parts A and B are unaffected.
- The change handicaps SO8, so it works against CC4. CC4 remains a valid pre-specified test of the configuration that was actually locked.
- It does change M7's framing: SO8's lower learning rate looks like a side effect of the code/artifact mismatch, not a neutral calibration outcome.

**Fix: a dev-only reproduction.**
1. Run the dev sweep on seeds 41601–41603 from an unlocked wrapper (`import dev_sweep_d416 as d; d.OUT_PATH = …/reviews/dev_repro_d416.json; d.main()`). Running the locked script as-is would overwrite the locked `dev_sweep_d416.json` and break the lock.
2. Log every gradcheck block's norms, error and cosine.
3. Compare `grid_results` and `parts_ab_dev_verification` field by field.
4. If the output is bit-exact, the addendum's explanation is wrong: correct it, and this drops to minor.
5. If it is not, register the deviation, report which config the locked code selects, and restate M7.

## MAJOR

### M1. `artifacts/seed_disjointness.json` was overwritten after the fresh run, and the addendum doesn't say so.

**Evidence.**
- The pasted file is stamped `22:20:24Z` and reports 4399 JSON and 744 PY files scanned.
- The locked REPORT §8 reports 4396 and 743, and Round 1 read a timestamp of 21:31:49.
- So the file was regenerated 26 minutes after the fresh run ended (21:54:00) and 48 seconds before the diagnostics ran (22:21:12).
- The new counts (+3 JSON, +1 PY) fit the untracked `../d417_zmath_working_context_curiosity/` study visible in git status. The new file's `clean = true` is reassuring about the current state.

**Consequences.**
- REPORT §8's SHA-256 for this file (`94f5199d…`) is now stale.
- The evidence that disjointness was checked before the lock is gone, so Round 1's timeline check can no longer be reproduced.
- The addendum's m5 "programmatic verification" checks the new file, not the one the run relied on.
- The addendum's m5 claim that the check ran right before the lock "via `&&`" can no longer be confirmed.
- Re-running `generate_report.py` now would silently change REPORT.md.

**Fix.**
- Restore the original from any copy that exists and hash-check it against `94f5199d…`. If none exists, disclose the overwrite in the deviations register.
- Send post-hoc disjointness runs to `reviews/` (the script has an `--out` option).
- Ask the coordinator to commit or back up the study directory now. Lock-time provenance currently rests on files that can be overwritten.

### M2. The lock-integrity statement claims checks the script doesn't do.

- The statement says `results_d416.json` and REPORT.md "remain 100% bit-exact untouched (verified programmatically)".
- `run_r1_diagnostics.py` hashes only the 8 files listed in the lock.
- It never hashes `results_d416.json` (reference value `1cc9bfc4…` in REPORT §8) or the replay file (`a226b482…`).
- No reference hash for REPORT.md exists anywhere, so nobody can verify that claim.
- There is circumstantial support: the rerun reproduces the stored replay probe point p\* to 5 decimal places.

**Fix:** add the two hash checks, record REPORT.md's hash now, and reword the statement to say only what was verified.

### M3. The Part C faithfulness remediation (Round 1's M6 and M8) contradicts itself.

**(a) The data contradict the explanation.**
- The addendum explains SO8's E₊ "0/20 faithful" as a 4D faithful ⊕ 4D quotient channel.
- An exact block-sum representation of that kind would have a near-zero gauge residual and a z-trace near 0, so it would count as NonTriv-z.
- But E₊/SO8 has NonTriv-z in only 4/20 seeds. In 16/20 seeds, R(z) is not a block-sum representation on the full 8D channel.

**(b) The requested measure wasn't computed.**
- Round 1 asked for the z-odd fraction on span(U). The addendum reports `(1 − z_tr)/2` on the whole channel instead.
- That number means something only when the learned map is close to a representation. E₊/Sp2 shows 0.717 even though E₊ has no faithful representation in Sp(2).

**(c) The diagnostic is used both ways.**
- §4 calls the strict count "overly strict" on E₊.
- M6 then cites "faithfulness in only 2/20 seeds" as evidence that SO8 fails on E₋.
- E₋/SO8 also has NonTriv-z of only 2/20, while its 1-hop error is 0.35 and its polarity-ID accuracy 0.836.

**Fix: an already-computed proxy.**
- `(Q_anti − Q_comm)/4` measures the z-odd share on the vectors the task actually transports.
- It gives 0.95 (E₋/Sp2), 0.16 (E₋/SO8), 0.05 (E₋/SO4), 0.51 (E₊/SO8), 0.26 (E₊/SO4) and 0.19 (E₊/Sp2).
- This supports a corrected version of the story: about half of the used subspace is z-odd for SO8 on E₊. It also shows SO8's E₋ weakness from behaviour, not from the strict count.

**Missing nuance (Round 1's M9).** On E₋, SO8's planning errors mostly land on the toxin goal (the antipode z·G), not on a miss.
- The toxin share among reached goals is 0.248, against 1 − polID = 0.164.
- Fitting hit and miss rates gives about 0.12 antipodal against 0.07 missed for SO8, and about 0.24 against 0.15 for SO4.
- So the z-blind geometries pay twice, once in identification and once in planning. The "a missed goal is cheaper" concern from Round 1 barely applies in these cells.

## MINOR

- **m1. The dense-grid ceiling covers only one dish variant.**
  - It was computed for seed 41611, which has `s_asym = −1`. I confirmed this from σ = 0.9264 at (0.3247, +0.5469).
  - The `s_asym = +1` dish has the same σ field mirrored in v₂, but the `0.16·v₁v₂` term in g_x is not mirrored. On the +1 variant the quiet quadrant lowers g_x instead of raising it.
  - My spot optimisation of the +1 variant gives |g|/σ ≈ 0.761 near (0.31, −0.57), so q ≈ 0.777 and the CC1 ceiling ≈ 0.758. This matches Round 1's hand estimate.
  - The conclusion (q < 0.85 everywhere, on every seed) survives because 41611 happens to be the more favourable variant.
  - Round 1's claim that the ceiling "doesn't depend on s_asym" was wrong.
  - Fix: report per-seed ceilings (`dish_s_asym` is stored), and drop "near Bayes ceiling +0.8114" for the pooled CC1.
- **m2. Two faithfulness wording errors.**
  - "Strict full-channel faithfulness in only 2/20" is wrong: all-channel faithfulness is 0/20, and 2/20 is the any-channel count.
  - The "Full-Block z≈−I" column reports the any-channel count. E₋/Sp2 shows 20/20 there, while its all-channel count is 18/20.
- **m3. Some comparison rows are identical by construction.**
  - The constant-q̂ and stakes-only CC3 rows come from one shared formula appended to both lists. The value 0.72 is never used.
  - They are correct: q̂ = 0.72 gives an expected gain of 0.88 > 0.35 in High and 0.22 < 0.35 in Low.
  - Label them as one analytical row. Likewise, note that the two C2 variants' CC1–CC3 columns are identical by construction, because `ep_coef` only enters q̂.
- **m4. The shuffled-q̂ ablation isn't exact.** The comment calls it an "exact seed-level expectation", but the rate-weighted mixture is exact only when the probe rate is 0 or 1; seed 41619 (0.696) is an approximation. It also transplants the shuffled body's decisions, which were made at its own probe points.
- **m5. Rounding mismatch.** E₊/Sp2 polarity-ID is 0.709 in the addendum and 0.710 in REPORT.md (0.7095 rounded two ways).
- **m6. The addendum generator hard-codes prose numbers.** This is the same pattern Round 1's m5 flagged.
  - Examples: the CC3 statistics in §1, the identity examples, the M6 and M7 values, and the "0.69–0.79" range.
  - They are all correct, but the identity, the "identical on 20 seeds" claim and the ranges should be computed and checked with `_require`.
- **m7. The C2 rerun has no integrity checks.** It doesn't check polish violations for the corrected bodies, and it doesn't rerun the locked body against its stored values.
- **m8. q̂ can never fall below 0.5.** It is computed as `Φ(max(0, proj)/…)`.
  - Under both no-information controls, q̂ averages about 0.52 instead of 0.50, and the High-stakes gate probes falsely 7–8.5% of the time.
  - This keeps the CC3 null at or below 0, but q̂ cannot express "worse than chance". Disclose it.
- **m9. The "cleanest" dissociation needs a caveat.** SO4's E₋ dev accuracy was still rising at the top of the learning-rate grid (0.924 → 0.980). State that the obstruction theorem rules out a faithful representation regardless: E₋ has no faithful 4D real representation, so Q_anti → 0 for exact maps. The polarity deficit is structural even though 1-hop accuracy isn't saturated.
- **m10. Round-1 leftovers.**
  - The m14 claim "no tie-break needed since d1 ≠ d2" is asserted but not shown.
  - q̂ is still rounded twice.
  - The blind arm's improvement as planning gets worse (R1 M9) is not discussed.
  - The interpretive prose written before results ("decisively beats") is not acknowledged.
  - "Zero decision changes" should read "zero gate-decision changes", since CC1 moved by about 3 episodes.

## Path to PASS

1. **Resolve C1** with the dev-only reproduction, using the redirected output. Register or correct the deviation, and restate M7.
2. **Fix provenance (M1, M2):**
   - restore or disclose the original `seed_disjointness.json`;
   - add hash checks for `results_d416.json` and the replay;
   - record REPORT.md's hash;
   - have the coordinator commit or back up the study directory.
3. **Rewrite the Part C faithfulness paragraph (M3).** Use the span-restricted measure or the `(Q_anti − Q_comm)/4` proxy, apply it the same way on E₋ and E₊, and add the antipode-error point.
4. **Apply m1–m10.** None of them changes a confirmatory number.

**Where the confirmatory numbers stand now:**
- **CC1, CC2, CC4:** the numbers are not in doubt.
- **CC3:** holds under its narrowed reading only.

If step 1 shows bit-exact reproduction and steps 2–4 are done, I'd expect a light Round 3 to reach PASS WITH MINOR REVISIONS.