# Round 1 Live-Probing Adversarial Audit: Stage S10-A (`d442_learning_and_mouth_organ_integration`)

**VERDICT: `REJECT`, 2B / 6M / 6m**

Custody is excellent and real. Lock, statistics, parity and grid reproduction all check out bit-exactly. But two of the four primaries go to zero when the comparator is given a fair setting. The other two survive only after re-scoping, at 1.6× and 4.4× smaller effects.

Everything was done read-only. `git status` is clean and no `__pycache__` was created. The probe scripts live in `/tmp/d442_audit_probes/`, outside any repo. I couldn't write the plan file or call `ExitPlanMode` (neither tool is available here), so the report is inline.

## What survives

| Rung | Claimed Δ | Fair counterfactual (fresh n=20) | Status |
|---|---:|---:|---|
| LM-1 | +0.121 | Compute-matched centered vs uncentered: **+0.085** (18/2, p=3.1e-5). Invariant‑#2 part at ε=0.3: **+0.014, p=0.121** | Survives, re-scoped |
| LM-2 | +0.081 | Byte-matched class-mean replay: **+0.005** (11/9, **p=0.498**) | **Fails** |
| LM-3 | +0.461 | Uncapped with tuned decay, same g, same η: **+0.005** (12/8, **p=0.694**) | **Fails**; the caps do nothing causally |
| LM-4 | +0.185 | Best fixed t ≤ 63 picked on dev (t=51): **+0.042** (20/0) | Survives as "halt on single commit"; the C12 threshold does nothing |

Confirmatory credit: **0/4 as pre-registered.** Two re-scoped mechanisms are worth carrying forward.

## Custody checks (all pass)
- **P1, lock and commits:** 17/17 SHA match. Commit 2 only adds 4 files, `fresh_files_present_at_lock = []`. The lock's `dev_selected_hyperparams_sha256` (`fd18…`) is the canonical selection hash, not the file hash (`6823…`); see m1.
- **P2, hygiene:** all 12 executed files have 0 bare asserts, 0 forbidden imports, and 0 `argmax` in body text or AST.
- **P3, statistics:** a brute-force 2^20 enumeration reproduces every Wilcoxon p, the Holm (m=4) and the BH (m=8) values bit-exactly. There are no exact duplicate secondaries.
- **P4, parity:** seed 44211 gives the same hash under `python3` and `python3 -O` (`919729…c4d9`), and it matches the stored row.
- **P5, dev grid:** re-running the locked dev grid (3m12s) reproduces `selection_sha256 = fd18667f…` exactly. All three LM‑1 points and the main LM‑2/LM‑3 η picks are interior. The exceptions are covered in M5 and m5.

## BLOCKERS

**B1 — LM-3's +0.461 comes from an untuned regularizer; the caps do nothing causally.** The d441 B4 finding is not fixed; it has moved from the gain axis to the weight-decay axis.
- **Where:** `wd = 1/12` is fixed for every arm (`d442_probes.py:195`, `:887-888`). The dev grid tunes only η (`:1174-1182`). The objective is the unbounded linear reward `L = −y·t` (`d442_body.py:449-450`, `d442_probes.py:873`).
- **P15, an η × wd_r dev grid:**
  - Uncapped's dev optimum is (η=0.025, wd_r=0.5) at 0.8406. Capped's dev optimum is the **same point with the same score**, because the caps never bind there (g_loop = 0.11).
  - On fresh, Uncapped scores 0.8175 vs the study's Capped 0.8221: **Δ=+0.0046, W/L 12/8, exact p=0.694.**
- **P16, mechanism checks:**
  - With MSE-loss EP at the same g, wd and η, accuracy is **0.961 / 0.969 with or without caps**.
  - Removing the Zipf skew (balanced filler) still leaves uncapped at 0.47 / 0.44. So the 5× filler skew is not what drives capture.
  - The filler J-block does run away (3.2 vs about 1.5 for the other blocks), but every block grows, so the runaway is global.
- **Fix:** tune (η, wd) per arm on dev. Add MSE-EP arms. Either show a regime where a tuned-regularizer uncapped arm fails, or report the caps as non-causal.

