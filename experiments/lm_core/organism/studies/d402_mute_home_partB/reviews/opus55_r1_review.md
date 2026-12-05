# Post-results confirmatory audit, Round 1: `d402_mute_home_partB`

**Verdict: PASS-WITH-REPAIRS.** The confirmatory `PASS` stands. I recomputed every statistic I could, and each one matches the analyzer to within 1e-6. Nothing drifted from the lock, and the artifacts show no blinding breach. The repairs fall into three groups: what `REPORT.md` claims and how it words it, the record of how and where things were run, and the checks inside `generate_report.py`. None of them needs a new run or a re-analysis, and none can change the verdict. Don't cite or archive `REPORT.md` until the required repairs in §5 are done and the report is regenerated.

**Limits.** I worked only from the text you pasted. This session had no shell and no file access, so I did all the recomputation by hand. Items that need git or the filesystem are marked **OPEN**, and §5 lists the read-only commands that settle them. I changed no files.

---

## 1. Preregistration and blinding

### What holds
- **Commit history:** `7f5b28658 → 12e1fb544 → 9b0dee9b0`. The second commit changes exactly the two allowlisted files. The exposure step ran at the lock commit and the final verdict at `9b0dee9b0`, both on clean trees, with `dev_dryrun=false` everywhere.
- **Manifests:** all 16 Cohort 1 and 64 Cohort 2 launch events carry the lock SHA. The manifests contain only `launch` and `completed` events (16/16 and 64/64): no failures, kills or reruns. No replacement or extension seeds were used.
- **No drift from the lock:**
  - margins 0.02 ×4 and 0.10 ×2
  - α = 0.05 and 0.05/6 = 0.008333
  - thresholds 0.65 / 0.85 / 0.35
  - the N6 exposure bar (9 ≥ 4 homes, 5 ≥ 3 lives, 7 ≥ 2 collapsed)
  - `zero_tolerance`, the seed blocks and both n
- **Gate results agree:** `stage2.cohort2_decision` is identical, field for field, to the final verdict's `cohort2_decision`.
- **Run order:** the last Cohort 2 completion (11-26 19:10:30Z) comes before the first Cohort 1 launch (11-27 00:07:48Z).
- **Blind evaluation set:** `exposure_only.json` contains only monopole values. Its 9-row fingerprint matches `ol_swap_rows` row for row (seed, home, ratio to 1e-6), so the B1(i-OL) evaluation set was fixed blind. That is a real design strength.
- **Peeking:** the artifacts can't rule out that someone looked at raw Cohort 1 JSONs before `9b0dee9b0`. But once `exposure_met=True`, the protocol left no choices open: no extension, replacement or rerun path. So peeking could not have changed the procedure.

### Findings
- **P1: the Cohort 1 output path differs from the lock, and the report doesn't say so.**
  - The locked `cohort1_seq_dir`, the locked manifest path, and the `--cohort1-dir` in both locked Stage 3/4 commands are all `foundation-scratch/mute_home_partb_runs/cohort1_d32`.
  - The Cohort 1 manifest's `out_json` paths point to `foundation-scratch/mute_home_partb_cohort1/`.
  - So either Stage 3/4 ran with a `--cohort1-dir` that isn't the locked one, or a symlink or copy bridged the two directories. Cohort 2 paths do match the lock. **OPEN.**
- **P2: the artifacts don't prove the Gate verdict was written before Cohort 1 started.**
  - The prereg's `--out` file is `stage2_gate_verdict.json`; the bundle file is `stage2_gate_confirmatory.json`. The rename is undocumented.
  - The verdict file has no timestamp. So the R7 stop rule (verdict written before Cohort 1 launches) is proven only by run order, not by the verdict itself.
  - This had no effect, because the Gate passed. But "Blinding sequence **verified**" overstates what the artifacts show. **OPEN.**
