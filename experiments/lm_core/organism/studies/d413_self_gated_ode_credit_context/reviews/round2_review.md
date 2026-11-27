# Round 2 referee sign-off: Stage 1B `d413_self_gated_ode_credit_context` (W_seq v2.5)

## VERDICT: **PASS**

I sign off on the reporting package exactly as hashed in `PATCH_ADDENDUM.json`. The preregistered outcome has not changed. The study is **not promotable**: SG4 failed on seed 371 (`ep_grad_rel_err = 6.495e-06 > 0`). That holds even though 4/4 primary and 5/5 secondary tests are Holm-significant.

The sign-off has two conditions. Neither needs another review round:

1. **Coordinator commit.** Commit the full artifact set unchanged.
   - Check every hash against `PATCH_ADDENDUM.json`.
   - Confirm that `results_fresh.json` (`7a30f1c9…`) has the same hash it had in the Round-1 REPORT §7.3. My Round-1 review did not record that hash, so I cannot check it.
2. **Errata file.** Commit a short errata file with E1–E8 (§4) alongside the package.
   - Do not regenerate `REPORT.md` to apply them. That would break the hash chain I checked below.

**Scope:** I worked only from the pasted artifacts. I had no access to files on disk and changed nothing.

---

## 1. Locked files, seeds and verdict

- **Simulator and runner are unchanged.**
  - The hashes for `seq_organism_v2_5.py` (`33f49003…`) and `run_d413.py` (`031b0333…`) are the same in `PREREG_LOCK.json`, `PATCH_ADDENDUM.json` and both §7.3 tables.
  - The patched generator checks both against the lock on every run, and the report could not exist if that check had failed. This assumes the generator is the pasted source (`3194390c…`), which is self-attested.
- **Lock is unchanged.** The generator checks that `results_fresh.json` embeds `sha256(PREREG_LOCK.json)`. Its hash, `c5969f1a…`, is the same in REPORT, extract and addendum.
- **Backup is the locked original.** The generator checks that `sha256(generate_report_locked_backup.py)` is `5e0d1a62…`, the locked hash.
- **No sign of a re-run.**
  - The fresh-run timestamps (19:27:41.213Z → 19:57:34.486Z, lock 1.36 s earlier) match Round 1.
  - One confirmatory execution is self-attested.
  - The diagnostic re-runs only Phase 1 of seed 371, read-only, and feeds no test. It reproduced the stored `6.495473854473742e-06` to all 16 digits, which incidentally also confirms determinism on a second seed. The ledger should still list this replay (E8).
- **The verdict was not softened in substance.** The header reads "NOT PROMOTABLE", SG4 is marked "FAILED", and the verdict condition `prim_sig_w == 4 and sg4['all_invariants_pass']` is unchanged.
  - **One correction to my own Round-1 advice (Minor 19).** Renaming the token removed "FALSIFIED" from the preregistered vocabulary. The `else` branch now also prints "SG4 FAIL" for *any* non-CONFIRMED outcome. That is correct for this data only (see E1).
- **Report invariance under `-O`.** The report hash is the same under `python3` and `python3 -O` (`a9c69d7c…`). The archived extract comes from the `-O` run (`python_optimize_flag = 1`).
- **The diff file is consistent.**
  - It contains 26 unified hunks, which group into the 6 logical changes. Every hunk's start line equals the previous start plus the running line delta, for a net change of +192 lines.
  - I spot-checked the line counts of four hunks and several added blocks against the full patched source; all matched.
  - Byte-level completeness still needs a `patch --dry-run` by the coordinator.

---

## 2. Checklist verification

### Critical

