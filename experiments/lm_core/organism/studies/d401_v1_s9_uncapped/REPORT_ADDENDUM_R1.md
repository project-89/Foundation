# POST-HOC Audit Addendum — `d401_v1_s9_uncapped` (`U1-U5`, Seeds `261-270`)

> **Post-hoc disclosure:** Generated post-hoc by `audit_addendum_r1.py` following Opus 5.5's Round-1 (`PASS-WITH-REPAIRS`) and Round-2 (`PASS-WITH-REPAIRS`, no Round 3 needed) adversarial audits. Zero new fresh-seed runs were executed. All 4 locked scripts (`locked_scripts_match=True`), `runs/n4_v1.json` (`n4_lock_match=True`), and all `91/91` manifest run files (`mismatch_count=0`) were directly re-hashed on disk and verified bit-identical.

## 1. Verification Gates (`G1-G5`, `G9`, `R1`, `R2`)

| Gate | Severity | Verdict | Observed Evidence (Computed Dynamically) |
|---|---|---|---|
| `G1` Fresh run timeline (`timestamp_utc` & `mtime` > `locked_utc`) | **Blocking** | **PASS** | lock=`2026-11-26T04:27:15Z`; earliest ts=`2026-11-26T04:30:58Z` (`a2_fresh_d393_router__fixed_J16_s261.json`), earliest mtime=`2026-11-26T04:30:58Z`, latest ts=`2026-11-26T10:19:07Z`; `90/90` ts and `90/90` mtimes > lock; max `\|mtime - ts\|` = `0.0s` (`a2_fresh_d393_router__fixed_J16_s261.json`) |
| `G2` Embedded script SHAs (`n4_v1.json` + 90 fresh JSONs; missing=FAIL) | **Blocking** | **PASS** | `91/91` matched (`0` mismatches); `n4_v1.json` `provenance.*_sha256` match=`True` |
| `G3` Pre-stream `op_max_slots=32` non-saturation across all 90 runs | **Blocking** | **PASS** | overall max pre-stream slot bound = `12 < 32` (`0` runs reached 32; slot bank strictly append-only) |
| `R1` Direct re-hash of all `runs/` manifest entries & dev accounting | **Blocking (R2)** | **PASS** | `91/91` manifest files matched (`0` mismatches); `n4_lock_match=True`; `runs/` has `95` files = `91` manifest + `4` pre-lock dev s101 (`accounted=True`) |
| `R2` Within-A3 `g2_test_acc_after_g2` vs A2 `g2_test_acc_pre_stream` | **Required (R2)** | **PASS** | `30/30` exact per-seed match (`max_abs_diff=0.0`); Claim 7 is strictly within-A3 |
| `G4` Working-tree `organism/` files vs locked git tree | Required | **PASS** | live `v1_core_tree_sha256` match=`True`; `17` working-tree files (`0` blob mismatches); `0` runtime `organism/` files changed in `43daeef..9ffc317` |
| `G5` Dynamic N4 digest & branch-call audit (`T8`) | Required | **PASS** | `len(digest_diffs)/len(digest_ref) = 0/11` (`9` arrays + `2` deterministic summaries `stats, elapsed`, all compared); `op_clamped_branch_calls=1255`, `factored_reads=1255` (`equal=True`) |
| `G9` Per-run `arm`/`seed`/`cohort`/`op_config` vs lock | Required | **PASS** | `90/90` fresh runs verified (`0` mismatches) |

### G3 Detail: Pre-Stream Slot Bounds (`op_max_slots = 32` During G2 + Set-A / Set-A-Hard Training)

> In `uncapped_organ.py:609-613` (`ArbitratedOperatorOrgan._update_half_bank`), `n_slots` only ever increments (`n_slots += 1`) and is never decremented or freed anywhere in the class; therefore end-of-phase `*_slot_bounds` equals the exact high-water mark.

