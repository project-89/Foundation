# Round-2 sign-off: `d402_mute_home_partB`

**Verdict: PASS-WITH-REPAIRS, with only small repairs left.** The confirmatory `PASS` stands. None of the R1 statistics changed, and every new number I could recompute matches. The R1 repairs are done in substance. P4 was the one finding that could have hurt the study, and it resolves in the study's favour.

What remains is small and cannot change the verdict:
- one new arithmetic error;
- a table-rendering defect that was already in R1 (I missed it then);
- a gap between the T4 wording and when R13(b) actually ran;
- missing provenance for the new descriptive numbers.

None of this needs a re-run.

You asked me to confirm zero regressions, zero new arithmetic errors and all 9 Open Checks closed. I can't confirm any of the three:
- the 64-run line is both a regression and an arithmetic error;
- 4 of the 9 check outputs weren't pasted, or were pasted only in part.

**Readiness for integration:**
- **Tags:** tag both commits now.
- **Merge:** merging `9b0dee9b0` into `W2` doesn't depend on the report and can go ahead.
- **Wait:** the bundle commit and the `LEDGER.md` / `DESIGN.md` updates should wait for the 9 items in §4.
- **No Round 3:** I'll sign off on a diff that touches only those items plus the regenerated hashes.

**Limits:** as in R1, I worked only from the pasted text. I had no shell or file tools, so I recomputed everything by hand and changed nothing. Plan mode was on but no Write tool was available, so I wrote no plan file either.

---

## 1. The 9 Open Checks from R1 §5

| # | Check | Output pasted? | Status |
|---|---|---|---|
| 1 | Six locked-file SHAs at `12e1fb544` | yes | ✓ all six match the expected values |
| 2 | `LEDGER.md` contains `8849aa9e` at `9b0dee9b0` | yes | ✓ at line 120 |
| 3 | SHA of `exposure_only.json` at `9b0dee9b0` | yes | ✓ `8849aa9e…` |
| 4 | Which branches/tags contain `9b0dee9b0` (P5) | **no** | Still open. The report says the commit exists only on a detached HEAD. Tag it now. |
| 5 | Ancestry of `c51950498` vs the lock (P4) | **no** | When R13(b) ran is settled by the timestamps and the dev manifest (below). But the report states the reverse ancestry ("`12e1fb544` is an ancestor of `c51950498`") with no command output behind it. |
| 6 | Commit timestamps | yes | ✓ all four convert correctly to the UTC times in the report |
| 7 | `ls` of the locked vs actual Cohort 1 directories (P1) | **no** | Still open. This is what shows there is no second Cohort 1 run under the locked path. |
| 8 | mtime of the Gate verdict file (P2) | yes | ✓ 19:10:35Z, which is 4h 57m 13s before Cohort 1 launched at 00:07:48Z |
| 9 | Analyzer greps (G2, H8) | partly | The S8 lines are there and confirm the analyzer applies `abs()` (G2). The greps for `r0_life_stats` and `archived_reference_ranges` are missing, and H8's labelling depends on them (item 4). |

**P4 is resolved, and in the study's favour:**
- The lock commit is at 15:58:50Z. The dev run launched at 16:01:43Z with `git_head: 12e1fb544`, and a run takes about 7 h (25,078 s by the manifest). So no R13(b) result could have existed when R3 and T1 were frozen.
- The `c51950498` recorded at the end of the run is the HEAD of the shared `W2` worktree moving while it ran.
- That gives a bonus check. The dev run shows that `runtime_record.git_head` is read at the end of a run, and all 80 confirmatory runs record the lock SHA there. So no confirmatory run saw HEAD move.
- Two follow-ups are still needed in the text (items 3 and 8).

## 2. The Required items