- **P3: the third Gate arm was never run, and the report doesn't say so.** The prereg's Stage 2 says "~4.2 CPU-h across 3 arms". Only 2 arms ran: 64 runs, `exploratory_power_ceiling: null`, and 3.13 h, about 2/3 of the 3-arm budget. The arm was exploratory and doesn't touch the verdict, but it needs a line.
- **P4: the timing of the R13(b) dev run matters, and it is unstated.**
  - The dev run's `git_head` is `c51950498`, which is neither the lock nor its parent.
  - The prereg defines R13(b) as a pre-lock check. `PREREG_LOCK.json` records the R13(a) result but not R13(b)'s. The REPORT says only "prior to launching Cohort 1".
  - It matters because R3, the rule that makes the two read-hygiene endpoints safety-only, is what makes `PASS` possible. If `-share_other_lit_at_end` had been a primary non-inferiority endpoint at m = 0.02, its sign-flip p would be 22/256 = 0.086, and `share_certified` would also exceed 0.05, so the result would be `INCONCLUSIVE`.
  - R3 is justified on its own by the archived σ_Δ of about 0.09, which is what earlier rounds approved. But R13(b)'s read-hygiene result was the one bad dev result (−19.5 pp, see H4). The report must state when it was first seen relative to the freezing of R3 and T1. **OPEN.**
- **P5: the stage-3 commit could be lost.**
  - `9b0dee9b0` was committed in a detached worktree, and the final verdict cites it. If it isn't on a branch or tag, removing the worktree and garbage-collecting can delete it.
  - Fix: tag and push both `12e1fb544` and `9b0dee9b0`, and integrate by **merge** (rebase or cherry-pick rewrites the hash).
  - Any later commit, such as committing this bundle, falls outside the allowlist. The locked analyzer will correctly refuse with HARNESS_ERROR at later HEADs, so reproduction must check out `9b0dee9b0`. Document that.
- **P6: the analyzer outputs don't record their inputs.** Neither `exposure_only.json` nor the final verdict records the input directories or the `--exposure-sha256` argument. So the artifacts can't show that the SHA check was actually exercised. Record the exact Stage 2, 3 and 4 command lines in `LEDGER.md`.
- **P7: the report bundle isn't tied to the original evidence.**
  - `manifest_sha256.json` doesn't list `analyze_partb.py`, the launcher or the other study scripts. So the folder `generate_report.py` reads from (`HERE` in the script) is a separate bundle of copies, not the in-repo study directory.
  - The inputs to B2–B4 are effectively tied to the originals, because the generator reproduces the analyzer's statistics from the copies.
  - The inputs to B1, S8 and r0 (`*.final.pkl`, `*.r0.npz`) are neither in the bundle nor hashed. Neither are the original files the analyzer actually read.

---

## 2. Independent arithmetic

### Endpoints
I recomputed from the per-seed raw values. Δ = unit0 − monopole, with the sign flipped for "other end" and "leak" so that higher is better. t-quantiles: t₇ = 2.364624, t₁₅ = 2.131450.

| Endpoint | Recomputed mean / SD | 95% t-CI | Sign-flip p_ni / p_inf | Match |
|---|---|---|---|---|
| B2 eval (Δ in units of 1/384: 0,−4,−3,0,+2,−1,+1,−1) | −0.001953125 / 0.0051616 | [−0.0062683, +0.0023621] | 1/256 / 256/256 | ✓ |
| B3 no_filler (all 16 lives = 1.000) | 0 / 0 | [0, 0], degenerate | 1/256 / 1 | ✓ |
| B3 −other_end | 0.0259379 / 0.0820782 | [−0.0426811, +0.0945569] | **2/256** / **255/256** | ✓ |
| B3 certified | 0.0009845 / 0.0464399 | [−0.0378404, +0.0398094] | 1/256 / 1 | ✓ |
| B4 train_success_B (units of 1/576: 14×0, +2, +8) | 0.0010851 / 0.0035225 | [−0.0007919, +0.0029621] | 1/65536 / 1 | ✓ |
| B4 −leak_eval | 0.0002674 / 0.0012509 | [−0.0003992, +0.0009340] | 1/65536 / 1 | ✓ |

- The only nontrivial sign-flip count is −other_end. Seed 2803 is the one negative value of Δ + m (−0.013416), and no positive value is small enough to offset it. That leaves exactly 2 subsets with sum ≤ 0, so p_ni = 2/256 and p_inf = 255/256.
- Wilcoxon: W⁺ = n(n+1)/2 on five endpoints, so p = 2⁻ⁿ. On −other_end the single negative is also the smallest |value|, so W⁺ = 35 and p = 2/256. All match.

### Physical and descriptive results (B1, S8, r0) and run counts