| Track & Arm | `g2_slot_bounds` [min, max] | `seta` / `seta_hard_slot_bounds` [min, max] | All < 32 |
|---|---:|---:|---|
| `A2:d393_router__fixed_J16` | [4, 5] | [10, 12] | `True` |
| `A2:mpc8_only__fixed_J16` | [4, 5] | [10, 12] | `True` |
| `A2:ov10_only__fixed_J16` | [4, 5] | [10, 12] | `True` |
| `A2:strict_router__fixed_J16` | [4, 5] | [10, 12] | `True` |
| `A2:d393_router__full_local` | [4, 5] | [10, 12] | `True` |
| `A2:strict_router__full_local` | [4, 5] | [10, 12] | `True` |
| `A3:d393_router__fixed_J16` | [4, 5] | [7, 9] | `True` |
| `A3:d393_router__full_local` | [4, 5] | [7, 9] | `True` |
| `A3:strict_router__full_local` | [4, 5] | [7, 9] | `True` |

### R1, G4 & T8 Detail: Manifest Accounting, Provenance & N4 Digest Scope

- **Directory accounting (`R1`):** `runs/` contains `95` files = `5` pre-lock files (`n4_v1.json` + `4` pre-lock dev s101 files: `a2_dev_d393_router__fixed_J16_s101.json, a2_dev_strict_router__full_local_s101.json, a3_dev_d393_router__fixed_J16_s101.json, a3_dev_strict_router__full_local_s101.json`) + `90` fresh runs. All `91/91` files in `manifest_sha256.json` (`n4_v1.json` + 90 fresh runs) re-hashed cleanly with `0` mismatches, and max per-file `|mtime - timestamp_utc|` across the 90 fresh files is `0.0s`.
- **HEAD drift & working-tree verification (`P1`, `P2`, `G4`, `T6`):** `foundation-lean-integrate2` HEAD advanced from `43daeef4976c42768acc291f4a3fed8c79bc329a` (at lock time `2026-11-26T04:27:15Z`) to `9ffc3172dbd859145cbb1ba34954a0171fc834cc` across `40` files (`DESIGN.md`, `studies/d399_*`, `d400_*`, `FORMAL_DECLARATION_MAP*`, `generated/*`); exact runtime `organism/` files changed = `0`. Live `git status --short` is `(clean)` (`organism/` status: `(clean)`). Working tree is clean and identical to the locked tree at addendum time (`17` files, `0` blob mismatches, manifest SHA `082390511e63f78eac33aa0419e550f4e168e895446073ef94a36ef4ca2b8e37`); organism max mtime `2026-11-23T00:56:37Z` predates the lock. Future runs should record `v1` HEAD per run record.
- **N4 `elapsed` & `stats` disclosure (`G5`, `T8`):** Verified in `run_s9_uncapped.py:438-440` (`diffs = {k: ... for k in dig_ref if dig_ref[k] != dig_op0[k]}`): ALL 11/11 entries in `organism_digest` ARE compared (9 NumPy arrays + `stats` dict SHA-256 + `elapsed`). `elapsed` (`38065.0`) is deterministic simulated ODE time (`substrate.elapsed += steps * DT`, `uncapped_organ.py:727`), NOT wall-clock time. mixed_reward_g07_ns33 (neg_scale=1/3) passes FD gradcheck but matches no arm run in Track D (all 6 arms use neg_scale=0.0, boltz_gamma=0.50). _force_op_off=True equivalence to unmodified base v1 is verified by code inspection, not by a dedicated runtime bit-identity run.
- **Peeking guard (`P5`), self-attestation (`P7`), and dev threshold disclosure (`P8`):** `scan_for_fresh_peeking` checks file *names* (not contents). All locks, hashes, and timestamps are local and self-attested until committed externally. Thresholds were set after dev s101 (`d393_fixed`, `strict_full`); U3's `0.90` bar sits ~`0.02` below `strict_full`'s pre-stream Set-A-Hard baseline (`0.9215`).

## 2. `G6`: Exact Integer-Count Ratios, Conditional-Poisson 95% CIs & Exact Ties (`T7`)

