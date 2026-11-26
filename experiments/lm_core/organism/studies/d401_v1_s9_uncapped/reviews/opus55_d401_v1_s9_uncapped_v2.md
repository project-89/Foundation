# Round-2 sign-off: `d401_v1_s9_uncapped`

**Verdict: PASS-WITH-REPAIRS, with no Round 3 needed.** G1–G3 pass with no loopholes I could find, and so do G4–G9. Every number I could recompute from the pasted JSON is correct. Fourteen small fixes remain. You can make and check them yourselves by re-running the generator. None of them can change a preregistered verdict. Two are checks rather than wording:
- The addendum says the 91 run files are unchanged, but it never re-hashes them.
- Claim 7's drop compares a baseline taken from the A2 runs with an outcome taken from the A3 runs.

**Scope:** As in Round 1, I had no file or shell access. "Verified" means I recomputed the value by hand from the pasted JSON or checked that two of the documents agree.

## 1. Blocking checks

**G1: PASS.**
- The lock is at 04:27:15Z. The earliest fresh timestamp and mtime are both 04:30:58Z, on `a2…d393_router__fixed_J16_s261`, the first job in run order. The latest is 10:19:07Z, on `a3…strict_router__full_local_s270`, the last job. So the runs went in the expected order.
- `n4_v1.json` is stamped 04:27:14Z, one second before the lock. That's required, because the lock includes n4's hash.
- The code checks all 90 timestamps and all 90 mtimes, not just the extremes.
- Comparing the times as strings is safe. Every way a format mismatch could go wrong (fractional seconds, seconds truncated from the mtime) produces a false FAIL, never a false PASS.
- The embedded timestamp matches the mtime to the second, so it's the time the file was written. That is the right quantity for peeking: no fresh result existed before the lock.
- An earlier run that was later overwritten can't be detected. That stays under P7.

**G2: PASS.**
- A missing key counts as a mismatch: n4's lookup returns `None` and fails, and fresh runs use the `not in d or …` test.
- 91/91 match. n4's `provenance.*_sha256` values equal the lock's.
- Because n4 predates the lock and carries the locked hashes, N4's bit-identity result applies to the locked code. This closes P4.

**G3: PASS.**
- The maximum across all 90 runs is 12, well below 32. By phase: G2 used 4–5 slots, Set-A 10–12, Set-A-Hard 7–9.
- The bounds are the same in every arm, as expected, since slot allocation doesn't depend on the router.
- One assumption: `*_slot_bounds` must be a high-water mark, or the slot bank must never free slots. Otherwise an end-of-phase count could hide an earlier peak. Confirm this with one sentence citing the code.
- Claim 1 stands without the "stream-only" narrowing.

## 2. G4–G9 and text fixes

| Item | What I checked | Result |
|---|---|---|
| G6 ratios | 663/36 = 18.417 and 594/12 = 49.5. All 16 per-seed sums (618, 6122, 3, 594, 574, 6200, 9, 663, plus the duplicated arms) | ✓ |
| G6 CIs | Poisson approximation gives ≈9.7–40.6 and ≈16.8–241, vs reported 9.64–40.45 and 16.86–240.7 | ✓ |
| G6 `ov10` | I enumerated the sign-flip distribution with midranks: 122/1024 per tail, so p = 244/1024 = 0.2383 at W = 15.5 | ✓ tie-exact |
| G7 | Matches my Round-1 table; G2 after Set-A-Hard is 0.217 / 0.300 / 0.199 | ✓ |
| G8 | A2 ΔG2 (strict_full vs d393_full): 7/1/2, p = 10/256. Common exact-G2 subset: p = 1/32. 64-rep drop: W⁻ = 1, p = 2/256. A3 flips: 12 vs 7. Accuracy means 0.8667 / 0.9049. U3 t-CI recomputed as [0.794, 0.939] | ✓ |
| G8 U4 | Per-seed onset counts sum to the cumulative curve at 16/24/32/48 for both arms; the interval bins sum to 663 and 594 | ✓ |
| G4 | Working-tree max mtime (2026-11-23T00:56:37Z) equals the lock's `v1_core_max_mtime_utc` | ✓ (any write or checkout would have bumped it) |
| G5, G9 | 0/11 digest diffs; 90/90 runs with 0 mismatches | ✓ (see R5, T8) |

**One G8 exception, a float tie.** The A3 accuracy contrast ranks float differences of accuracies that were rounded to 6 decimals. The true differences are multiples of 1/144, so the true statistic is W = 12 (midranks 2, 2, 2, 5, 5, 5, 7, 8, 9) with tie-exact p = 130/512 = 0.254. The reported values are W = 12.5 and p = 0.246. It's exploratory and the conclusion doesn't change.

**§5A text fixes:** All present. The exceptions are the missing U4 item and the reworded or dropped qualifiers in T1–T5.

**4C is worth keeping.** It turns a Round-1 inference into an exploratory test:
- The unrewarded `live_v1_std` stream leaves op_off flat: |Δ| ≤ 0.004, p ≥ 0.69 in all three arms.
- The rewarded adversarial stream lowers op_off in 28/30 seeds, with no increases.
- So the U3 FAIL comes from v1 forgetting under conflicting reward.