| Item | Status | Evidence / residual |
|---|---|---|
| **C1** | **RESOLVED** | **Header:** names the verdict, seed 371 and 6.495e-06.<br>**SG4 bullet:** retitled "FAILED".<br>**§5:** has separate Train-EP and Audit-Probe columns and an SG4 Gate column (PASS / PASS / FAIL).<br>**§6:** gives per-seed rel err for T2, T4 and SG23.<br>**Window separation:** stated in both the claim box and §5.<br>**§5.1:** headed exploratory; script and output hashes appear in the manifest and the addendum.<br>**No softening:** no "effectively passed" language anywhere.<br>**Residual:** an unsourced "880/880" (E3); a latent formatter bug (§5). |
| **C2** | **RESOLVED (5 non-material omissions)** | **Itemized:** all six logical changes.<br>**Regex hit:** the quoted hit matches extract `dev_script_regex_hits = [361, 380]`.<br>**p-values:** attributed to the locked runner, and the patched verifier matches them within 1e-7.<br>**Verdict and backup:** the verdict condition is unchanged; the backup equals the lock hash.<br>**Omissions:** five small hunks are not itemized (E2). None changes a number or the verdict. |

### Major

| Item | Status | Residual |
|---|---|---|
| M1 | **Resolved** | **Done:** the mechanism is described as shuffling `shuf_contexts`, "matched update norm" is gone, and the sign-test failure is in the claim box. The zero-cost A_s table is present (I reproduced r = 0.6133).<br>**Residual:** "confirming" overclaims (E4). |
| M2 | **Resolved** | **Done:** "removing the −8 offset"; gaps, the −22 onset cap (peak 16.79) and the −10 suppression are all in the claim box, along with a scaffold summary and the list of window switches.<br>**Residual:** "autonomous branching" survives once (E6). Onset *duration* is not reported (successor). |
| M3 | **Resolved** | R ∈ {+1, 0, −1}; the `first_gate_open_sample` read is disclosed. |
| M4 | **Resolved (disclosure)** | The 21-per-seed / 420 teleports and the `onset=1` probe on OnsetOFF are disclosed, and the teleport column is scoped to continuous-clock arms. The arm-matched sensitivity check was not run; say explicitly that it is deferred to the successor. |
| M5 | **Resolved (disclosure)** | **Gap:** no misfile counter, which is correctly deferred.<br>**Wording:** "reflect 1 extra unused-register carving" is an inference; write "implies" (E8). |
| M6 | **Resolved** | NoElig is called no-learning; S1's confounds and SG3b's pathway confirmation are stated; the 16/20 equality is verified.<br>**Residual:** "quenches" conflicts with the worst case of 1.74 (E5). |
| M7 | **Resolved** | 11/20 seeds were mismatched and 1 failed; that onset and refrac are the only terms tested is disclosed; the fixes are deferred to the successor. |
| M8 | **Resolved** | **Done:** addendum, full manifest, hash mismatch flagged, normalization caveat added.<br>**Residual:** the patch history (`622fe8…`, Round-1 REPORT `e7c4ed81…`) is not recorded as superseded. The addendum pins `results_fresh.json` and the determinism files only through the REPORT hash (E8). |
| M9 | **Maximum possible** | One execution is stated. The commit is the coordinator's condition. The diagnostic replay is missing from the ledger (E8). |
| M10 | **Resolved** | "+0.983 (same body)". |
| M11 | **Resolved** | S4 is scoped correctly; the 19/20 censoring is stated; "A4c-style" with an unverified-parity note; OnsetOFF is described as bimodal. |

### Minor

- **Resolved:** 1, 2, 3, 4, 5, 7, 9, 12, 14, 15, 16, 17, 18, 20.
  - For 5: I hand-verified the sign-flip permutation results (§3).
- **Resolved with a caveat:**
  - **8:** disclosed, plus the incidental second-seed check.
  - **13:** worst case shown, but see E5.
  - **19:** done, refined by E1.
- **Moot here:**
  - **6:** the tables show the exact DP values, so the runner's rounding does not reach the report.
  - **11:** locked, and has no effect on any number.
- **Open: 10.** Stale or falsified text in the locked files is still undisclosed. That includes the `seq_organism_v2_5.py` docstring claim "preserving exact zero EP perturbation", which this run falsified (E7).