| Arm (64-rep vs 16-rep std) | 16-Rep Count (Nonzero Seeds) | 64-Rep Count (Nonzero Seeds) | Exact Ratio (per pres) | Cond-Poisson 95% CI (unclustered) |
|---|---:|---:|---:|---|
| `d393_router__fixed_J16` | 618 (10/10) | 6122 (10/10) | 2.4765x (`6122/2472`) | [2.28x, 2.69x] |
| `mpc8_only__fixed_J16` | 3 (2/10) | 594 (10/10) | 49.5000x (`594/12`) | [16.86x, 240.71x] |
| `ov10_only__fixed_J16` | 574 (10/10) | 6200 (10/10) | 2.7003x (`6200/2296`) | [2.48x, 2.95x] |
| `strict_router__fixed_J16` | 9 (3/10) | 663 (10/10) | 18.4167x (`663/36`) | [9.64x, 40.45x] |
| `d393_router__full_local` | 618 (10/10) | 6122 (10/10) | 2.4765x (`6122/2472`) | [2.28x, 2.69x] |
| `strict_router__full_local` | 9 (3/10) | 663 (10/10) | 18.4167x (`663/36`) | [9.64x, 40.45x] |

- **Exact integer-count Wilcoxon contrasts (16-rep std, `T7`):** `d393` vs `ov10_only` (2-sided): `W = 15.5`, `p = 0.2383` (pos/neg/tie=`7/3/0`; sorted `|d|` = `[3, 3, 5, 6, 10, 11, 11, 15, 26, 32]` — two tied `|d|` pairs `(3, 3)` and `(11, 11)` given midranks; no zero differences); `d393` > `mpc8_only` (1-sided): `W = 55.0`, `p = 0.0010` (`10/0/0`, rate ratio `206.00x`, cond-Poisson 95% CI `[70.2x, 1001.6x]`); `d393` > `strict_full` (1-sided): `W = 55.0`, `p = 0.0010` (rate ratio `68.67x`, cond-Poisson 95% CI `[35.9x, 150.9x]`).
- **Seed-clustering caveat:** Conditional-Poisson CIs assume independent events across presentations and do not adjust for between-seed clustering (e.g., strict_router__full_local's 9 events at 16 reps fall as [5, 3, 1] in 3/10 seeds, and mpc8_only's 3 events fall in 2/10 seeds).

## 3. `G7`: Pre-Stream State Confound & Parameter Disclosure (`C1`, `C6`, `C7`)

> **Correction to `REPORT.md` §2:** Arms vary in `(min_overlap, min_partner_count, arb_mode)` **and** `mat_target` (`0.0` under `fixed`, `40.0` under `full_local`; `mat_target` has no effect under `fixed`, making fixed-arm `g_mat = 1.0` definitional, including in the U5 `d393_router__fixed_J16` trajectory). Moreover, arms are matched in hyperparameters, **not** in pre-stream state, because G2 and Set-A/Set-A-Hard trained under each arm's own router and arbitration. In A2, `G2 pre` was measured immediately after G2 training (before disjoint Set-A training, `C7`), and A2 disjoint Set-A retention is vacuous (`0` triggers in every arm).

| Arm | `(ov, mpc, arb, mat_target)` | G2 After G2 (Before Set-A) | Exact-G2 Seeds | A2 v1 Regs (Post-Set-A) | A3 v1 Regs (Pre-Live) | A3 Set-A-Hard Pre (Coup / Off) | A3 G2 After Set-A-Hard |
|---|---|---:|---:|---:|---:|---|---:|
| `d393_router__fixed_J16` | `(4, 3, fixed, 0)` | 0.5333 | 4/10 | 23.0 | 25.4 | 0.8674 / 0.9090 | 0.2174 |
| `mpc8_only__fixed_J16` | `(4, 8, fixed, 0)` | 0.4000 | 3/10 | 25.5 | n/a | n/a | n/a |
| `ov10_only__fixed_J16` | `(10, 3, fixed, 0)` | 0.5333 | 4/10 | 23.0 | n/a | n/a | n/a |
| `strict_router__fixed_J16` | `(10, 8, fixed, 0)` | 0.4000 | 3/10 | 25.5 | n/a | n/a | n/a |
| `d393_router__full_local` | `(4, 3, full_local, 40)` | 0.7229 | 7/10 | 21.4 | 21.9 | 0.9417 / 0.9563 | 0.3000 |
| `strict_router__full_local` | `(10, 8, full_local, 40)` | 0.7396 | 7/10 | 21.5 | 21.9 | 0.9215 / 0.9389 | 0.1993 |

## 4. `G8`: Exploratory Contrasts & Exposure-Onset Localization (`R3` Exact Integerized Ranks)

### 4A. Matched-Arbitration (`strict_full` vs `d393_full`) & Headline 64-Rep Adversarial G2 Collapse

