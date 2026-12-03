**R2 verdict: `APPROVE_WITH_SCOPING`, with 0 Blockers, 0 Majors and 2 non-blocking Minors.** The plan file couldn't be written (Write is disabled in this session), so the verdict is here only. All probes ran as `python3 -I -B` from `/tmp` and nothing in the repo changed.

## 1. Custody
- **Lock:** `run_d448.py --verify-lock` returns verified, 12/12, lock hash `e8ec3478…d378d`.
- **Diff:** `git diff --name-status 2789b118e HEAD` adds only `REPORT_ADDENDUM.md` and the two files in `reviews/`.
- **Sealed files:** the worktree is clean. `REPORT.md`, `results_fresh.json`, `parity_receipt.json` and `PREREG_LOCK.json` are unchanged.

## 2. R1 findings against the addendum
Every R1 finding is adopted, and no overclaim remains.

| Finding | What I checked |
|---|---|
| B1 (WAD-2) | Oscillator superiority is withdrawn. All arm values match the sealed results: +0.7332, +0.2362, +0.6760, +0.5383, +0.5220, AlwaysSpeak accuracy 0.7063, p = 9.54e-5. The losing seed 44816 is 0.6533 vs 0.7058, a gap of −0.0525. |
| B2 + Neon M3 (WAD-3) | The +0.4160 primary is withdrawn and H4 = 0.9972 is disclosed. Against NoReplay, I recomputed +0.2226 overall, 20/0/0, from the sealed per-seed rows. The Dom 0 gap of +0.6323 is the pre-registered secondary and passed. I reproduced the 81/256 tied dev configs; the first tie is the sealed config (0.9917). |
| M1 + Neon M2 (WAD-1) | I rebuilt the commuting Z₆ comparator and re-ran the dev selection over all 120 labellings. Fresh score 0.6976; LiveMind wins by +0.1760, 20/0/0, smallest per-seed margin +0.0556. The new operator facts also check out: commutator 0.0, orthogonality 0.0, det 1.0, min ‖A−I‖ = 4.899. The minimum `perm_obs_div` is 0.46601 (20/20 seeds). The old Abelian arm is below 0.30 on 7/20 seeds (minimum 0.236). |
| M2 + Neon M2 | The hand-coded S₃ operators, prototypes and coset lift are disclosed. All line references are correct. |
| Neon M1 | The memoryless-table ties (0.8611 on WAD-1, 0.8705 on WAD-4) are disclosed, and the multi-step memory claim is withdrawn. |
| M3–M5 (WAD-4) | The +0.3670 primary and S4 +0.3583 are now sanity checks. The 0.0 invariance is confirmed. The two-template slot filler is disclosed. Gates #4, #5 and #6 are withdrawn. |
| m1–m7, Neon m1–m5 | All adopted. The comparison chains at `d448_body.py:296` and `:328-333` are there as described. `FixedNorm_Gate` equals `AlwaysWait` on 20/20 seeds. |

## 3. Remaining Minors (non-blocking)
**m1 — WAD-2 win/tie/loss is attributed to the wrong comparator.**
- `REPORT_ADDENDUM.md:12` and `:51` place "18/1/1, p = 9.54e-5" next to AlwaysWait. That record is against the best comparator on each seed.
- The tie on seed 44827 is with `RandomMatched` and `ShuffledEvidence` (both 0.7858), not AlwaysWait (0.7600).
- Against AlwaysWait alone, LiveMind is 19/0/1 with a mean gap of +0.0572; the primary's mean is +0.0559.
- At `:22`, "dev screen 3/4 vs AlwaysWait" is garbled. The 3/4 counts the primaries that won on all 20 fresh seeds; WAD-2 is the one that did not.

**m2 — Post-hoc numbers need a label.**
- The retained +0.1760 / p = 1.91e-6 (WAD-1) and +0.2226 overall (WAD-3) were not pre-registered. They come from referee probes or the sealed per-seed rows, outside the corrected primary and secondary families. The addendum should say so.
- Name the labelling used for the Z₆ comparator: dev re-selected (0,5,1,3,2,4), tied with (0,1,5,3,4,2). With the sealed labelling it scores 0.6358.
- Say "strongest commuting comparator tested" rather than "strongest commuting".

## Nits
- **`:29`:** the median of the tied set is 1.000; 0.997–1.000 is its interquartile range, and the full range is 0.975–1.000.
- **`:34`:** 0.898 and 0.311 match the code's commuting and non-commuting accuracy (after the first step). My own R1 figures, 0.872 and 0.282, do not come out under the code's metric. Cite only 0.898 and 0.311.
- **`:41`:** only the `perm_obs_div` and live-score parts of Gate #1 stand. Its abelian ≥ 0.30 condition holds on the 20-seed mean only.
- **`:4`:** the three Commit-2 files are proven unchanged by git, not by the 12-file lock.
- **`:39`:** I did not reproduce the LeakyCore probe chain (0.8639 → …). It comes from Neon's own run and differs from the sealed 0.8667 and 0.5083, so say which seeds it used.
- **`:51`:** "AlwaysSpeak = 0.7063" is accuracy, not utility.

## Credit to record
- **WAD-1:** given the true S₃ law, the agent beats the strongest commuting comparator tested by +0.1760 (20/0/0).
- **WAD-2:** calibrated confidence gating beats fixed, random and shuffled policies.
- **WAD-3:** the 3-way mode set beats the 2-way {Learn, Skip} NoReplay ablation.
- **WAD-4:** the architectural detachment invariance unit check holds exactly (0.0).
- No credit for oscillator superiority on any rung.

Three probe scripts and their logs (`d448_r2_*`) are left in `/tmp`; they are outside the repo.