| Item | Recomputed | Match |
|---|---|---|
| Clopper-Pearson one-sided 95%, k = 9 | 1 − 0.05^(1/9) = 0.2831288 | ✓ |
| Clopper-Pearson one-sided 95%, k′ = 11 | 1 − 0.05^(1/11) = 0.2384042 | ✓ |
| B1(i-OL) | 9 homes / 5 lives. Monopole collapsed: 7 (all but 2801/88 at 0.772 and 2803/67 at 0.862). Monopole range 0.081799–0.862102. unit0 range 0.855641–0.998789. 0 fails. All 9 ratios recomputed from the absolute columns to 1e-6 | ✓ |
| B1(i-CL-all) | 11 homes / 6 lives. Range 0.918321–1.027161. 0 fails. All 11 ratios recomputed to 1e-6 | ✓ |
| B1(i-CL-ctx) | m = 2, exactly the two context-role CL-all homes (2807/116, 2808/19). Their `near_pi` values match. 0 fails | ✓ |
| B1(ii) r0 | p05 range 0.48427–0.484444; min range 0.39723 (2804)–0.457455 (2808); 8 × 135,150 + 35 = 1,081,235 lit rows; frac < 0.25 = 0 | ✓ |
| S8 | pooled 0.00424; per-life 0.00124–0.05238; 0 lives > 0.20 | ✓ |
| Read-hygiene shares | `c6_count / owner_recalls` on all 16 lives (e.g. 2803 unit0 = 38/143 = 0.26573) | ✓ |
| Null-baseline max per seed (§5.1) | 0.2682, 0.2682, 0.2630, 0.2448, 0.2344, 0.2734, 0.2734, 0.2552 | ✓ |
| Law-trace calls (Cohort 1, including read-cert) | 25,627,749 (> 25.6M) | ✓ |
| Cohort 1 CPU-h | 389,481.2 s from the in-process `seconds` field = 108.19 h | ✓ (label it; see optional item 3) |

**No discrepancy of 1e-4 or more anywhere.** Every 4-decimal value in the report is consistent with its source. The only case near a rounding boundary is 2803/67's unit0/power ratio. Recomputing it from the absolute values gives 0.979849…, so the reported 0.9798 is correct.

### Sensitivity figures
These are new numbers for context, not discrepancies.
- **Bounds counted by life instead of by home:** OL 0/5 lives gives 0.4507; CL-all 0/6 lives gives 0.3930.
- **Two-sided 95% Clopper-Pearson upper bounds:** 0.3363 (k = 9) and 0.2849 (k′ = 11).
- **OL and CL-all overlap:** they share 5 (seed, home) pairs: 2801/88, 2803/67, 2803/123, 2807/116, 2808/19. They are not independent replications, so never pool them into k = 20.
- **Simulation error in the operating-characteristic numbers (4,000 Monte Carlo draws):** ±0.0027 on 0.9708, and ±0.0034 on the 0.0500 boundary value.
- **Wall-clock total:** the manifests sum to 406,074.5 s = 112.80 h.

---

## 3. Claim scope and honesty

### What holds
- **T1 is verbatim:** the read-hygiene statement matches the prereg string character for character, in both §3.2 and §7.4.
- **B1(i-CL-ctx) with m = 2 is not claimed:** it is marked descriptive-only in §3.1, §7 "What is NOT shown", and `audit_extract`.
- **Dev seed 1303 is not pooled:** it is excluded from all confirmatory statistics and labelled dev-only.
- **The not-supported list is complete:** no superiority claim, no phase-vs-`power_ceiling` separation, no claims outside the locked scope, no claim that mute homes change behaviour. The excluded-configuration list is also complete.

### Findings
- **H1 (required): §7 "What IS Shown (Confirmatory)" item 2 overreaches.** It promotes S8, which is a defect guard, and B1(ii), which T2 defines as descriptive, to confirmatory findings. It also gives them a mechanistic label ("Hopf singularity avoidance"). Neither appears among the prereg's permitted claims. Move them to a "Guards and descriptive diagnostics" subsection. Replace "zero lit steps approached the singularity" with "no lit row had r0 < 0.25 (minimum 0.397)".
- **H2 (required): the safety-only rows hint at a non-inferiority claim.**
  - The §3.2 table prints p_ni and Wilcoxon p_ni for both safety-only rows. The note under T1 then points out "nominal p_ni ≤ 0.0078". That is the retroactive upgrade by implication that T1 exists to block.
  - Seed 2803 alone deteriorated beyond the margin (−0.1134 on −other_end). That single seed is what makes p_ni = 2/256.
  - Fix: show "n/a (safety-only)" in those cells. Change the outcome from "PASS SAFETY" to "No inferiority detected (safety-only)". Replace the note with a neutral one stating that 2803's Δ is beyond −10 pp.
