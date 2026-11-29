# Stage 6B Post-Audit Addendum (`d423_causal_sequence_chaining`)

**Recorded:** `2026-11-29T21:06:21Z`
**Locked Pre-Fresh Git Commit:** `3bdd5f965da215fe800e68b1223e4ff12afb1a75` (`PREREG_LOCK.json` SHA-256 `11faa04af15251b79a364f650d67743ca6e0b715a3cae1bfd961543f7df48f2b`; `10/10` locked files untouched bit-for-bit; `fresh_files_present_at_lock = []` verified in `git show 3bdd5f965 --stat`).
**Sealed Confirmatory Artifacts (Untouched):** `results_d423.json`, `REPORT.md`, `artifacts/py_pyo_parity.json` (`sha256 = b316f5443d316b18ef485fd833c840e88df342cccb5e0694dd36c29b0e459274`).

---

## 1. Independent Zero-Truncation Adversarial Audit (`claude-fable-5-2`)

An independent adversarial audit of the complete locked Stage 6B bundle (`399,511` bytes / `390.1 KB`: `d423_engine.py`, `d423_tasks.py`, `d423_world.py`, `run_d423.py`, `generate_report.py`, `check_seed_disjointness.py`, `PREREG_LOCK.json`, `REPORT.md`, and compact 20-seed receipts) was executed via `claude-fable-5-2` (`--tools ""`, zero file/shell access):