| Item | Status | What's left |
|---|---|---|
| P1 | Logged | Call it the *locked* path, not the "template" path. Paste the `ls` output (check 7). The generator still doesn't check the Cohort 1 `out_json` paths (item 7). |
| P2 | Closed | Say "locked name", not "template name". |
| P3 | Closed | — |
| P4 | Closed on timing | Log R13(b) as a deviation and state what it means for T4 (item 3). "Solely" and "never seen" need wording scoped to the evidence, or the diff (item 8). |
| P5 | Documented | Tag now rather than "on promotion". |
| P6 | Closed | The Stage 2 command uses a relative path; give its working directory. |
| P7 | Mostly closed | The bundle path isn't named; it is `…/mute_home_partb_cohort1/promotion_bundle/`. The script that produced `external_evidence_verified.json` isn't in the bundle (item 4). |
| H1 | Closed | — |
| H2 | Closed in `REPORT.md` | `audit_extract.json` still says `pass_ni: true` for both safety-only endpoints (item 5). |
| H3 | Closed | — |
| H4 | Closed | §6 gives `c51950498` as the candidate's code version, but the process started at `12e1fb544` (item 8). |
| H5 | Added | Doesn't account for when R13(b) ran (item 3). |
| H6 | Closed | — |
| H7 | Closed | Wording nits only (§7). |
| H8 | Numbers correct | Must be labelled as computed after the results by code outside the lock (item 4). |
| H9 | Added | "End-of-life slow-bell amplitude" may not match the field name `slow_mean` (item 6). |
| G1 | Partly | The docstring and the "Recorded Value (Source)" heading are honest now, and many cells are computed. About 15 hard-coded values remain: one is wrong (item 1) and a few could silently mislead (item 7). |
| G2 | Closed | `abs()` is confirmed in the analyzer (S8 block, l. 1263–1271). Seed order holds three ways. The 8 values are distinct and match position by position. For 2807 and 2808, the verdict's seed-keyed `cl_ctx_rows` denominators (5.434794, 4.609459) equal the extracted unit0 medians for those seeds. One grep for `valid_pairs` would settle it completely. |
| G3 | Closed | I re-derived the enumeration and got 1/256, 2/256 and 1/65536, as before. On −other_end the lone negative has rank 1, so W = 34. Tie handling by midranks is correct, and the B4 ties are exactly 0.02. |
| G4 | Mostly closed | Three gaps remain: the Cohort 1 `out_json` check, the `.get()` defaults, and the operating-characteristic `[1:5]` slice (all item 7). |
| G5 | Closed for hashes | I confirmed the count of 172 files:<br>• 96 Cohort 1 run files<br>• 3 Cohort 1 top-level files<br>• 7 dev files<br>• 65 Cohort 2 files<br>• 1 Gate file.<br>The extraction script is still missing (item 4). |

**Optional items 1–13:** all done, or properly deferred (item 12 goes into `LEDGER.md` at promotion). A few small notes are in §7.

## 3. Arithmetic check of the new R2 numbers

**Everything else matches:**
- two-sided Clopper-Pearson bounds 0.336267 and 0.284914; life-level bounds 0.450720 and 0.393038;
- Monte Carlo standard errors 0.0027, 0.0027 and 0.0034;
- the pooled S8 from the medians (4.8207925 / 4.841309 − 1 = −0.004238) and all 8 signed per-life values;
- all 16 `c6/recalls` ratios;
- the band-level r0 ranges and their 18,768-row total; the life-level total of 1,081,235 rows;
- 25,627,749 law-trace calls (the sum of the 16 per-run counts); 389,481.2 s = 108.19 h;
- the 4h 57m and 1h 08m gaps;
- the dev figures 0.86°, −0.194801 and −0.016502.

**One error.** §2 says "2 arms × 16 seeds = 64 runs", but 2 × 16 = 32. The 64 is 16 seeds × 2 arms × (life + controls). R1's "32 lives + 32 controls" was correct, so this is a regression. It comes from a hard-coded string, which is exactly the risk G1 was about.

There are no uninterpolated `{…}` placeholders. The only braces in the report are LaTeX inside ordinary (non-f) strings.

## 4. R2 repairs (all small; none touch the statistics)

1. **Fix the 64-run line** (see §3).