- **H3 (required): a bad descriptive result is left out.**
  - The final verdict carries `archived_reference_ranges`, which the REPORT omits. For other-lit-at-end the archived monopole range is [0.00935, 0.17617].
  - unit0 on seed 2803 is 0.2657, above the archived maximum. All 8 concurrent monopole lives fall inside the range.
  - Report the ranges, and flag this out-of-range life next to T1.
- **H4 (required): §6 reports the dev run selectively.**
  - It lists the favourable dev-1303 results and leaves out its read hygiene: other_end 0.0151 → 0.2099 (−19.5 pp, also above the archived maximum), certified −1.65 pp, owner recalls 199 → 162.
  - Report all of it, or drop the section.
  - Also add three things:
    - the dev comparison is unpaired across code versions (`c51950498` vs the archived A32l run);
    - change "verified" to "checked";
    - the dev home does not count toward the m ≥ 3 threshold. Without that sentence, 2 + 1 = 3 invites exactly that reading.
- **H5 (required): the T4 caveat is missing.** The REPORT quotes P(PASS) = 0.9708 and P(FAIL) = 0.0293 without T4: the candidate-body null rates for CL-all, CL-ctx and S8 in that simulation were assumed from monopole-trained bodies.
- **H6 (required): "eliminates" is stronger than the permitted claim.** The prereg's wording is "removes slow-bell collapse … (k homes)". Use "removed in all 9/9 (OL) and 11/11 (CL-all) tested homes". Next to the Clopper-Pearson bounds, add that homes are clustered by life: 4 of 9 OL homes come from seed 2803, and OL and CL-all share 5 homes. Report the life-level bounds (0.451 / 0.393) alongside.
- **H7 (required): the §1 maths is imprecise.**
  - Equivariant readouts don't "descend along" the Hopf fibration. They are sections of the Hopf line bundle over S², which has degree 1, so every continuous one must vanish somewhere: generically on one fiber, which is codimension 2 in S³. The monopole case is stated correctly.
  - `unit0_phasor`'s defect at w₀ = 0 is a phase discontinuity, or a zero if the implementation regularizes w₀/|w₀|. It sits on the fiber {w₀ = 0} (a circle in S³, a complex line in ℂ²), not on a "ray".
  - "Dynamically repelled" is a hypothesis with descriptive support only.
- **H8 (required): band-level r0 statistics are missing.** T2 requires "life/band r0_p05, r0_min, frac<0.25". Only life-level statistics are reported. Add band-home r0 statistics from the `.r0.npz` files, or log the omission as a deviation.
- **H9 (minor): B1(i-CL-ctx) also acted as a defect guard.** Say that the guard passed (0/2 fails) while the claim is withheld. Define `slow_rel` and `read_rel` (what is 1.2316 relative to?), and report each home's count of pos==0 wins (R12 requires ≥ 16).

### Interpretation notes (no repair required)
- **B1(i) shows the designed behaviour, not a discovery.** If the law is r_home·w₀/|w₀| as §1 says, its modulus equals r_home at every step, which is the same quantity `power_ceiling` uses. So unit0/power can fall below 1 only through the slow bell's response to the phase motion. B1(i) therefore confirms the implementation and the bell's insensitivity to phase (≥ 0.856). That is worth confirming, but it was expected by design. The informative results are B2–B4, S8 and the safety test.
- **Post-hoc dose-response (not in the prereg, label it if used).** Across the 9 OL homes, monopole/power rises with |δ − π| (Spearman ρ = 0.883), consistent with anti-phase cancellation. The observed SDs of every endpoint fall at or below the archived σ_Δ values, so the simulation's assumptions were conservative.

---

## 4. `generate_report.py`

### What holds
- No bare `assert`. The directory walk is sorted, JSON is written with `sort_keys`, and dotfiles and `__pycache__` are excluded.
- The exact 2ⁿ sign-flip enumeration and its tolerance are correct.
- It cross-checks against the analyzer's outputs, and T1 matches the prereg.
- Byte-identical output under `python3` and `python3 -O` proves only that no logic depends on asserts. It does not prove the output is reproducible on another machine or library version (see G3 and G6).

