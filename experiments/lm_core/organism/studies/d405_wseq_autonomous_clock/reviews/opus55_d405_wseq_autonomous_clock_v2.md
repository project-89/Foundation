# Round-2 Sign-Off: `d405_wseq_autonomous_clock` (W_seq v2.3)

**Final verdict: PASS-WITH-REPAIRS.** No Round 3 and no new runs are needed. Four small fixes remain (R1–R4 below), and the author can check them by regenerating the report. Two of the three text errors came from the claim I drafted in Round 1.

**How I checked.** This session still has no shell or file tools, and plan mode is on, so I changed nothing. I worked from the pasted packet:
- I read the generator diff line by line.
- I checked every number in the promotable claim against `audit_crosscheck_extract.json` and against hand totals from the §6 per-seed table.
- I re-ran the Holm arithmetic for all four families.
- I compared the module hashes in the lock-time import trace with the report-time trace.

I could not hash files, open `determinism_s322_py.json`, or re-run anything.

---

## 1. Text and claim repairs (§4 items 1–11, plus the §5 claim block)

My Round-1 §4 listed 11 text items; I count the §5 claim block as item 12. All 11 items were applied. The claim was adopted almost word for word; the only additions are the seed-322 re-run, the measured ITI length and the EP/rollout inhibition bounds. Every mean, W/T/L count, Holm p-value and sign-test figure in the claim matches the computed values. Three things still need fixing:

- **R1 — one claim CI is mis-rounded, and the error is mine.** The A3 contrast "versus `C0` `−3.0 pp` (CI `[−7.1, +1.1]`)" should read **`[−7.0, +1.0]`**.
  - The computed bounds are −7.046 and +1.046. I rounded the 2-dp values (−7.05, +1.05) a second time.
  - The other 9 CIs in the claim round correctly.
- **R2 — the A1 wording "they then differ only in pacemaker noise" is too strong, also mine.**
  - `C2b_scaled_N64` uses a later encode window ([0.25, 0.40]) than `C2c`/`C2d` ([0.05, 0.18]). Its gate also opened inside the cue window on 19/20 seeds.
  - So the +40 pp J7.5 test (`C2c` vs `C2b_scaled_N64`) changes two things at once. The clean equal-r√N comparison is `C2c` vs `C2d`.
  - Suggested fix: retitle A1 "Gate latency and pacemaker noise account for…". Add one sentence saying the contrast is two-factor, and list "`C2b_scaled` on the `C2c` encode window" as untested.
  - §2 of the report already discloses the window difference, so only the claim needs this.
- **R3 — qualification 4 claims more than the generator asserts.** It says "`max_refrac_inh_during_roll = 0.0` across all scored rollouts". The generator asserts this only for the three A2 `C5` arms (T2).
  - The T3/T4 `C5` arms and the A4 arms show no `rRoll` value and have no assert.
  - Fix: either limit the wording to the T2 arms of A2, or report and assert `rRoll` for the other homeostat arms.
  - If the 40-tu T4 probe records inhibition, say it is not a scored rollout. It would also directly support the claim that the homeostat causes the 29.5-tu self-quench.

## 2. Generator repairs (G1–G6)

| Item | Status | Notes |
|---|---|---|
| G1: max \|ΔC\| split by arm type | ✓ | 0.0 for `iti_seq_scale = 0` arms (asserted), 1.466e-10 for live-ITI arms, printed in scientific notation. The partition comes from name lists, not from each arm's config, and the "12/9" counts are typed in. `C5_260tu` has ΔC = 0.0 and may be misclassified. Harmless to the claim. |
| G2: C4 gap computed | ✓ (partial) | (2π − 6.26 + 0.05)·200/2π = 2.3296 ✓, and 0.738 at `enc_lo = 0` ✓. Only `pm_quiet_phase_hi` is read from config. `enc_lo` and the 200-tu period are typed in. |
| G3: dev code hash | ✓ | Per-file asserts plus full dict equality against the lock, so the dev run used the frozen code. |
| G4: 2^m sign-flip check | ✓ | Correct; details below. |
| G5: display fixes | ✓ | "±" now labeled everywhere, D→A header fixed, §6 shows `C5_sa_fhn_200tu` (identity with `C5_liveITI` asserted), four-way −8 breakdown added. |
| G6: wording | ✓ | "ZERO imports" and "346 checks" replaced with honest wording. Nit: `deterministic_reexecution_seeds_verified: 3` counts 3 runs on 2 seeds and is typed in. |

**Why the G4 code is correct:**
- It builds every one of the 2^m sums by meet-in-the-middle and asserts the count is exactly 2^m.
- The statistic, |2·W⁺₂ − S₂|, is proportional to |W⁺ − W⁻|, which is the right two-sided rule.
- Comparisons use exact integers, and the result is asserted equal to the DP p-value (to 1e-12) and to the runner's stored p-value (to 2e-8).
- It uses a different ranker (`rankdata`) and a different algorithm from the DP. Only the zero-dropping rule is shared, and that is part of the test's definition.

## 3. Shard-1 determinism (seed 322)

The generator checks `determinism_s322_py.json` against shard 1:
- full seed-record equality, ignoring only `seed_runtime_seconds`, so all 21 arms are covered;
- `optimize == 0`;
- code hashes and lock hash match;
- lock ≤ start ≤ finish timestamps.

The manifest reports `shard1_seed322_py_vs_shard1: true`. I accept this from the code logic and the manifest, but I did not open the file myself.

I also compared the import traces by eye: all 12 module hashes recorded at lock time match the report-time trace. With re-runs now covering both shards, P-b is closed as far as it can be. The qualification wording ("clean git state plus bit-exact re-execution of `321`/`322`") is accurate.

## 4. The 7 locked files

- **Verified through the hash chain:** both code files (manifest hash = lock's frozen hash, asserted), `PREREG_LOCK.json` (`a1dcc46f…` matches the lock hash embedded in every result file at run time) and `results_dev.json` (`93b192c1…` matches the lock).
- **Not directly verifiable from this packet:** both shards and `results_fresh.json`. Their timestamps, embedded lock hash and every statistic are unchanged to the last digit, but this packet does not include their Round-1 hashes.
- **R4:** run `shasum -a 256` on those three files and compare against the Round-1 manifest (`f1cffce2…`, `31bc95a7…`, `62bdf9cd…` expected).

## Optional generator hardening (not required for promotion)

- **`python -O` would strip every check.** All verification is done with `assert`. Add `if not __debug__: sys.exit(...)`, or use explicit `raise`.
- **The cross-check file reports zero lint errors before lint runs.** `audit_crosscheck_extract.json` is written with `markdown_table_lint_errors: 0` before the lint step. Write that field after linting, or drop it.
- **Read the remaining constants from config:** dt = 0.01 and 16 episodes (behind 143.1 tu), α_u = 0.04 and 0.58 (behind 21.7 tu), and the A1 geometry strings. The 143.1-tu figure is derived from ITI clamp-step counts; per-ITI it would be ≈152.6 tu if there are 15 ITIs rather than 16.
- **Assert the claim's test-level numbers** (CIs, Holm p-values, W/T/L, hash prefixes). That assertion would have caught R1. Also compute the typed-in sentence "`321, 326, 338` … `[0.000, 0.001]`".
- **Assert the lock-time and live module hashes are equal.** I only checked them by eye.

**What would complete the sign-off:** R1–R3 applied to the claim block, R4 hashes matching Round 1, and a clean regeneration.