2. **Escape the pipes in tables.** In GitHub-flavoured Markdown, an unescaped `|` splits a table cell even inside backticks.
   - The §4.1 and §4.2 headers contain `` `|δ - π|` ``. That gives 11 header cells against 9 in the delimiter row, so neither table renders. These are the core B1 tables.
   - The §2 operating-characteristic row contains `P(PASS | equiv)` three times. On GitHub that row gets cut off, losing its numbers and the pointer to T4.
   - The defect was already in R1; I missed it.
   - Fix: escape as `\|`, or write `abs(δ − π)` and `P(PASS; equiv)`. Then check that 6 tables render (§6).

3. **R13(b) and T4.**
   - The prereg defines R13(b) as an optional *pre-lock* check, but it ran after the lock. Log that as a deviation in §2.1.
   - Then add one sentence after the T4 quote: R13(b)'s results did not feed the pre-lock simulation, so T4's assumption that the null rates come from monopole-trained bodies applies in full. As written, T4's "unless … R13(b) … is run", read next to §6, suggests the opposite.
   - Also state whether the prereg attaches any stop/go rule to R13(b). If it does, report how R13(b) came out against it.

4. **Provenance of `external_evidence_verified.json`.** Several quantities come only from this file, and the code that produced it isn't in the bundle: the band-level r0 (H8), the signed S8 values, the all-homes figure of −1.34%, `pos0_wins`, and the hashes of the `.pkl` and `.npz` files.
   - Add the extraction script, hashed, with its exact command line.
   - In §3.1 and §4.2, label those quantities as computed after the results by code outside the lock, and as descriptive only.
   - If the grep confirms the locked analyzer produces no band-level r0, log that omission as a deviation too: T2 required it, and it was supplied afterwards.
   - The word "verified" in the filename overstates what was done. "Extracted" is accurate; otherwise say what it was verified against.

5. **Safety rows in `audit_extract.json`.** Add `role: "safety_only"` and `ni_claim_permitted: false`, and rename `pass_ni` in those two entries (for example to `nominal_pass_ni_not_a_claim`). This is the machine-readable version of H2.

6. **H9 definitions.** Quote the analyzer lines that compute `slow_mean`, `nonband_ctx_slow_med` and `read_share`, and make the text match the code. The name `slow_mean` suggests a mean over the 512 presentations, not an end-of-life value.

7. **Hard-coded values in the generator that could mislead.**
   - **Seed 2803 sentence:** the code takes `out_2803 = …[0]` and the text says "one" life. Require exactly one out-of-range life, and separately require Δ < −m for that seed. Being above the archived range and being beyond the margin are different tests; here they happen to coincide.
   - **Simulation boundary values:** `scenarios[1:5]` assumes the order of the scenarios. Select the boundary scenarios by label.
   - **"The remaining 7 seeds…" sentence:** compute "Δ ∈ [−0.0267, +0.1207], yielding p_inf = 255/256" rather than hard-coding it. Drop "yielding", because p_inf comes from all 8 seeds.
   - **Cohort 1 output paths:** check that every Cohort 1 `out_json` sits under the directory actually used.
   - **Standing-configuration checks:** `.get(key, default)` passes when the key is missing, so it checks nothing. Require the key to be present, or document which keys are absent and cite the locked launcher's default.
   - **The rest:** the other hard-coded values are currently correct. Render them from data, or add a `_require` check, when convenient. They are: the parent timestamp, 4h 57m, 1h 08m, 172, ≥ 0.8556, 2803, k = 20, "1.000 on all 16 lives", 2807/116 and 2808/19, the N6 exposure bar, and 0.65 / 0.85 / 0.35.

8. **Wording.**
   - **P1/P2:** change "template" to "locked".
   - **P4:** for "solely" and "never seen", either paste `git diff --stat 12e1fb544 c51950498` showing that no organism code changed, or write: "the artifacts show R13(b) launched after the lock; no earlier R13(b) run is recorded."
   - **§6:** describe the comparison as "launched at `12e1fb544` (HEAD was `c51950498` by the end of the run) vs archived `A32l_1303`".
   - **Provenance:** give the Stage 2 working directory and the bundle path.
   - **Timing labels:** change "manifest wall CPU-h" to "summed per-run wall-clock hours". If the in-process `seconds` field measures elapsed time rather than CPU time, say "elapsed hours" there too.

9. **Paste the remaining Open Check outputs** (§6).