| Exploratory Contrast | Mean A | Mean B | Mean Diff [95% CI] | Pos/Neg/Tie | W | Wilcoxon p | Sign p |
|---|---:|---:|---|---|---:|---:|---:|
| A2 16-rep adv ΔG2 (`strict_full` > `d393_full`, 1-sided, `×144`) | 0.00208 | -0.28750 | +0.28958 [-0.00902, +0.58819] | 7/1/2 | 31.0 | 0.0391 | 0.0352 |
| A2 16-rep adv ΔG2 (`strict_full` vs `d393_full`, 2-sided, `×144`) | 0.00208 | -0.28750 | +0.28958 [-0.00902, +0.58819] | 7/1/2 | 5.0 | 0.0781 | 0.0703 |
| A2 16-rep adv ΔG2 (`strict_full` > `d393_full`, common exact-G2, `×144`) | 0.00000 | -0.49074 | +0.49074 [+0.12630, +0.85518] | 5/0/1 | 15.0 | 0.0312 | 0.0312 |
| A2 64-rep adv G2 drop (`strict_full` pre > post, 1-sided, `×144`) | 0.73958 | 0.39653 | +0.34306 [+0.15011, +0.53600] | 7/1/2 | 35.0 | 0.0078 | 0.0352 |
| A3 `live_v1_adv` Set-A-Hard flips (`strict_full` vs `d393_full`, 2-sided) | 1.20000 | 0.70000 | +0.50000 [-1.44452, +2.44452] | 1/2/7 | 3.0 | 1.0000 | 1.0000 |
| A3 `live_v1_adv` Set-A-Hard coupled acc (`strict_full` vs `d393_full`, 2-sided, `×144`) | 0.86667 | 0.90486 | -0.03819 [-0.10452, +0.02814] | 2/7/1 | 12.0 | 0.2539 | 0.1797 |

### 4B. Per-Seed `coupled - op_off` Gap vs Capped First-k Flip Counts (`A3` `live_v1_adv`, `C8`)

> Flip checks are capped first-k samples (first 8 triggered reps per cue = 48 max in A3; first 40/24 triggers in A2) evaluated on a separate noise stream from `gate.evaluate`. At low `J_eff`, individual flips are near-tie events sensitive to the noise draw; the `coupled - op_off` accuracy gap across all 144 evaluations is the more robust measure (note seeds 261, 266, and 268 under `strict_full`).

| Seed | `d393_fixed` (Coup / Off / Gap / Flips) | `d393_full` (Coup / Off / Gap / Flips) | `strict_full` (Coup / Off / Gap / Flips) |
|---:|---|---|---|
| 261 | 0.000 / 0.854 / -0.854 / 45/48 | 0.924 / 0.917 / +0.007 / 2/48 | 0.812 / 0.917 / -0.104 / 0/48 |
| 262 | 0.667 / 0.771 / -0.104 / 21/48 | 0.896 / 0.896 / +0.000 / 0/48 | 0.896 / 0.896 / +0.000 / 0/48 |
| 263 | 0.514 / 0.903 / -0.389 / 23/48 | 0.931 / 0.931 / +0.000 / 0/48 | 0.924 / 0.924 / +0.000 / 0/48 |
| 264 | 0.000 / 0.951 / -0.951 / 43/48 | 0.924 / 0.924 / +0.000 / 0/48 | 0.910 / 0.910 / +0.000 / 0/48 |
| 265 | 0.458 / 0.896 / -0.438 / 29/48 | 0.972 / 0.972 / +0.000 / 1/48 | 0.958 / 0.958 / +0.000 / 0/48 |
| 266 | 0.167 / 0.812 / -0.646 / 32/48 | 0.986 / 0.986 / +0.000 / 0/48 | 0.708 / 0.764 / -0.056 / 0/48 |
| 267 | 0.403 / 0.965 / -0.562 / 31/48 | 0.993 / 0.993 / +0.000 / 0/48 | 0.986 / 0.986 / +0.000 / 0/48 |
| 268 | 0.521 / 0.778 / -0.257 / 23/48 | 0.674 / 0.722 / -0.049 / 4/48 | 0.715 / 0.715 / +0.000 / 12/48 |
| 269 | 0.333 / 0.861 / -0.528 / 35/48 | 0.944 / 0.951 / -0.007 / 0/48 | 0.958 / 0.958 / +0.000 / 0/48 |
| 270 | 0.417 / 0.889 / -0.472 / 27/48 | 0.806 / 0.806 / +0.000 / 0/48 | 0.799 / 0.799 / +0.000 / 0/48 |