**B2 — LM-2 matches bytes but not information.**
- **Where:** Protected's 2,048 B are distilled from class means over 24 samples each (`d442_probes.py:569-579`). Replay stores 4 raw single exemplars (`:547-555`). Each exemplar's noise norm is about 0.3·√64 = 2.4, which exceeds the 2.2 signal.
- **P10:** class-mean prototype replay at exactly 2,048/2,048 B (dev-tuned η=1.1, rf=0.67) scores 0.8581 vs Protected 0.8629: **Δ=+0.0049, W/L 11/9, p=0.498.**
- **Fix:** add a byte-matched class-mean (prototype) replay arm to the max-baseline. Dev-tune it on η × an extended rf grid.

## MAJORS

**M1 — LM-4's fixed-budget comparator sits in a transient dip.**
- **Where:** `t_fix = ceil(mean adaptive ticks)` (`d442_probes.py:1005-1009`). This is structurally the average of the easy halt time (about 48) and the hard halt time (about 77). It therefore lands in the window where hard queries have two oscillators lit (n_lit = 2).
- **P17/P18:** the strict accuracy curve is non-monotone. Fresh t=51 gives 0.958, while t=63 gives 0.815. The best fixed t ≤ 63 selected on dev is 51, which leaves the adaptive arm ahead by only **+0.042**, not +0.185.
- **Fix:** pre-register the best fixed t ≤ the mean adaptive budget, selected on dev, as the comparator.

**M2 — LM-4's C12 threshold does nothing, and the score rewards the halting predicate itself.**
- **P17:** with `c_min = 0`, accuracy is still **1.000, at 51.5 ticks** instead of 62.5. The C12 threshold costs 11 ticks and buys nothing.
- The success criterion `n_lit == 1` (`:988`, `:1019`) is the adaptive arm's own halting condition (`d442_body.py:958`). A fixed-budget readout of the largest-amplitude oscillator already scores **0.997 at t=63** (0.994 at t=50).
- **Fix:** rename the rung "halt-on-single-commit". Add a C12-ablation arm and a fixed-budget max-amplitude readout arm.

**M3 — LM-1's Invariant-#2 part uses a strawman overlay.** The d441 M1 fix is only partial.
- **What is fixed:** stationarity. P7 confirms Ω is identical before and after, the wire hash is unchanged, and there is no phase jump.
- **What is not:** ε=2.4 is hand-set and never tuned (`d442_probes.py:149`). Its spectral norm ‖εΩ‖₂ = 2.0 exceeds α_h = 1.25.
- **P9:** at ε=0.3, the overlay arm scores 0.768 on dev, above HardOff's 0.761. On fresh it trails HardOff by only **+0.014 (p=0.121)**. Re-scoring the pre-registered `max(Unc, Overlay)` primary at ε=0.3 also gives **p=0.121**, which fails.
- S2 is likewise a function of the hand-set ε.
- **Fix:** run an ε dose sweep on dev, or drop the Invariant‑#2 part and scope LM‑1 as centered vs uncentered EP.

**M4 — LM-1 does not match compute.**
- **Where:** the centered estimator runs 3 settles per step; the uncentered one runs 2 (`d442_body.py:696-717`).
- **P8:**
  - An extended 54-point uncentered grid is flat, so the grid point is genuinely near-optimal (best 0.626 on dev, 0.609 on fresh).
  - A compute-matched uncentered arm (21 epochs) scores 0.666 on fresh. That shrinks the margin from **+0.135 to +0.085**.
- **Fix:** add a compute-matched uncentered arm as the primary comparator.

**M5 — LM-2 has three remaining asymmetries.**
- **(a) Weight decay:** the protected subspace is also exempt from weight decay (`d442_body.py:814-816`). With full decay, Protected scores 0.8427 (−0.020, 19/1).
- **(b) Replay-fraction grid:** the grid {0.25, 0.5} (`d442_probes.py:177`) picks its upper edge. At rf=0.67, exemplar replay scores 0.796 vs 0.7815.
- **(c) Basis candidates:** the candidate list `[m0−m1, m2−m3, …]` hard-codes the generator's antipodal pairs (`:492-495`, `:572`). **P11:** a structure-agnostic Gram-Schmidt over the class means drops Protected to **0.578**. That loses to the study's own replay arm by −0.204 (0/20).
- **Fix:** apply decay to all arms the same way. Extend the rf grid. Use a basis extractor that doesn't know the task structure.