## 5. Integration order

1. **Now, independent of the repairs:** create annotated tags on both commits and push them. Right now only a detached worktree HEAD keeps `9b0dee9b0` alive. A `git worktree remove` followed by garbage collection can delete it.
2. **Merge `9b0dee9b0` into `W2`** with `--no-ff`. Never rebase or cherry-pick it.
   - If `LEDGER.md` conflicts, keep `9b0dee9b0`'s line 120 exactly.
   - Then check that `git merge-base --is-ancestor 9b0dee9b0 HEAD` succeeds and that the exposure file still hashes to `8849aa9e…`.
3. **Before anyone reproduces Stage 4:** the bundle currently sits inside the Cohort 1 input directory, with copies at `promotion_bundle/runs/cohort1/C1_d32_*.json`. Move it out, or confirm that the analyzer doesn't search that directory recursively (grep in §6).
4. **After items 1–9:**
   - Regenerate under both `python3` and `python3 -O`, and `cmp` the two sets of outputs.
   - Make the results commit:
     - the bundle, the extraction script and `reviews/`;
     - a `LEDGER.md` entry with the SHAs of the final verdict, `REPORT.md`, `audit_extract.json` and `manifest_sha256.json`, plus the three analyzer commands and the analyzer run-count statement;
     - the `DESIGN.md` status.
   - Confirm that `git diff --stat <merge> HEAD -- <locked files>` is empty.

## 6. Remaining read-only checks

```bash
cd /Users/parzival/workspace/foundation-d402-lock
S=experiments/lm_core/organism/studies/d402_mute_home_partB
R=/Users/parzival/workspace/foundation-scratch
git merge-base --is-ancestor 12e1fb544 c51950498 && echo lock-is-ancestor          # P4
git log --oneline 12e1fb544..c51950498; git diff --stat 12e1fb544 c51950498          # P4 "solely"
git branch -a --contains 9b0dee9b0; git tag --contains 9b0dee9b0; git worktree list  # P5
ls -la $R/mute_home_partb_runs/                                                      # P1, P2
find $R -name 'C1_d32_28*' -not -path '*/mute_home_partb_cohort1/*'                  # P1: expect no output
grep -n "valid_pairs *=" $S/analyze_partb.py                                         # G2
grep -n "r0_life_stats\|band.*r0\|archived_reference_ranges" $S/analyze_partb.py     # H8
grep -n "slow_mean\|nonband_ctx_slow_med\|read_share" $S/analyze_partb.py            # H9
grep -n "glob\|os.walk\|listdir" $S/analyze_partb.py                                 # bundle inside the input dir
python3 -c "import json;print(json.dumps(json.load(open('$S/PREREG_LOCK.json')),indent=1))" | grep -n -i -A3 r13   # R13(b) rule
pandoc -f gfm -t html <bundle>/REPORT.md | grep -c '<table'                          # expect 6 (local render only)
```

## 7. Optional nits

- **"Removed in all 9/9":** that was my R1 wording, but 2 of the 9 homes never collapsed under `monopole`. More exact: "no collapse under `unit0_phasor` in 9/9 homes, including all 7 that collapsed under `monopole`."
- **Out-of-range values in both directions:** unit0 seed 2808's other_end (0.0093) is below the archived minimum of 0.00935, and its certified share (1.000) is above the archived maximum of 0.99497. Both are in the favourable direction; reporting them would make the disclosure symmetric.
- **§1 wording:** "must vanish on at least one Hopf fiber (generically on finitely many)". "Generically" belongs to how many fibers, not to whether there is one. Also say that `unit0_phasor` is discontinuous on {w₀ = 0}, because that is how it escapes the theorem.
- **Interpretation note:** "can fall below 1" should be "can differ from 1", since four CL-all ratios are above 1.
- **Analyzer run count:** label it as the operator's own statement, and move it to `LEDGER.md`.
- **P2 evidence:** `stat -f '%SB'` (the APFS creation time) is stronger evidence than mtime.
- **Thresholds and reviews:** read the thresholds from the prereg, and record the hashes of `reviews/` in the `LEDGER.md` entry.