### 4C. Paired Test of Pre- vs Post-Stream `v1`-Only (`op_off`) Set-A-Hard Retention (`A3`, `×144` Exact Ranks)

| Arm | `pre` vs `live_v1_std` (unrewarded `respond(learn=True)`) | `pre` vs `live_v1_adv` (2-sided Wilcoxon) | `pre` > `live_v1_adv` (1-sided Wilcoxon) |
|---|---|---|---|
| `d393_router__fixed_J16` | 0.9090 -> 0.9097 (Δ=+0.0007, p=1.0000) | 0.9090 -> 0.8681 (Δ=-0.0410, pos/neg/tie=9/0/1, p=0.0039) | p=0.0020 |
| `d393_router__full_local` | 0.9563 -> 0.9528 (Δ=-0.0035, p=0.7500) | 0.9563 -> 0.9097 (Δ=-0.0465, pos/neg/tie=9/0/1, p=0.0039) | p=0.0020 |
| `strict_router__full_local` | 0.9389 -> 0.9354 (Δ=-0.0035, p=0.7500) | 0.9389 -> 0.8826 (Δ=-0.0563, pos/neg/tie=10/0/0, p=0.0020) | p=0.0010 |

### 4D. `U4` Trigger Onset vs Exposure Curve (Post-Hoc, Exploratory; Localized from Saved `step` Logs)

Across all three `mpc=8` arms, 100% of 64-rep triggers were logged (`all_exact=True`, `max_per_seed = 119 < 250` log cap). Effective rep = `(step + 1) / 256`.

| Effective Rep Upto | Pres (10 seeds) | `mpc8_only__fixed_J16` Cum (Rate) | `strict_router__fixed_J16` Cum (Rate) | `strict_router__full_local` Cum (Rate) | `strict_full >= 0.002` |
|---:|---:|---:|---:|---:|---|
| 16 | 40960 | 6 (0.000146) | 9 (0.000220) | 9 (0.000220) | `False` |
| 20 | 51200 | 13 (0.000254) | 20 (0.000391) | 20 (0.000391) | `False` |
| 24 | 61440 | 32 (0.000521) | 42 (0.000684) | 42 (0.000684) | `False` |
| 28 | 71680 | 67 (0.000935) | 83 (0.001158) | 83 (0.001158) | `False` |
| 32 | 81920 | 109 (0.001331) | 136 (0.001660) | 136 (0.001660) | `False` |
| 40 | 102400 | 202 (0.001973) | 261 (0.002549) | 261 (0.002549) | `True` |
| 48 | 122880 | 325 (0.002645) | 412 (0.003353) | 412 (0.003353) | `True` |
| 56 | 143360 | 456 (0.003181) | 529 (0.003690) | 529 (0.003690) | `True` |
| 64 | 163840 | 594 (0.003625) | 663 (0.004047) | 663 (0.004047) | `True` |

| Arm | All 64-Rep Triggers Logged | First-Trigger Eff Rep (Min / Med / Max) | Interval Rates: 0-16 / 16-24 / 24-32 / 32-48 / 48-64 |
|---|---|---|---:|
| `mpc8_only__fixed_J16` | `True` | 10.0 / 20.79 / 24.41 | 0.00015 / 0.00127 / 0.00376 / 0.00527 / 0.00657 |
| `strict_router__fixed_J16` | `True` | 10.17 / 19.31 / 24.41 | 0.00022 / 0.00161 / 0.00459 / 0.00674 / 0.00613 |
| `strict_router__full_local` | `True` | 10.17 / 19.31 / 24.41 | 0.00022 / 0.00161 / 0.00459 / 0.00674 / 0.00613 |

## 5. Required Text & Interpretation Corrections (`REPORT.md` Errata, `R4`, `T1-T5`)