### Minimum for sign-off

| # | Status |
|---|---|
| 1 | Met. C2 has errata (E2). |
| 2 | Met. M1–M4 and M10 are corrected, and the scaffold summary is in the claim box. |
| 3 | Met. Both exploratory tables are merged into §5.1 and labelled exploratory. |
| 4 | Met locally with full hashes. The commit is condition 1. |
| 5 | Met. No audit-protocol fix touched 361–380. |

---

## 3. What I recomputed (all match)

- **SG3a sign-flip permutation.**
  - The non-zero magnitudes in twelfths are {1×4, 2, 4, 5×4, 6, 8, 9, 10}; they total 63 and the observed signed sum is 55.
  - A sign pattern is at least as extreme when its negative set sums to ≤ 4 or ≥ 59. There are 28 such subsets on each side, so p = 56/16384 = **3.42e-3**.
- **S5 sign-flip.** The single loss (−12.5) has the smallest magnitude, and the smallest positive diff is 25, so p = 4/2^19 = **7.63e-6**.
- **Other tests.** The remaining tests have no losses, so p = 2/2^m.
- **M1 correlation.** A_s sums to 246 (mean 12.3), and every value is even, as A = 2X requires. Pearson r = 94.60/√(90.20·263.80) = **0.6133**.
- **Shuffled arm.**
  - 8 seeds ≥ 75%, 3 seeds ≤ 8.3%, 6 ties with SelfGated.
  - Mean 138/240 = 57.5%; SelfGated 193/240 = 80.42%.
- **MidReset = NoElig on 16/20 seeds.** The exceptions are 365, 368, 377 and 378.
- **OnsetOFF.** 4 seeds score ≥ 60% (361, 369, 370, 374); mean 310/20 = 15.5%.
- **M6.** 19/20 seeds hit the 80-tu ceiling (378 reached 71.6); mean 79.58.
- **Other ratios.** 0.332/0.220 = 1.51; e^(−200/38) = 0.52%; −10 filing at 250 steps per carving gives 750 / 500 / 1500, and 762.5 implies one extra carving.
- **Seed-371 decomposition.**
  - `onset_frozen_only` equals `all_frozen` exactly, and `refrac_frozen_only` equals `all_active` exactly, so onset alone causes the error.
  - Probing the matched cue gives 0.0.
  - Because the replay is bit-exact, the `ord_rng` reconstruction behind the 11/20 mismatch list is also validated.
- **Hash chain.** It is consistent across REPORT, extract and addendum.
- **Literal claims in the generator.** Every hardcoded number I could check against the data matched: 0.0574, 11/6/3, 4.39e-3, 9.40e-3, +37.92, 16.79, 4/20, 19/20, 8/3/6, 16/20.

---

## 4. Remaining observations (errata file E1–E8; none changes a number or the verdict)

- **E1 — Verdict token.** Use the preregistered token as the machine verdict and add a reason derived from the failing condition: `PARTIAL_OR_FALSIFIED (SG4 FAIL)`. If `results_fresh.json` stores a runner verdict, quote it.
- **E2 — Hunks missing from the C2 itemization:**
  - the verdict-label string change;
  - the tie-free check's rounding, changed from 10 to 12 decimals (it ran 0 times either way);
  - removal of `import math`;
  - the generator now *requires* the exploratory diagnostic files to run, which couples the confirmatory report to post-hoc artifacts;
  - the §2 tables dropped the raw exact sign-p column (the values are still in the extract).
- **E3 — "880/880 training EP windows on SG23" has no data source.**
  - The bit-exact replay makes 16 + 56 = **72** `present_cue(run_ep=True)` calls per seed, which is 1440 across 20 seeds, not 880 (44 per seed).
  - Source the number from a counter, or strike it.
- **E4 — M1 overclaims.**
  - Seeds with net-zero alignment (A_s = 12) range from 0% (361, 374) to 91.7% (369), and seed 378 scored 83.3% at net −4. r² ≈ 0.38.
  - Change "confirming" to "supporting a credit-dependent component".