**M6 — d441 M5 is only partly fixed: at least 4 of the "8/8 empirical gates" cannot fail by construction.**
- **Sign gate:** the sign-mutation cosine is computed on the negated vector (`d442_probes.py:1604`), so it is exactly −cos. P14 shows the two sum to 0.0.
- **Hollow gate (P12):** this is now cured of the horizon artifact; results are identical at 200 and 500 steps. But it is analytic. At n_act=1, the self-inclusive drive equals `mu_recall` exactly (`d442_body.py:917-918`). The mutant is only tested at n_act=1 (`d442_probes.py:1420`). At n_act=2 and 8 it recruits correctly **100%** of the time.
- **Vault gate (P13):** results are genuine on a fresh Haar Q (error 2.7e‑15, 8/8 vs 0/8). But it is Procrustes on noiseless anchors plus lookup among 8 orthogonal keys. That is a construction check.
- **Caps gate:** `cap_ok` is guaranteed by the projection step itself.
- **Sign-mutation null:** it scores exactly 1/6 on all 20 seeds.
- **Fix:** move these to `unit_checks` and re-count the empirical gates.

## MINORS
- **m1.** The `dev_selected_hyperparams_verified` check is vacuous: it only checks the hash format and seed list (`run_d442.py:481-485`). P5 shows the grid does reproduce. Either recompute the grid in the check, or rename the lock field to `selection_sha256`.
- **m2.** `generate_report.py:115` implies the mutant fails across n_act ∈ {1, 2, 8}. It was only tested at n_act=1.
- **m3.** The body's "ZERO factorized decomposition / ordering" claim (`d442_body.py:20-21`) is evaded rather than met:
  - `expm_skew_so_d` runs `eigh` and is imported by the body (`:49-55`).
  - `compute_runner_up_contrast` computes a top‑2 order statistic (`:64-89`).
  - Both pass the literal AST/text checks.
- **m4.** The secondaries overlap with the gates and primaries:
  - S3 is the same O(β²) vs O(β) algebra as the `lm1_obeta2` gate.
  - S8 duplicates the gate's `min_dt` check.
  - S6 correlates at ρ=0.976 with the LM-3 primary.
- **m5.** LM-3's g=1.0 is not Capped's own best operating point; at g=0.36 Capped scores 0.951. The g=0.36 η=0.6 pick sits on the grid edge. The DeltaRule arm's 0.998 dominance belongs in the headline.
- **m6.** The replay byte receipt counts only X (`d442_probes.py:556-557`, `:679`); the Y targets add 128 B.

## d441 cure status

| Item | Status |
|---|---|
| M3 grid reproducibility, m1 hard-coded arms, m2 duplicate secondaries, m4 argmax text, m5 seed-dependent fixed cutoff (fixed t=63 maxes at 0.885 per seed) | **Genuinely cured** |
| M2 baselines | **Partly cured:** W_ear-only parity and per-arm η tuning are real; information and decay parity are not (B2, M5) |
| B4 mouth strawman | **Partly cured:** the g=2.65 strawman is gone and every arm starts at pre-D1 = 1.000 with the same g and wd; the caps are still inert (B1) |
| M1 phase jump | **Partly cured:** stationarity is fixed; the ε strawman remains (M3) |
| M4 hollow gate, M5 gates that can't fail | **Partly cured:** both are now tautologies instead (M6) |
| B3 (LTH-5) | Out of scope for d442 |

Probe scripts are in `/tmp/d442_audit_probes/` (`p_lm1.py`, `p_lm2.py`, `p_lm3_grid.py`, `p_lm3_mech.py`, `p_misc.py`, `p_basis.py`, `p_regrid.py`, `p_parity_row.py`, `p_pvals.py`). The LM-4 sweeps (P17/P18) were run inline and were not saved as files. You can delete the directory whenever you like.