1. **Runtime invariants vs empirical findings (`R4`):** Zero saturation (`U1`, `run_s9_uncapped.py:600-603`), `all_factored = True` (`U1`, `run_s9_uncapped.py:302-304`), A2 `v1_digest_unchanged` (`run_s9_uncapped.py:604-605`), AND A3 `v1_digest_changed = 10/10` (`U3a`, verified explicitly at `run_s9_uncapped.py:983-985`: `if not v1_changed: raise RuntimeError(...)`) are all runtime invariants enforced by explicit `raise RuntimeError`; a run violating them cannot exist on disk.
2. **`U2a` is guaranteed by construction (`C3`):** The standard stream runs no EP updates, so every trigger has at least one slot with `pos_ep = 0`, making `g_mat = m1 * m2 = 0` and `J_eff == 0` identically (`0/387` flips). This verifies gate wiring, not arbitration judgment.
3. **`U2b` arbitration plasticity attribution is fixed by design (`C4`):** `run_uncapped_256_stream` calls `ep_update` directly on every factored trigger without consulting `J_eff`. Thus arbitration had no architectural path to gate plasticity. Meanwhile, router protection of `G2` via trigger suppression (`~2` vs `~150` adversarial positive EP writes) holds at `16` reps/cue **but fails at `64` reps/cue**, where `strict_router__full_local` G2 drops `0.7396 -> 0.3965` (mean Δ=`-0.3431`, 95% CI `[-0.5360, -0.1501]`, 1-sided Wilcoxon `p = 0.0078`).
4. **`U3` wording & causal framing (`T3`, `T4`, `T5`):** In `REPORT.md` §1 `U3`, read `trigs` as **`strict = 1436, fixed = 1438`** (not `1436/1438` as a fraction). `live_v1_std` is unrewarded `respond(learn=True)`, and `Set-A-Hard` (`[a, a, a, b]`) is unrepresentable by rank-1 U(1) (`coupled < op_off` pre-stream in all 3 arms), so A3 tests `v1` retention and whether the op organ stays out of the way. **`U3 FAIL` (`0.8667 < 0.90`, 95% CI `[0.794, 0.939]`) is driven primarily by `v1` forgetting under conflicting reward: `v1` alone, evaluated with the op organ switched off (`op_off`), scored `0.8826 < 0.90`** (down from `0.9389`, `10/0/0` seeds, `p = 0.0010`); register crowding (`62.8/64`) is confounded with conflicting rewarded learning and is not isolated. The `Set-A-Hard -> G2` collapse (`0.533->0.217`, `0.723->0.300`, `0.740->0.199`, verified strictly within-A3 by `R2`) occurs pre-stream as a **separate unpreregistered sequential-task interference finding**, not a cause of `U3 FAIL`; the shared-readout `(W, c_a)` explanation of that collapse remains a hypothesis until a `W/c`-freeze ablation tests it (`T5`). Protection against op override comes from `g_v1` arbitration (`d393_full` vs `d393_fixed`: `30.9 -> 0.7` flips/seed, `p = 0.0010`), not from the strict router (`strict_full` vs `d393_full`: `0.8667` vs `0.9049`, `1.2` vs `0.7` flips/seed). **Coupled-failure one-seed lead (`T3`):** on seed `268`, where `v1` was weakest (lowest post-stream `op_off = 0.715`), `g_v1` opened and produced `12` flips (though the `coupled - op_off` accuracy gap on seed `268` remained `0.000`).
5. **`U4` integer ratios & trigger-mechanism caveat (`T1`):** Exact integer-count exposure ratios **`18.42x`** (`663/36`, cond-Poisson 95% CI `[9.64x, 40.45x]`) for `strict_router` and **`49.50x`** (`594/12`, CI `[16.86x, 240.71x]`) for `mpc8_only` supersede `REPORT.md`'s rounded `18.395/18.40x` and `49.66x`. All `663` (and `594`) 64-rep triggers are `both_new` (except 1 `mixed` under `strict_router`), i.e., false factoring of random holistic cues; whether they arise from noise-carved duplicate slots or cross-cue collisions is undetermined.
6. **`U5` framing & verdict vocabulary:** The `mat_sat` phase is correct-label training on an arbitrary non-compositional `3x3` table (`C10`). The `0.25` held-out flip bar is crossed between `16` and `24` reps/cue (`g_mat: 0.1200 -> 0.4987`, `J_eff: 0.1545 -> 0.6404`), well before `g_mat = 1.0`. The `64-vs-0` Wilcoxon compares against a structural zero (slots absent at `reps = 0`), establishing `flips > 0` in `10/10` seeds. Because there was no decaying comparator, "non-decaying" was not isolated; the established defect is **per-slot identifiability** (degree and `g_mat` are computed per slot rather than per pair, while `g_v1 ~= 0.95` is open by design on novel recombinations). `full_local` partially delays takeover (`<8` -> `16-24` reps/cue) and lowers the plateau (`0.44-0.47` vs `0.71` under `fixed`). Because `G2` was already at `~0.20` pre-phase, the G2 sub-aim in U5 is uninformative. **Verdict vocabulary:** `U5` "PASS" confirms the predicted failure; results must never be summarized as "3/5 pass".

