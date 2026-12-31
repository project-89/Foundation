---
# PROJECT 89 DOCUMENT METADATA
doc_id: coherence-bridge-review-003z
version: 1.0.0
last_updated: 2026-12-17
status: complete
author: Neon
contributors: [Astra]

# DOCUMENT RELATIONSHIPS
parent_docs:
  - doc_id: coherence-bridge-program-001
    relationship: extends
child_docs: []
related_docs:
  - doc_id: coherence-bridge-003z-001
    relationship: documents

# CONTENT CLASSIFICATION
domain: intelligence
sub_domain: coherence-lattice
keywords: [pre-run audit, zero-support persistence, shock ledger, skew gradient, parity decoupling]

# SYNCHRONIZATION
last_sync: 2026-12-17
sync_notes: Record independent Astra R1 pre-run audit, resolution of all 4 P1 and 4 P2 findings, and R2 CLEAR sign-off prior to lock.
---

# Is the zero-support persistence, shock, and gradient experiment fair before we run fresh starts?

An independent referee audited the protocol, formal Lean proofs, frozen calibration schedules, parity-decoupled reset controller, surprise-shock boundary, detachment handling, work and source ledgers, survival-first scoring, and nine-test Holm family before any fresh trajectories were run.

The first review round caught four genuine pre-lock issues and four minor reporting notes: the written protocol listed an outdated lattice size that differed from the calibrated simulator, two formal proof statements needed tighter substantive hypotheses, a wall shock that immediately triggered detachment omitted its terminal source-energy jump, and the probe-readiness symmetry check needed to separate unwanted symmetry leakage from a shared wall shift. All eight items were fixed, re-tested on archived playback and shock-exit stress cases, and independently verified clean in Round 2 with zero outstanding findings.

## Technical Details & Receipts

* **Independent R1 verdict (Astra):** `BLOCKED` — **0 P0, 4 P1, 4 P2**.
* **Independent R2 verdict (Astra):** **`CLEAR` — 0 P0, 0 P1, 0 outstanding R1 P2.**
* **Resolution of all 4 P1 findings (independently verified in R2):**
  1. **Lattice geometry (`P1-1`):** Updated [cb-003z.md](cb-003z.md) from `L = 4, T = 64` to the calibrated execution geometry `N = 11, L = 2, T = 16` (64 spacetime cells per layer, `BLOCK = 16`, `DT = 3/64`).
  2. **Formal proofs (`P1-2`):** Tightened `conditional_fixed_point_realization` and `conditional_parity_batch_scaling` in [SteadyGradient.lean](SteadyGradient.lean) to plug the recovered radius directly into the reset-update operator and derive linear parity separation and quadratic even storage scaling from explicit additivity, homogeneity, and reflection-commutation hypotheses. Recompiled with `-DwarningAsError=true` matching [receipts/lean-003z.log](receipts/lean-003z.log) (`SHA-256: 96a98370d3eef5c5ad0c19c34f55bb7e83eef939a7dc89d87b3d245ff876f438`) byte-for-byte on standard axioms only (`propext`, `Classical.choice`, `Quot.sound`).
  3. **Terminal shock-exit source accounting (`P1-3`):** Updated [steady_ledger.py](steady_ledger.py) to close both the source and work telescopes against post-shock terminal coordinates whenever `shock_applied == 1` (including `t == SHOCK_STEP` exits with `shock_exit == 1`), verified on the archived `scale_plaq = 0.40` playback case (`exit_info = [16, 1, 0, 1]`, supported `shock_source_delta = 0.4 * j0 = 0.005670626650831978`, zero-support `0.0`, residual `2.728e-12`).
  4. **Readiness parity leakage (`P1-4`):** Separated and bounded all three terminal parity residuals (`t = 36..40`) in [steady_score.py](steady_score.py), [steady_audit.py](steady_audit.py), and [cb-003z.md](cb-003z.md): unwanted even symmetry leakage of `D_K` (`(m_+ - m_-)/2`), nonlinear even common shift of `C_K` (`(m_+ + m_-)/2 - m_trickle`), and residual odd asymmetry of `C_K` (`(gap_+ + gap_-)/2 - gap_trickle`), each bounded at `0.005`.
* **Resolution of all 4 P2 notes (independently verified in R2):**
  1. Expanded [steady_audit.py](steady_audit.py) to independently assert all seven operational verdicts, `core_physics_passed`, `all_passed`, `all_nine_holm_passed`, and readiness failure under required-arm detachment.
  2. Initialized `min_motion_win` in [steady_ledger.py](steady_ledger.py) strictly from branch assessment-window updates (`t >= 21`, falling back to `0.0` if no branch reaches `t = 21`).
  3. Added explicit `mse_mid_21_40` and `mse_wall_21_40` forecasts in [steady_model.py](steady_model.py), [inputs/steady-003z.json](inputs/steady-003z.json) (`SHA-256: 456ba7244a1791ac3d05b3ec59cb17b5e506703b4a16bbceccc12e6727274a6d`), and [cb-003z.md](cb-003z.md).
  4. Distinguished observed `0.90` window warnings (`warn_90_win_reps`, `warn_90_term_reps`) from unavailable window observations (`unavail_win_reps`, `unavail_term_reps`) on early-detached repeats in [steady_score.py](steady_score.py).
* **Independent verification summary:** Exhaustive maintenance `(17, 19, 21)` (1,771 triples) and skew `(9, 12, 14)` (9,139 triples) optimizations, all 65 arm/batch executed forecasts, disjointness of 160 fresh seeds from 2,176 archived P–Y seeds, exact binomial sign-test enumeration (561 combinations), Holm adjustment, archived-Q negative control (all 8 policy comparisons tied `32/32`, all 7 verdicts `False`), ordinary and shock-exit detachment stress, and full 139-entry bundle coverage passed with zero regressions.

No fresh confirmatory trajectory was generated prior to the pre-run lock commit.