### Findings
- **G1 (required): the script and report overstate what was independently checked.**
  - The docstring says it "re-verifies EVERY statistic independently", and the report table is headed "Verified Value". In fact B1 rows, S8 and r0 are not recomputed (the bundle has no `.pkl` or `.npz` files); they are only checked against thresholds. The runtime-environment row ("single-threaded BLAS/Numba") isn't checked at all.
  - Many report cells are hard-coded text rather than computed values: the operating-characteristic row, the environment row, the law-trace row, the two CL-ctx bullets, the "k = 9" and "k′ = 11" headings, every number in §7, and "135,122", "home 102", "0.86°" and "6.74 CPU-h" in §6.
  - All of them currently match the data. Render them from the extracted values, or add a check that each literal equals its computed value.
- **G2 (required): S8 per-life values are matched to seeds by position.**
  - `s8_per_life_rel_diffs` has no seed keys and its length is never checked.
  - The verdict field isn't named "abs", yet the script relabels it `per_life_abs_rel_diffs` and tests `x > 0.20` and `pooled <= 0.10` without `abs()`.
  - Fix: check the length is 8, confirm the analyzer writes the list in seed order (**OPEN**), and use `abs()`.
- **G3 (required): the Wilcoxon column is not preregistered, and its value depends on the scipy version.** Label it "non-preregistered generator cross-check". With tied values (B2; B3 no_filler, all tied; B4 train_success_B, 14 ties), `scipy.wilcoxon(method="exact")` can switch to a normal approximation in some versions, with only a warning, which would change the report's bytes. Compute it by enumeration with the existing matrix of sign patterns, or drop it.
- **G4 (required): checks that tie the inputs together are missing.**
  - Hashes:
    - SHA of `PREREG_LOCK.json` and `joint_oc_decide.json` against `git show 12e1fb544:…`, and against the prereg's own `oc_json_sha256`;
    - analyzer, launcher, simulation-script and test SHAs against the prereg's recorded values;
    - read the exposure SHA from `LEDGER.md` at `9b0dee9b0` instead of a hard-coded constant.
  - `exposure_only.json`: check its `git`, `dirty`, `dev_dryrun` and `mode` fields. Check the N6 counts against its own fields instead of a hard-coded 7.
  - `stage2.cohort2_decision == verdict.cohort2_decision`.
  - The verdict's list fields:
    - `valid_seeds` equals the seed list;
    - `baseline_invalid_seeds`, the missing-candidate list, law-trace failures, identical-arms (`e9`), probe errors, discordant runs, `s3_null_fails` and `hard_fails` are all empty;
    - `s8_ok` is true.

    The report header's "zero replacements" depends on these.
  - Manifests:
    - event types are only `launch` and `completed`;
    - exactly one of each per (seed, arm[, part]);
    - every launch has the lock SHA, `dev_dryrun=false` and `allow_rerun_killed=false`;
    - `out_json` sits under the locked directory. This last check would have caught P1.
  - Run JSONs:
    - the standing configuration: `write_keys`, `context_mode`, `bank_source`, `write_gate`, `read_phase`, `bank_strike`, no pacemaker, T = 2, R = W = 64. The §7 scope claim rests on these.
    - thread environment variables, if recorded;
    - identical numpy/numba/llvmlite/machine versions across arms.
  - `_require(T1_VERBATIM == prereg[...]["read_hygiene_T1_exact"])`.
- **G5 (required): hash the external evidence.** Hash the `.final.pkl` and `.r0.npz` files and the original scratch files of every copied input into the bundle manifest (see P7).
- **G6 (optional):**
  - compare deltas element by element, and compare p-values as integer counts rather than with a 1e-5 tolerance;
  - read α and the thresholds from the prereg;
  - compute `meets_confirmatory_claim_threshold` instead of hard-coding it;
  - open files with `encoding="utf-8"` and `newline="\n"`, and close the manifest file handles;
  - record python/numpy/scipy versions in `audit_extract.json`.

---

## 5. Verdict and repairs

**Verdict: PASS-WITH-REPAIRS.** The confirmatory `PASS` is upheld. Do the required repairs, regenerate, and record the new hashes in a post-results commit that does not touch any locked code.