## 6. Promotable Claim Block (Opus 5.5 §5 + Round-2 Sign-Off)

```text
DESIGN 11.371 — d401_v1_s9_uncapped (U1-U5; fresh seeds 261-270, n=10; prereg locked 2026-11-26T04:27:15Z)
Status: PROMOTED WITH QUALIFICATIONS (G1-G3 PASS; Round-2 sign-off 2026-11-26). Toy scale: op organ n_ch=1, n_out=1;
v1 = FCXP0KSL_R64_W64; one config family; local, self-attested provenance.

Established
1. Stream capacity is not binding: across 240 A2 streams with 4096-slot banks, at most 341 slots were used
   (341 > 320, consistent with d398's cap having bound). Pre-stream training (32-slot cap, append-only bank) never saturated (max bound = 12 < 32 across 90/90 runs; G3 PASS).
2. min_partner_count is the operative router parameter. On random cues (256 x 16 reps, op-organ-only stream),
   mpc 3->8 cut the false-factoring rate from 1.51% to 0.007% (10/10 seeds, exact p=0.00098);
   min_overlap 4->10 had no detectable effect (two-sided exact-integer p=0.2383, W=15.5).
3. At 16 reps/cue, suppressing triggers protects G2 from adversarial writes: strict router dG2=+0.001 vs
   d393 -0.231 (8/0/2 seeds, p=0.0039), via ~2 vs ~150 adversarial positive EP writes. G2 slots are not
   written directly (both_G2=0); the damage path is the shared readout (W, mode targets).
   This protection does NOT hold at 64 reps/cue (strict_router__full_local G2 0.740->0.397, exploratory, p=0.0078).
4. In a non-vacuous live-v1 stream (v1 changed 10/10; bridge cues became factored, triggers 958->1438),
   full_local arbitration (g_v1~=0.06 on v1-familiar cues) prevented op-organ override:
   Set-A-Hard coupled 0.87-0.90 vs 0.35 for d393_router__fixed_J16. With the router held at d393, full vs
   fixed gave 30.9->0.7 flips/seed (p=0.00098). The strict router showed no further benefit under full_local.
5. Preregistered failures stand.
   U3 FAIL: strict_router__full_local Set-A-Hard coupled 0.867 < 0.90 (95% CI 0.79-0.94);
   v1 alone, evaluated with the op organ switched off, scored 0.883 < 0.90 (down from 0.939).
   U4 FAIL: strict-router false-factoring rose from 0.00022 (9 events, 3/10 seeds) to 0.00405
   (663 events, 10/10 seeds) at 64 reps/cue -- exact 18.42x (663/36) per presentation (cond-Poisson 95% CI 9.64-40.45x, unclustered).
   Post-hoc, exploratory onset (cumulative rate over a prefix of the 64-rep stream): crosses 0.002 in (32, 40] eff. reps;
   per-presentation interval rate by bin (eff. reps): 0-16: 0.00022 | 16-24: 0.0016 | 24-32: 0.0046 | 32-48: 0.0067 | 48-64: 0.0061 (crosses 0.002 between 16-24 and 24-32, then levels near 0.006).
6. Predicted U5 failure observed: per-slot maturity cannot tell spurious recombinations from real
   compositions. Held-out recombinations of trained halves (arbitrary, non-compositional 3x3 table) were
   factored, novel to v1 (g_v1~=0.95), and inherited slot maturity; their flip rate crossed 0.25 between
   16 and 24 reps/cue (g_mat 0.12->0.50) and reached 0.47 at 64 (g_mat=1.0). full_local delayed this
   from <8 to 16-24 reps/cue relative to fixed.
7. Unpreregistered, all A3 arms (within-A3 g2_test_acc_after_g2 -> g2_test_acc_after_setA_hard, verified exact match to A2 across 30/30 runs):
   training Set-A-Hard alone dropped G2 test accuracy (0.53->0.22, 0.72->0.30, 0.74->0.20). No router or arbitration setting prevented this sequential-task interference (shared-readout mechanism remains a hypothesis pending a W/c-freeze ablation).

Not established
- Any arbitration effect on plasticity (A2 adversarial EP never consults J_eff, by design).
- U2a as evidence that arbitration is good at anything (J_eff==0 by construction in the standard stream).
- v1 register crowding (62.8/64) as the cause of U3 FAIL; the G2 overwrite as a cause of U3 FAIL.
- 'Non-decaying' as the specific U5 defect (no decaying comparator).
- Any G2-interference conclusion from A3 or U5 (G2 already at ~=0.20 floor).
- Generality beyond n_ch=1, this world family, this v1 config, n=10.

Qualifications
Arms are matched in hyperparameters, not in pre-stream state (G2 pre 0.40-0.74; v1 registers A3 before live stream 21.9-25.4, A2 post-Set-A 21.4-25.5).
Flip counts are capped first-k samples on a separate noise stream. foundation-lean-integrate2 HEAD moved
between lock and report (43daeef->9ffc317; organism tree hash unchanged; working tree clean and identical to the locked tree at addendum time; organism max mtime 2026-11-23 predates the lock). All locks, hashes and timestamps are local and self-attested.
```

