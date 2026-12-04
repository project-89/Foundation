I recommend **APPROVE LANGUAGE-3**. Both R1 Majors are resolved and I found no Blockers or Majors. Every number you asked me to check reproduces live. Six Minors remain. All are wording, disclosure or record-keeping issues; none changes a locked result or a conclusion.

Nothing in the workspace changed. Everything ran with bytecode writing off, seeds ran in memory, and the report files were regenerated into memory only. Afterwards, file timestamps, the existing `__pycache__` files, and the git status of `living-mind` and `coherence-compression` were all unchanged. No Write tool was available, so this report exists only here.

## What I verified live

| Item | Result |
|---|---|
| **1. Locked files and caches** | 27/27 locked files match on hash and size. 8/8 caches match. Sealed test `c4844d28…` matches. |
| **1. Results and reports** | `results_d463.json` hash `01259681…` equals the hash recorded in the exploratory JSON. `REPORT.md` and `SPEECH_GALLERY.md` are byte-identical to fresh in-memory regeneration from the locked results. Their timestamps are unchanged since R1. |
| **1. Repo heads** | `living-mind` is at `de936b93` with 0 dirty lines. `coherence-compression` is at `7360afc6`, clean. `foundation` is at `72740286`. |
| **2. M1 overlap scan** | My own scan of the 19 earlier eval/cal files found 5,093 doc_ids and 38,918 sentences. Per-file hits match the addendum. |
| **2. M1 dropped docs** | 45 docs dropped: 44 share a sentence, plus 1 that shares only a doc_id. That explains R1's 44 vs the addendum's 45. My dropped list is identical to the JSON's. |
| **2. M1 clean subset** | 226 docs and 1,825 sentences remain. They have 0 doc_id hits and 0 sentence hits. I also found 0 hits after normalising sentences and 0 shared word 8-grams. Per-domain counts match. |
| **2. Stats on 226 docs** | My own exact Wilcoxon (full enumeration of all sign assignments, separate from their DP) plus Holm reproduces all 6 primaries exactly. All 6 pass. |
| **2. Gates on 226 docs** | I recomputed all 14 gates from the rows with my own code: 14/14 pass. `_summarize_and_score` gives byte-identical summaries for both datasets. Every gate number in the addendum matches. |
| **2. Live seed 46311 on 226 docs** | Ran in 87.2 s. All 366 fields are identical; hash `ae90aeb2…` matches the first stored row. |
| **2. MKN-4 access check (R1 m7)** | 337 non-hybrid calls made 0 MKN-4 accesses. 24 hybrid calls made 315 real accesses, so the counter actually works. The only access path is `d463_voice.py:564-565`. |
| **3. M2 contrasts** | All 10 contrasts match exactly. 12D vs 128D: −0.0401 (6/11/3, p = 0.1556) on 271 docs; −0.0047 (9/10/1, p = 0.992) on 226 docs. The 12D loss is stated explicitly in the addendum. |
| **3. Milestone wording** | `REPORT_ADDENDUM.md:11-23` claims causal necessity against physical ablations and weak/scalar/per-page baselines. It explicitly does not claim to beat the 128D or tuned discrete baselines, and does not claim fluent prose. |
| **4. AST check** | 0 violations, both on `d463_exploratory_m1_m2.py` alone and on the whole study directory (8 extra files). |
| **4. REPORT.md:13 correction** | The correction is accurate. The line says `q_w = 0.9945` and Σ_640 + Σ_320. The manifold metadata gives tau 3.5, chart blend 0.30, and `pol_thresh` 3.40229883. |
| **4. Coverage of R1 m3–m13** | All present in the addendum. m8 and m13 are promised future fixes. |

## Remaining findings (all Minor)

- **m1 — The 226-doc subset is not "strictly clean" at book level.**
  - All 45 Gutenberg docs in the subset (363 of 1,825 sentences, 19.9%) come from `chesterton-ball`.
  - That book also supplied 77 docs of d458's sealed test, 7 docs of d456's test and val sets, and 5 of d462's calibration set.
  - The addendum mentions `chesterton-ball` only as "d458 test & d462 cal". It leaves out d456 and never says it is d463's own test book. The same applies to `edgeworth-parents` (d463 val) and `austen-persuasion` (d463 cal).
  - One Brown file (`cc11`) is also shared with d456's test set.
  - Fix: describe the subset as clean at doc and sentence level, and name the reused books.
- **m2 — Wrong pool size in the recommended description.** `REPORT_ADDENDUM.md:56` says the test has "zero-overlap against 4,216 d457–d462 eval IDs". The real d457–d462 pool is 4,289 IDs, and it includes 5 doc_id collisions through `d460_ext_human_cal.json`.
- **m3 — Weak link between the exploratory script and its results.**
  - The script's timestamp is 29.9 s later than `results_d463_exploratory_m1_m2.json`.
  - The JSON records no hash of the script, and both files are untracked and outside the lock.
  - Risk is low: the JSON's purpose text and all 10 contrast labels appear word-for-word in the current script, the dropped-doc list matches, and seed 46311 reproduces exactly.
- **m4 — The addendum claims to cover R1 m1–m14 but misses two.**
  - It never mentions m2 (out-of-date code comments: `d463_atlas.py:7,12` still says `q_w = 0.9930`; `d463_probes.py:949-958` describes the old L3-4 design).
  - m14 appears in item 4's heading with no content. Line 12 still cites "3-seed python3 == python3 -O bit-parity" without R1's caveat that the check is weak by construction.
- **m5 — Promised fixes still open.**
  - R1 m8: the AST checker still silently accepts unknown flags such as `--extra-dir`.
  - R1 m13: the d463 study directory is still untracked in foundation's git (`??`), and the lock is not anchored outside this machine.
- **m6 — Wording slips in the addendum.**
  - "All scalar/EMA baselines (≤ +0.0021)" leaves out the per-seed oracle baselines, which score +0.0229 and +0.0198.
  - Line 22 calls C0 at "parity or slightly below" `Matched_ArgmaxKNN`. On the 226 docs the deficit is significant (0/11/9, p = 9.8e-4); the table shows this, the prose doesn't.
  - "L3-3, L3-4, L3-5 strengthen!" omits that L3-6 weakens (13/7/0, p = 0.021).
  - The "5,508 calls" are MKN-4 lookups, not generate calls.
  - The G9 non-contraction pool shrinks from 24 to 18 sentences on the 226 docs, which isn't mentioned.
  - G2 on the 226 docs uses the new runtime counter rather than the locked smoke test. That is stronger, but the switch is not disclosed.

The fixes for m1, m2, m4 and m6 are edits to the addendum only; no locked file needs to change.

## Final Verdict
Counts: 0 Blocker / 0 Major / 6 Minor
Disposition: APPROVE LANGUAGE-3