- **E5 — "Quenches fast registers before t_outcome" holds only on average** (mean 0.105). The worst case is 1.74, about 3.1× `LIT_THRESHOLD = 0.553`, in every arm. The identical maximum across arms suggests an early episode before the arms diverged.
- **E6 — SG2 bullet wording.** Change "autonomous branching" to "self-timed branching within a harness-aligned gate window".
- **E7 — Disclose the stale or falsified text in the locked files** (Minor 10).
- **E8 — Ledger hygiene:**
  - list the seed-371 Phase-1 replay;
  - record `622fe8…` and `e7c4ed81…` as superseded;
  - add direct hashes of `results_fresh.json` and the determinism files to the addendum;
  - record the file mtimes in UTC. The diff header times (13:00:54 and 13:25:23) carry no time zone. They fit the addendum's 20:26:00Z only if the host runs at UTC−7; at UTC−8 the addendum would predate both files.
  - change "reflect" to "implies" in M5.

**Latent generator issues** (correct output for this data; fix in the successor):

- The §6 formatter prints `0 / 0` for T2 and T4 whenever the SG23 value is 0, without looking at the T2 and T4 values. It is right here only because §5 shows both maxima are exactly 0.0.
- The PASS/FAIL cells, "seed 371", "20/20 == 0" and about 30 claim-box numbers are hardcoded literals.

---

## 5. Notes for the successor preregistration (new seeds only)

**SG4 audit design**
- Replay every training EP window against a frozen shadow copy, and record the probe's own maxima. Never hardcode cue indices.
- Split the gate in two, each preregistered on its own:
  - training-window bit-equivalence (== 0);
  - a robustness gate for cue-phase switches with no gap. The onset detector demonstrably fires on these.
- Either connect wc, bc and e_ctx to the EP audit or remove them from the gate text. Relabel configuration tautologies (ext −8, retries) as config assertions rather than invariants.
- Specify which arms the audit covers.

**Controls**
- **SG3a null.** Make R independent of behaviour: replay R from another seed, or draw Bernoulli R with matched marginals. Alternatively, fix A_s = 12 with a balanced shuffle. Also add a matched-update-norm arm.
- **SG2 dose-response.** Vary τ_e (and the delay), and report how many episodes have fast power above `LIT_THRESHOLD` at outcome.
- **Ungated arm.** Match the trace amplitude, and add a neutral-distractor arm.
- **Onset on T4.** Compare onset ON vs OFF on T4 with a window of at least 160 tu.
- **Gap-free variant.** Run one to test the "replaces gaps" claim, and report onset magnitude *and duration* per cue.
- **Timing.** Jitter `target_start_angle` and use a fixed scoring window set by the environment.
- **Instrumentation.** Add a misfile counter and home-labelling probes matched to each arm.

**Statistics**
- Run every test on integer counts (k of n), which removes float tie jitter.
- Use at least 48 trials per arm per seed.
- Preregister the zero-handling rule.
- Store p-values to significant figures, not fixed decimals.

**Process**
- Run the generator end to end on dev outputs before the lock, and lock the log of that dry run. This was the root cause of M8.
- Have the generator derive and check every narrative number. Take the machine verdict from the preregistered vocabulary plus a computed reason. Keep exploratory artifacts out of its required inputs.
- Commit and externally timestamp the lock before the run, and keep an append-only ledger of attempts.
- Test determinism on at least 3 seeds with a cold Numba cache, and run a dt-halving check on a subset.
- **Seeds:** choose seeds disjoint from all of `studies/*`, using a scan that also reads strings. Use at least 20 dev seeds that run the full SG4 audit.
- **Code hygiene:**
  - fix the stale docstrings in a new v2.6 module, leaving v2.5 locked;
  - return NaN for `acc_given_exit` when no trial exits;
  - log how fully wc and bc clear between Phase-2 episodes.