## 3. Repairs (self-certify; no Round 3)

**Checks to add to the generator**
- **R1. Re-hash `runs/` against `manifest_sha256.json`.** The header claims all 91 run files are bit-identical, but `untouched_files` covers only the 8 top-level files.
  - Only the 4 scripts are compared against an earlier reference (the lock). `REPORT.md`, `results.json` and the manifest are hashed but compared to nothing.
  - Account for the 4 dev s101 files: 5 files at lock + 90 fresh = 95, but the manifest has 91.
  - Optionally, report the largest per-file `mtime − timestamp_utc` gap as a sign of later rewrites.
- **R2. Claim 7 compares across tracks.** The 0.53/0.72/0.74 baseline comes from A2 `g2_test_acc_pre_stream`, and the 0.22/0.30/0.20 outcome from A3. Either assert per seed that A3's own G2 accuracy before Set-A-Hard equals A2's, or reword the claim. I made the same comparison in Round 1 without flagging it.
- **R3. Integerize before ranking in G8.** For accuracies, rank `round(acc·144)` differences. For other floats, rank `round(d, 9)`.
- **R4. Check the U3a invariant claim.** Errata item 1 says A3's "v1 changed 10/10" is enforced by a `raise`. My Round-1 wording only established a raise for the opposite case (v1 changing in A2). Grep `run_s9_uncapped.py`. If there's no raise for A3, call U3a an observed outcome. U3a holds either way.
- **R5. Compute the outcome text in the gate rows.** Some text is hardcoded and would still read the same on a FAIL:
  - G1 "90/90"
  - G2 "0 mismatches"
  - G4 "matches lock", "0 mismatches" and "0 runtime files"
  - G5 "+ 2 non-array" and "== factored_reads" (G5's pass condition doesn't even test that equality)
  - 4D "≤ 119 < 250"

  All of it is true today according to the JSON, but it's the same kind of problem as P6.

**Text**
- **T1. Add a U4 errata item.**
  - It should state that 18.42× and 49.50× supersede `REPORT.md`'s 18.395/18.40× and 49.66×.
  - It should also say that all triggers are both_new, and that whether they come from duplicate slots or cross-cue collisions is undetermined.
- **T2. Label the U4 boundary in claim 5.** Mark it "post-hoc, exploratory; cumulative rate over a prefix of the 64-rep stream". Add the per-presentation rate by bin:

  | Bin (eff. reps) | 0–16 | 16–24 | 24–32 | 32–48 | 48–64 |
  |---|---|---|---|---|---|
  | Rate per presentation | 0.00022 | 0.0016 | 0.0046 | 0.0067 | 0.0061 |

  The rate crosses 0.002 between the 16–24 and 24–32 bins, then levels off near 0.006.
- **T3. Seed 268.**
  - Write "weakest" (lowest post-stream op_off), not "degraded most"; per-seed pre-stream values aren't shown.
  - Note that the accuracy gap on that seed is 0.000 despite 12 flips.
  - Restore the "one-seed lead" qualifier.
- **T4. Fix the "silent op organ" sentence.** op_off switches the op organ off at test time on the post-stream v1. It is not a run where the op organ stayed silent throughout. Suggested wording: "v1 alone, evaluated with the op organ switched off, scored 0.883 < 0.90". My Round-1 wording needs the same fix.
- **T5. Restore a dropped qualifier.** The shared-readout explanation of the Set-A-Hard → G2 collapse remains a hypothesis until a W/c-freeze ablation tests it.
- **T6. Tighten two qualifications.**
  - "Working tree verified exact" should read "clean and identical to the locked tree at addendum time; organism max mtime 2026-11-23 predates the lock".
  - The register range 21.9–25.4 is A3 before the live stream; A2's is 21.4–25.5.
- **T7. Clarify "preserving the 2 exact ties".** Next to "tie=0" it reads as a contradiction. Say "two tied |d| pairs (3, 3 and 11, 11) given midranks; no zero differences".
- **T8. Say whether `elapsed` is compared in N4.** A wall-clock time can't be bit-identical across runs. If it isn't compared, the result is 0/9 arrays plus 2 summaries that weren't compared.
- **T9. Update the status line and add an anchor.**
  - Change the status line to "G1–G3 PASS; Round-2 sign-off 2026-11-26".
  - Commit the package now so there's an outside record from here on. `REPORT_ADDENDUM_R1.md`'s own hash isn't recorded anywhere.

## 4. Final verdict

**PASS-WITH-REPAIRS.** Promote the claim block once R1–R5 and T1–T9 are in, the gate rows still read PASS, and R1 shows 91/91. Two results would change this:
- If R1 finds any hash mismatch, the verdict becomes FAIL pending investigation.
- If R2 shows A3's G2 accuracy before Set-A-Hard differs from A2's, reword claim 7 as a comparison between the A2 and A3 runs.

Plan mode was on, but this is a read-only review, so nothing needed changing. I couldn't re-hash anything on disk this session; R1 covers that.