- **Verdict:** **`PASS_WITH_NOTES`** (`0` Blocking in supplied text, with an explicit escalation condition on Note **N1** if `decoupled_portal_gain = 88.0` did not match `d422`'s locked `causal_subgoal_gain` — verified & calibrated honestly in §2 below).
- **Audit Telemetry:** `119,516` output tokens (`114,910` thinking tokens), exact API cost `$8.1160`, `is_error = false`.
- **Full Audit Transcript:** Archived verbatim in `reviews/fable_r1_review.md`.
- **Hand-Verified Reproducibility:** Every single one of all 12 Wilcoxon counts (`SQ1–SQ6`, `S1–S6`), exact `2^n` denominators, Holm-Bonferroni & BH-FDR adjusted p-values, primary means, Student-t CIs, exact sign tests, leave-one-out bounds, permutation counts, Gershgorin Lyapunov step bound (`0.159363 = 1.6 / 10.04`), Bessel A&S 9.7.1 15-term truncation (`< 2e-16`), EP `O(beta^2)` (`4.0000x / 4.0001x`), `W_seq` partitioned norm (`1.06394`), surprise-gate opening at step 2, and `R3` round-trip exactness was reproduced by hand.

---

## 2. Prominent Honest Calibration of Fable Note N1 (`SQ3` Gain Mismatch & `SQ4` Baseline)

### 2.1 `SQ3` (`decoupled_portal_gain = 88.0` vs `d422` Locked `causal_subgoal_gain = 34.0`) — **ESCALATED CAVEAT**

Direct inspection of locked source confirms Fable's **Note N1** escalation trigger:
- `d422_causal_nonabelian_organism/d422_engine.py:1222` locked `causal_subgoal_gain = 34.0`.
- `d423_causal_sequence_chaining/d423_engine.py:1297` used `decoupled_portal_gain = 88.0` (`2.59x` higher), which combined with `eval_steps = 30` pinned the locked `DecoupledMaxPeak` control to `+0.0000 +/- 0.0000` (`60/60` eval lives detoured).

Because `88.0` was **not** the exact `d422` value, the locked `SQ3` primary (`+4.1335 +/- 2.7764`) is **explicitly downgraded from an unconfounded comparison against `d422`** to an inflated-gain demonstration. To measure the true gain-matched and window-matched physics without editing any locked file, a read-only 20-seed (`42311..42330`) diagnostic (`reviews/fable_r1_diagnostics.json`) evaluated `Intact (full)`, `DecoupledMaxPeak`, and a neutral `None (no-portal)` arm at `gain = 34.0` (`eval = 30` and `50`) and `gain = 88.0` (`eval = 50`):

| Diagnostic Regime (20 Fresh Seeds `42311..42330`) | `Intact (full)` | `DecoupledMaxPeak` | `None (no-portal)` | `Intact − Decoupled` | W/T/L | Exact DP Wilcoxon `p` | Mean Detours (`Intact / Decoupled / None`) |
|---|---:|---:|---:|---:|---:|---:|---|
| Locked `gain = 88.0, eval = 30` (inflated gain) | `4.1335` | `0.0000` | — | `+4.1335` | `14/6/0` | `1.221e-4` | `0.90 / 3.00 / —` |
| **Matched `d422` `gain = 34.0, eval = 30`** | **`4.1335`** | **`0.5808`** | `5.8866` | **`+3.5528`** | **`14/6/0`** | **`1.221e-4`** | **`0.90 / 2.70 / 0.00`** |
| **Matched `d422` `gain = 34.0, eval = 50`** | **`4.3701`** | **`3.9957`** | `6.2319` | **`+0.3744`** | **`14/4/2`** | **`0.03235`** | **`0.90 / 2.10 / 0.00`** |
| Relaxed `gain = 88.0, eval = 50` | `4.3701` | `3.4794` | `6.2319` | `+0.8907` | `14/4/2` | `0.02368` | `0.90 / 3.00 / 0.00` |

**Honest Reading of `SQ3`:**
1. **Directional advantage survives at `d422`'s exact gain `34.0` AND relaxed `eval = 50`:** Even after restoring `d422`'s exact `gain = 34.0` (which lifts `Decoupled` off the zero floor to `0.5808` at `eval = 30` and `3.9957` at `eval = 50`), coupled multi-floor relaxation (`Thm 7`) still beats `DecoupledMaxPeak` (`Thm 4`) on `14/20` seeds (`+3.5528`, `p = 1.221e-4` at `eval = 30`; `+0.3744`, `p = 0.03235` at `eval = 50`) and cuts wasted detours from `2.70 -> 0.90` (`eval = 30`) / `2.10 -> 0.90` (`eval = 50`).
2. **Residual coupled detours & Phase-2 `None` ceiling:** Because the relocated Phase-2 goal sits on Floor 0, a no-portal (`none`) arm (which cannot solve Phase 1's chasm) scores `5.8866` (`0.00` detours) at `eval = 30`, beating `Intact` (`4.1335`, `0.90` detours from `6/20` seeds where Floor 0 and Floor 1 learned slightly different wall conductances — matching Fable **Note N5**). Thus `SQ3` shows coupled portals strictly out-heal decoupled max-peak bridges at matched gain, **not** that coupled portals achieve zero residual detouring across independently carved floor conductances.

### 2.2 `SQ4` (`Symmetrized` Harmful Control vs Neutral `NoWSeq` Baseline)

In `SQ4`, `Symmetrized_WSeq` (`+0.0000`) scored below `NoWSeq` (`+1.4511`), confirming symmetrizing directed transitions is actively harmful rather than neutral. Per Fable **Note N1**, the defensible comparative effect to cite for directed asymmetric `W_seq` in `SQ4` is secondary **`S4` (`DirectedWSeq vs NoWSeq = +1.3003 +/- 1.9666`, `15/3/2`, exact DP Wilcoxon `p = 0.005569`, BH `q = 0.005569`)**, not `+2.7514` vs `Symmetrized`. Note that `S4` (`p = 0.005569`) would also survive Holm correction if placed in the primary family (`max_p` in `SQ1–SQ6`).

---

## 3. Deconfounded Empirical Resolution of Fable Note N3 (`SQ6`)

Fable **Note N3** flagged that locked `SQ6` control `OrderBlind_SingleFloor` changed three factors simultaneously: `max_floors_allowed` (`6 -> 1`), `portal_coupling_mode` (`full -> none`), and omitting the `R3` byte kill-and-restart (which reseeded motor-jitter RNG on `Intact` only).

A read-only 20-seed (`42311..42330`) deconfounded diagnostic (`reviews/fable_r1_diagnostics.json`) held **`max_floors_allowed = 6`** on BOTH arms and executed **symmetric `R3` byte kill-and-restart (`from_bytes(..., seed * 1000 + 609)`)** on BOTH arms, isolating `portal_coupling_mode = "full"` vs `"none"` alone:

- **`Intact (full, max_floors=6, sym R3)`:** `+5.4825`, correct order rate **`98.33%`**
- **`MultiFloor_NoPortal_SymRestart (none, max_floors=6, sym R3)`:** `+1.8584`, correct order rate **`43.33%`**
- **Deconfounded Diff:** **`+3.6240 +/- 1.8686`**, **`20 / 0 / 0` UNANIMOUS**, exact DP Wilcoxon **`p = 1.9073e-06` (`2 / 1,048,576`)**
- **Correct Order Rate Diff:** **`+55.00 pp`** (`17 / 3 / 0`, `p = 1.5259e-05`)

Removing all three confounds accounts for only `+0.8215` of the locked `+4.4455` margin; coupled multi-floor portals still win **unanimously (`20/0/0`)** with identical floor capacity and bit-matched `R3` restart. (As Fable **N3** notes, on `9/20` seeds `Intact` never visited the wrong-order dead-end Regime 3 [`n_carved = 3`], so those 9 seeds exercise a 3-floor chain rather than dead-end avoidance.)

---

## 4. Additional Honest Scope Disclosures (Fable Notes N2, N4–N8 & O1–O6)

- **N2 (`regime_sig` channel):** `regime_sig` is a clean, global, unit-norm orthonormal regime signature vector (zero-noise state identity). While zero `(x, y)` world GPS coordinates and zero semantic names (`key`/`door`/`bridge`/`stage`) exist anywhere in the organism, regime identity (trigger-vs-decoy and pad-order regime transitions) is directly sensed via `regime_sig`, not inferred from noisy partial observations.
- **N4 (Inert/saturated pillars in `d423`):** `ChiralRing` receives no dynamic input (`min I_chiral = 0.819863` fixed across all seeds, `cpg_drive = 1.0`); the Bessel asymptotic branch (`kappa >= 26`) never executes at runtime (`max_ep_kappa = 7.86`); EP valence saturates at its per-bank budget cap (`0.24 = 0.96/4`) on all seeds; and no toxins, nutrients, or viability/starved reads enter `step()` in `d423`.
- **N5 (Pillar-invariant suite gaps):** The `verify_all_pillar_invariants` docstring claimed a `depth1_only` isolation check that was not coded, `_build_effective_gamma_and_decoupled` lacks a dedicated unit invariant, and runtime floors carve independent wall conductances (so Theorem 7's nested-conductance hypothesis holds approximately rather than identically across floors).
- **N6 (Field floor vs gradient zero-bleed):** Cut wall bonds floor at `g_min = 1e-6`; while the masked gradient stencil is exact zero-bleed (`[0.0, 0.0]`), `log(psi + 1e-12)` can still transmit faint `1e-6`-attenuated directional leakage across a cut bond.
- **N7–N8 (Wording & gate wiring):** The `3,364,784` product-graph substep counter includes single-floor `SQ4` ticks; "above 0.0 idle floor" holds for arm means (with `6/20` `SQ3` and `5/20` `SQ4` intact seeds scoring `0.0`); `Seed 0` pillar invariants ran on hardcoded seed `42301`; `SQ4`/`SQ5` run `wave_kappa0 = 0.42` (`15x` the `hyperparams` default, covered by the locked `d423_tasks.py` SHA-256); and `--check-py-pyo-parity` / lock-hash mismatch flags do not automatically mutate the `overall_pass` string.
- **O1–O6 (Observations):** `S3` duplicates `SQ3`, `S5` is zero by code path, and `S7` is a byte serialization identity; engine episode semantics include `_life_tick <= 1` portal-stamp guard, `shock >= 0.48` terminal heuristic, `begin_new_life` reset hook, and `active_floor == 0` assumption in decoupled mode; absolute intact capture reliability is modest on `SQ2` (~1/3 eval lives), `SQ4` (~31/60), `SQ5` (~38/60), and `SQ3` (42/60); and minor stale docstring/comment counts exist in locked source.

---

## 5. Stage 6B Multi-Story Darkfield Observatory (`127.0.0.1:18424`)

Built strictly read-only atop the locked `d423` engine (`d423_observatory.py`, `d423_server.py`, `web/`, `test_d423_server_security.py`):
- **Schema Replay:** `artifacts/d423_multifloor_replay.jsonl` (`120/120` frames valid against `d414` `ObservatoryAdapter`, `7.1 MiB`).
- **Security Controls:** `7/7` Fable server security tests PASS (`test_d423_server_security.py`, `0` bare `assert`s).
- **Visual & Live Verification:** Verified at `1440x900` in headless Chrome (`0` console errors, `0` WebGL errors, `0` layout overflow) with live `ATLAS VIEW` (`Floor 0..3`), rotating cyan/gold inter-floor staircase flux vortices, live **Coherence Capital Ledger (`C = I_phi * rho`, `Delta(-E) >= 0`)**, per-floor `W_seq` bars, and live Wave-10 ablation selectors (`Portal`: `full` / `depth1_only` / `decoupled_maxpeak` / `none`; `W_seq`: `directed_partitioned` / `symmetrized` / `terminal_flush_only` / `off`).

---

## 6. Audit-Calibrated Standing Summary

| Rung | Locked Primary | Audit-Calibrated Standing & Recommended Effect to Cite |
|---|---|---|
| **`SQ1`** | `+3.2753`, `17/2/1`, Holm `7.63e-5` | **CLEAN CONFIRMED** (`S1` first-wing hub acc `85.0%` vs `21.7%`, `17/3/0`). |
| **`SQ2`** | `+1.1225`, `11/8/1`, Holm `0.00293` | **CLEAN CONFIRMED** (`S2` vs Myopic `+1.821`, `3.00` carved floors; modest absolute ~1/3 capture rate). |
| **`SQ3`** | `+4.1335`, `14/6/0`, Holm `3.66e-4` | **CAVEATED / DOWNGRADED (`N1` gain `88.0` vs `d422` `34.0`)** — Cite gain-matched `d422` `gain = 34.0`: `+3.5528` (`14/6/0`, `p = 1.22e-4` at `eval = 30`) and `+0.3744` (`14/4/2`, `p = 0.0324` at `eval = 50`); note Phase-2 `None` ceiling `5.8866` (`0` detours vs `0.90` coupled). |
| **`SQ4`** | `+2.7514`, `15/5/0`, Holm `2.44e-4` | **STANDS ON `S4` (`N1` harmful `Symmetrized = 0.0`)** — Cite **`S4` (`Directed vs NoWSeq = +1.3003`, `15/3/2`, `p = 0.00557`, BH `q = 0.00557`)**. |
| **`SQ5`** | `+2.2404`, `16/1/3`, Holm `0.00293` | **CLEAN CONFIRMED** (cross-regime Floor-0 `W_seq` consolidation, `16/1/3`). |
| **`SQ6`** | `+4.4455`, `20/0/0`, Holm `1.14e-5` | **CONFIRMED & DECONFOUNDED (`N3` resolved)** — Cite deconfounded `max_floors = 6` + symmetric `R3` byte restart: **`+3.6240 +/- 1.8686` (`20/0/0` unanimous, `p = 1.91e-6`, order `98.3%` vs `43.3%`)**. |