### Required
1. **Deviation and provenance log** (new §2.1):
   - the Cohort 1 directory (P1);
   - the Gate-verdict rename and missing timestamp (P2);
   - the Gate arm that was never run (P3);
   - the exact Stage 2, 3 and 4 command lines (P6);
   - the bundle's location (P7).

   Change "Blinding sequence verified" to "consistent with manifests and git", and list what the artifacts cannot prove.
2. **Durability:** tag and push `12e1fb544` and `9b0dee9b0`, integrate by merge, and document that reproduction requires checking out `9b0dee9b0` (P5).
3. **Bind the evidence:** hash the pkl/npz files and every original whose copy is in the bundle (P7, G5).
4. **§7 item 2:** move S8 and B1(ii) to "Guards and descriptive diagnostics" (H1).
5. **Read hygiene:** remove the p_ni display and note for the safety-only rows, report seed 2803's −11.3 pp, and add the archived ranges with the out-of-range 0.2657 (H2, H3).
6. **§6, dev seed 1303:** disclose all of it (the adverse read-hygiene result, the unpaired comparison, that it doesn't count toward m), and state when R13(b) ran and was seen relative to the freezing of R3 and T1 (H4, P4).
7. **T4 caveat** next to the simulation numbers (H5).
8. **Wording:** "eliminates" → the prereg's "removes … in the k tested homes", plus the clustering caveat with life-level bounds (H6).
9. **§1 maths** corrections (H7).
10. **Band-level r0 statistics**, or a logged deviation (H8).
11. **Label Wilcoxon** as non-preregistered, and make it independent of the scipy version (G3).
12. **Generator fixes** G1, G2 and G4, then regenerate and re-hash.

### Optional
1. Define `slow_rel` and `read_rel`, and report the pos==0 win counts (H9).
2. Report S8 per-life values with their signs, and define how the pooled figure is computed. A pooled 0.42% against a per-life median of about 2.2% suggests the signs are mixed.
3. Label the CPU-h figure as in-process seconds, and give the 112.80 h wall-clock total.
4. Change "Stage 3/4 Cohort 1" to "Stage 3 Cohort 1 runs".
5. Add the two-sided Clopper-Pearson bounds (0.3363 / 0.2849).
6. Mark the [0, 0] confidence interval as degenerate because the endpoint is at ceiling.
7. Show `c6/owner_recalls` counts in §5.1.
8. Write p = 1/65536 instead of "1.5e-5".
9. Give the Monte Carlo standard errors for the simulation numbers.
10. State the identical-arms check explicitly: 0/8 in Cohort 1, 0/16 in Cohort 2.
11. Add the B1 interpretation note from §3.
12. Add a one-line attestation in `LEDGER.md` of how many times the analyzer was run on Cohort 1 data before `9b0dee9b0`.
13. G6.

### Open checks (read-only)
```bash
cd /Users/parzival/workspace/foundation-d402-lock
S=experiments/lm_core/organism/studies/d402_mute_home_partB
for f in PREREG_LOCK.json joint_oc_decide.json analyze_partb.py run_partb_launcher.py run_joint_oc.py test_analyze_partb.py; do
  printf '%s ' "$f"; git show 12e1fb544:$S/$f | shasum -a 256; done
# expect df80bdea… 87c4ff7e… ceced036… 7665f883… 31bb085b… 3ea9162f…
git show 9b0dee9b0:experiments/lm_core/organism/LEDGER.md | grep -n 8849aa9e
git show 9b0dee9b0:$S/exposure_only.json | shasum -a 256          # expect 8849aa9e…
git branch -a --contains 9b0dee9b0; git tag --contains 9b0dee9b0  # P5
git merge-base --is-ancestor c51950498 12e1fb544 && echo pre-lock   # P4
git show -s --format='%h %cI %s' c51950498 12e1fb544 9b0dee9b0
ls -la /Users/parzival/workspace/foundation-scratch/mute_home_partb_runs/ \
       /Users/parzival/workspace/foundation-scratch/mute_home_partb_cohort1/ | head -40   # P1
stat -f '%Sm' -t '%Y-%m-%dT%H:%M:%S%z' \
  /Users/parzival/workspace/foundation-scratch/mute_home_partb_runs/stage2_gate_verdict.json  # P2 vs 00:07:48Z
grep -n "s8_per_life_rel_diffs\|archived_reference_ranges\|r0_life_stats" $S/analyze_partb.py   # G2, H8
```