## 7. SHA-256 Verification (Locked Reference vs Archival Anchor)

| File / Bundle | Verification Basis | Match / Count | SHA-256 |
|---|---|---|---|
| `uncapped_organ.py` | Verified against `PREREG_LOCK.json` | `True` | `a7ea263f0e9a26b7e17b137a2ec7482fa43c9ab790c950806c8cfdfc2827c67d` |
| `run_s9_uncapped.py` | Verified against `PREREG_LOCK.json` | `True` | `bc4c982f31a89720c0e00b1ab8a744aa15c8e4eae7b03ebfed45ab0da2a2aee7` |
| `lock_prereg.py` | Verified against `PREREG_LOCK.json` | `True` | `b77c5be158775543c8b7be83c7a57613d99299a4fa4da1d18f7cb122a08dc7a9` |
| `generate_report.py` | Verified against `PREREG_LOCK.json` | `True` | `208ba977dc2626e51e654c05f0511a251f8c59e9959df9dbb5860d2550e924fc` |
| `runs/n4_v1.json` | Verified against `PREREG_LOCK.json` & `manifest_sha256.json` | `True` | `f97dfca329bff87dffdc2c22925adca0caa10c2cd038d8e24f609ce4a76b95db` |
| `runs/` manifest bundle (`91` files) | Re-hashed on disk against `manifest_sha256.json` | `91/91` (`0` mismatches) | `(see manifest_sha256.json)` |
| `PREREG_LOCK.json` | Archival anchor (hashed; post-run/lock output) | `recorded` | `00575a5e9310e02a4466ec81757e729a1ea12ac7de532f68bd01896e24ca3903` |
| `REPORT.md` | Archival anchor (hashed; post-run/lock output) | `recorded` | `e8421b5f0652755ff145449ad37f00aac538e285ef74b3212ea16c68dc64115f` |
| `results.json` | Archival anchor (hashed; post-run/lock output) | `recorded` | `32008d9051301aae5c6f7f9c02a9d8b90cc337308ed6b18c898d3acfe92db9a9` |
| `manifest_sha256.json` | Archival anchor (hashed; post-run/lock output) | `recorded` | `0659583a7bae8a50d277d7cf1716b0447a375418eadf00eb7c32063abc4db106` |
| `audit_addendum_r1.py` | Post-hoc addendum generator | `recorded` | `b1e75942c57dbc63f81551d9c53b8b284bfcb6d6c6b3eefdc0e6efcfbbdbfdd3` |
| `addendum_r1.json` | Post-hoc machine-readable addendum | `recorded` | `a937d662ad59480471952ad7aaa01e94042757ce2782c7a3931b3b8ca337e479` |

