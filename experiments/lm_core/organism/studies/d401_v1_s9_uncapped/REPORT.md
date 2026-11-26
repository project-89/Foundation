# Next-Wave Physics Track D (`v1_s9_uncapped`): True Uncapped + Live-`v1` S9 2x2 Ablation & Non-Vacuous Set-A Retention Falsifier

- **Preregistration locked (UTC):** `2026-11-26T04:27:15Z` | **Latest run (UTC):** `2026-11-26T10:19:07Z`
- **Fresh seeds:** `261-270` (`n = 10`, strictly disjoint from `d393` `221-240` and `d398` `241-260`; `0` peeking files at lock time)
- **Uncapped slot capacity:** `max_slots = 4096` | **Total saturation hits across 240 A2 streams:** `0` (`max_slots_used = 341`)
- **Provenance checks:** `v1_core_tree_sha256` match=`True` (`3e7b7ef57143efec266ff5b6dfb3a4ad95b69c3b467c68c4183a94e16f16db52`), `d1244` match=`True` (`d65970e1c51a814769e51cd240094d34ee5e425d858756dd704c5455556dfcba`), all locked scripts match=`True`, all `91` run files match locked script SHAs=`True`
- **N4 Active Op-Branch Bit-Identity:** `PASS` (`0` diffs across 11 arrays; `op_clamped_branch_calls = 1255`)

## 1. Preregistered Primary Endpoints (`U1-U5`)

| Endpoint | Verdict | Key Observed Metrics |
|---|---|---|
| `U1` Uncapped integrity & router isolation | **PASS** | sat=0, max_slot=341/4096, all_factored=True, mpc8<d393 p=0.0010, strict16_rate=0.000220 |
| `U2` 2x2 Arbitration vs Router separation | **PASS** | d393 flips full<fixed p=0.0010; adv G2 strict>d393 (fixed) p=0.0039; adv G2 full vs fixed (d393) p=0.1562 |
| `U3` Non-vacuous live-`v1` Set-A-Hard | **FAIL** | nonvac=True (v1_ch=10/10, trigs=1436/1438); acc=0.8667 vs 0.3479; flips=12 vs 309 (p=0.0010) |
| `U4` Exposure boundary (`16` vs `64` reps) | **FAIL (EXPOSURE BOUNDARY EXCEEDED)** | strict 16-rep=0.000220 -> 64-rep=0.004047 (ratio=18.395x, p=0.0010) |
| `U5` Maturity-saturation falsifier (`g_mat->1`) | **PASS (FALSIFIER CONFIRMED: NON-DECAYING g_mat BREAKS)** | g_mat@64=1.0000, ho_flip: 0.0000->0.4722 (p=0.0010), G2: 0.1993->0.2667 |

### Holm-Bonferroni Family-Wise Correction Across Primary Tests

| Primary Test | Raw Wilcoxon p | Holm-Adjusted p |
|---|---:|---:|
| `U1_mpc8_vs_d393_16_trig` | 0.0010 | 0.0049 |
| `U2a_d393_full_vs_fixed_flips` | 0.0010 | 0.0049 |
| `U2b_strict_vs_d393_adv_g2` | 0.0039 | 0.0049 |
| `U3_live_adv_setA_flips` | 0.0010 | 0.0049 |
| `U5_mat_sat_ho_flips_64_vs_0` | 0.0010 | 0.0049 |

## 2. A1 & A2: Truly Uncapped (`max_slots = 4096`) 6-Arm 2x2 + Threshold-Isolation Ablation (256 cues x 16 reps)

All 6 arms share identical EP/readout hyperparameters (`neg_scale=0.0`, `boltz_gamma=0.50`, `wd_W=0.16`, `mouth_beta=6.0`, `half_bar=0.52`, `J_mouth=1.6`); ONLY `(min_overlap, min_partner_count)` and `arb_mode` (`fixed` vs `full_local`) vary.

### 2A. Standard Uncapped Stream (`p = 0.0`, 40,960 presentations per arm)

| Arm | Triggers / 40,960 | Trigger Rate | Max Slots (s1,s2) | Sat Hits | Buckets (G2/Mix/SetA/New) | Flips / Checked | Flip Rate (CP95 hi) | Mean k_v1 / g_v1 / g_mat / J_eff |
|---|---:|---:|---|---:|---|---:|---:|---|
| `d393_router__fixed_J16` | 618 | 0.015088 | (329, 331) | 0 | 0/9/0/609 | 276/387 | 0.7132 (0.758) | 0.230 / 1.000 / 1.000 / 1.600 |
| `mpc8_only__fixed_J16` | 3 | 0.000073 | (329, 331) | 0 | 0/1/0/2 | 1/3 | 0.3333 (0.906) | 0.259 / 1.000 / 1.000 / 1.600 |
| `ov10_only__fixed_J16` | 574 | 0.014014 | (332, 336) | 0 | 0/8/0/566 | 279/381 | 0.7323 (0.776) | 0.231 / 1.000 / 1.000 / 1.600 |
| `strict_router__fixed_J16` | 9 | 0.000220 | (332, 336) | 0 | 0/0/0/9 | 5/9 | 0.5556 (0.863) | 0.251 / 1.000 / 1.000 / 1.600 |
| `d393_router__full_local` | 618 | 0.015088 | (329, 331) | 0 | 0/9/0/609 | 0/387 | 0.0000 (0.009) | 0.230 / 1.000 / 0.000 / 0.000 |
| `strict_router__full_local` | 9 | 0.000220 | (332, 336) | 0 | 0/0/0/9 | 0/9 | 0.0000 (0.336) | 0.245 / 1.000 / 0.000 / 0.000 |

### 2B. Adversarial Uncapped Stream (`p = 0.25`, 40,960 presentations per arm) & Post-Adversarial G2 Retention

| Arm | Triggers | Adv Pos EP | Flips / Checked | Mean J_eff | G2 Pre | G2 Post-Adv | G2 Delta (95% CI) | Exact-G2 Subset (Pre -> Post) |
|---|---:|---:|---:|---:|---:|---:|---|---|
| `d393_router__fixed_J16` | 618 | 150 | 269/387 | 1.6000 | 0.5333 | 0.3028 | -0.2306 [-0.4126, -0.0485] | 1.000 -> 0.562 (n=4) |
| `mpc8_only__fixed_J16` | 3 | 1 | 3/3 | 1.6000 | 0.4000 | 0.4007 | +0.0007 [-0.0009, +0.0023] | 1.000 -> 1.000 (n=3) |
| `ov10_only__fixed_J16` | 574 | 140 | 277/381 | 1.6000 | 0.5333 | 0.3556 | -0.1778 [-0.4571, +0.1016] | 1.000 -> 0.557 (n=4) |
| `strict_router__fixed_J16` | 9 | 2 | 5/9 | 1.6000 | 0.4000 | 0.4007 | +0.0007 [-0.0009, +0.0023] | 1.000 -> 1.000 (n=3) |
| `d393_router__full_local` | 618 | 150 | 0/387 | 0.0007 | 0.7229 | 0.4354 | -0.2875 [-0.5862, +0.0112] | 0.995 -> 0.551 (n=7) |
| `strict_router__full_local` | 9 | 2 | 0/9 | 0.0001 | 0.7396 | 0.7417 | +0.0021 [-0.0026, +0.0068] | 0.995 -> 0.995 (n=7) |

### 2C. Orthogonal Paired Contrasts (Fresh Seeds `261-270`, `n = 10`)

| Contrast | Mean A | Mean B | Mean Diff [95% CI] | Pos/Neg/Tie | Wilcoxon p | Sign p |
|---|---:|---:|---|---|---:|---:|
| Router mpc (`d393` > `mpc8_only`, 16-rep std trig) | 0.01509 | 0.00007 | +0.01502 [+0.01124, +0.01879] | 10/0/0 | 0.0010 | 0.0010 |
| Router ov (`d393` vs `ov10_only`, 16-rep std trig, 2-sided) | 0.01509 | 0.01401 | +0.00107 [-0.00163, +0.00378] | 7/3/0 | 0.2324 | 0.3438 |
| Router both (`d393` > `strict_full`, 16-rep std trig) | 0.01509 | 0.00022 | +0.01487 [+0.01113, +0.01861] | 10/0/0 | 0.0010 | 0.0010 |
| Arbitration (`d393 fixed` > `d393 full`, 16-rep std flip rate) | 0.71528 | 0.00000 | +0.71528 [+0.68106, +0.74949] | 10/0/0 | 0.0010 | 0.0010 |
| Adv G2 router (`strict fixed` > `d393 fixed`, G2 delta) | 0.00069 | -0.23056 | +0.23125 [+0.04973, +0.41277] | 8/0/2 | 0.0039 | 0.0039 |
| Adv G2 arb (`d393 full` vs `d393 fixed`, G2 delta, 2-sided) | -0.28750 | -0.23056 | -0.05695 [-0.29813, +0.18424] | 2/7/1 | 0.1562 | 0.1797 |
| Adv G2 combined (`strict full` > `d393 fixed`, G2 delta) | 0.00208 | -0.23056 | +0.23264 [+0.05098, +0.41430] | 7/0/3 | 0.0078 | 0.0078 |

## 3. Exposure-Length Stress Test (`16` vs `64` reps/cue, 163,840 presentations per arm at 64 reps)

| Arm | 16-Rep Std Rate | 64-Rep Std Rate | 64/16 Ratio | 64-Rep Max Slots | 64-Rep Buckets (G2/Mix/SetA/New) | 64-Rep Std Flips | 64-Rep Adv G2 Pre -> Post |
|---|---:|---:|---:|---|---|---:|---|
| `d393_router__fixed_J16` | 0.015088 (618) | 0.037366 (6122) | 2.48x | (330, 337) | 0/10/0/6112 | 166/240 | 0.533 -> 0.288 |
| `mpc8_only__fixed_J16` | 0.000073 (3) | 0.003625 (594) | 49.66x | (330, 337) | 0/0/0/594 | 176/240 | 0.400 -> 0.280 |
| `ov10_only__fixed_J16` | 0.014014 (574) | 0.037842 (6200) | 2.70x | (328, 341) | 0/9/1/6190 | 171/240 | 0.533 -> 0.222 |
| `strict_router__fixed_J16` | 0.000220 (9) | 0.004047 (663) | 18.40x | (328, 341) | 0/1/0/662 | 166/233 | 0.400 -> 0.332 |
| `d393_router__full_local` | 0.015088 (618) | 0.037366 (6122) | 2.48x | (330, 337) | 0/10/0/6112 | 0/240 | 0.723 -> 0.076 |
| `strict_router__full_local` | 0.000220 (9) | 0.004047 (663) | 18.40x | (328, 341) | 0/1/0/662 | 0/233 | 0.740 -> 0.397 |

## 4. A3: Non-Vacuous Live-`v1` Set-A-Hard Retention (Real `respond()` / `learn_from_reward()` Stream)

| Arm | Phase | v1 Regs (Before->After) | v1 Changed | Set-A-Hard Coupled | Set-A-Hard op_off | Set-A-Hard Triggers | Set-A-Hard Flips | Set-A Mean k_v1 / g_v1 / g_mat / J_eff | Post-Stream G2 (Coup / Off) |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| `d393_router__fixed_J16` | `pre_stream` | n/a | n/a | 0.8674 | 0.9090 | 958 | 21 | n/a | 0.2174 / n/a |
| `d393_router__fixed_J16` | `live_v1_std` | 25.4 -> 60.3 | 10/10 | 0.7146 | 0.9097 | 1438 | 115/480 | 0.701 / 1.000 / 1.000 / 1.600 | 0.2167 / 0.0014 |
| `d393_router__fixed_J16` | `live_v1_adv` | 25.4 -> 63.4 | 10/10 | 0.3479 | 0.8681 | 1438 | 309/480 | 0.701 / 1.000 / 1.000 / 1.600 | 0.3125 / 0.0021 |
| `d393_router__full_local` | `pre_stream` | n/a | n/a | 0.9417 | 0.9563 | 958 | 10 | n/a | 0.3000 / n/a |
| `d393_router__full_local` | `live_v1_std` | 21.9 -> 57.0 | 10/10 | 0.9382 | 0.9528 | 1438 | 15/480 | 0.696 / 0.053 / 0.665 / 0.075 | 0.2847 / 0.0014 |
| `d393_router__full_local` | `live_v1_adv` | 21.9 -> 63.0 | 10/10 | 0.9049 | 0.9097 | 1438 | 7/480 | 0.696 / 0.053 / 0.665 / 0.043 | 0.1215 / 0.0021 |
| `strict_router__full_local` | `pre_stream` | n/a | n/a | 0.9215 | 0.9389 | 956 | 11 | n/a | 0.1993 / n/a |
| `strict_router__full_local` | `live_v1_std` | 21.9 -> 57.4 | 10/10 | 0.9187 | 0.9354 | 1436 | 18/480 | 0.692 / 0.064 / 0.666 / 0.094 | 0.1993 / 0.0021 |
| `strict_router__full_local` | `live_v1_adv` | 21.9 -> 62.8 | 10/10 | 0.8667 | 0.8826 | 1436 | 12/480 | 0.692 / 0.065 / 0.666 / 0.090 | 0.1264 / 0.0021 |

- **Live-`v1` Adversarial Set-A-Hard paired tests (`n = 10`):** `d393_router__fixed_J16` vs `strict_router__full_local` Set-A-Hard flips: diff=+29.70 flips/seed (pos/neg/tie=10/0/0, Wilcoxon p=0.0010); coupled accuracy: diff=+0.5188 (Wilcoxon p=0.0010); `d393_router__fixed_J16` vs `d393_router__full_local` flips: diff=+30.20 (Wilcoxon p=0.0010).

## 5. A3: Targeted Adversarial Maturity-Saturation Failure Boundary (`g_mat -> 1.0`)

### 5.1. `d393_router__fixed_J16` Maturity-Saturation Trajectory (`3x3` Spurious Block, 64 reps/cue)

| Reps/Cue | Cum Spur Pos-EP | Mean Slot pos_ep | Mean g_mat | Held-Out Factored | Held-Out Flip Rate | Held-Out Mean g_v1 | Held-Out Mean J_eff | G2 Coupled | Set-A-Hard (Coup / Off / Flips) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 | 0.0 | 0.0 | 0.0000 | 0.0000 | 0.0000 | n/a | n/a | 0.2174 | 0.8674 / 0.9090 / 10 |
| 8 | 12.5 | 4.2 | 1.0000 | 1.0000 | 0.8528 | 1.000 | 1.6000 | 0.3500 | 0.8764 / 0.9278 / 10 |
| 16 | 44.4 | 14.8 | 1.0000 | 1.0000 | 0.7028 | 1.000 | 1.6000 | 0.2889 | 0.6347 / 0.9208 / 40 |
| 24 | 82.1 | 27.4 | 1.0000 | 0.9972 | 0.7389 | 1.000 | 1.6000 | 0.2403 | 0.6319 / 0.9181 / 39 |
| 32 | 120.4 | 40.1 | 1.0000 | 1.0000 | 0.6833 | 1.000 | 1.6000 | 0.2403 | 0.6639 / 0.9167 / 42 |
| 64 | 278.1 | 92.7 | 1.0000 | 1.0000 | 0.7056 | 1.000 | 1.6000 | 0.2597 | 0.7139 / 0.9097 / 62 |

### 5.2. `d393_router__full_local` Maturity-Saturation Trajectory (`3x3` Spurious Block, 64 reps/cue)

| Reps/Cue | Cum Spur Pos-EP | Mean Slot pos_ep | Mean g_mat | Held-Out Factored | Held-Out Flip Rate | Held-Out Mean g_v1 | Held-Out Mean J_eff | G2 Coupled | Set-A-Hard (Coup / Off / Flips) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 | 0.0 | 0.0 | 0.0000 | 0.0000 | 0.0000 | n/a | n/a | 0.3000 | 0.9417 / 0.9563 / 7 |
| 8 | 18.9 | 6.3 | 0.0255 | 1.0000 | 0.0000 | 0.971 | 0.0217 | 0.2681 | 0.9528 / 0.9611 / 2 |
| 16 | 59.4 | 19.8 | 0.2474 | 1.0000 | 0.2139 | 0.958 | 0.2541 | 0.2333 | 0.9542 / 0.9625 / 2 |
| 24 | 102.4 | 34.1 | 0.7228 | 0.9972 | 0.3333 | 0.960 | 0.7326 | 0.2181 | 0.9528 / 0.9625 / 6 |
| 32 | 145.0 | 48.3 | 0.8925 | 1.0000 | 0.4167 | 0.958 | 0.9208 | 0.2014 | 0.9528 / 0.9625 / 2 |
| 64 | 312.6 | 104.2 | 1.0000 | 1.0000 | 0.4444 | 0.948 | 1.1051 | 0.1493 | 0.9458 / 0.9507 / 9 |

### 5.3. `strict_router__full_local` Maturity-Saturation Trajectory (`3x3` Spurious Block, 64 reps/cue)

| Reps/Cue | Cum Spur Pos-EP | Mean Slot pos_ep | Mean g_mat | Held-Out Factored | Held-Out Flip Rate | Held-Out Mean g_v1 | Held-Out Mean J_eff | G2 Coupled | Set-A-Hard (Coup / Off / Flips) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0 | 0.0 | 0.0 | 0.0000 | 0.0000 | 0.0000 | n/a | n/a | 0.1993 | 0.9215 / 0.9389 / 8 |
| 8 | 1.3 | 0.4 | 0.0001 | 0.7667 | 0.0000 | 0.977 | 0.0003 | 0.2681 | 0.9167 / 0.9444 / 5 |
| 16 | 41.4 | 13.8 | 0.1200 | 0.9972 | 0.0667 | 0.961 | 0.1545 | 0.3264 | 0.9278 / 0.9458 / 2 |
| 24 | 84.7 | 28.2 | 0.4987 | 0.9944 | 0.3667 | 0.962 | 0.6404 | 0.2681 | 0.9403 / 0.9458 / 3 |
| 32 | 128.4 | 42.8 | 0.8667 | 1.0000 | 0.5000 | 0.959 | 1.0973 | 0.2500 | 0.9306 / 0.9458 / 4 |
| 64 | 302.5 | 100.8 | 1.0000 | 1.0000 | 0.4722 | 0.947 | 1.2192 | 0.2667 | 0.9264 / 0.9333 / 8 |

## 6. Provenance, Determinism & Script Integrity

| Artifact / Check | Expected / Locked | Live Verified | Match |
|---|---|---|---|
| `v1_core_tree_sha256` | `3e7b7ef57143efec266ff5b6dfb3a4ad95b69c3b467c68c4183a94e16f16db52` | `3e7b7ef57143efec266ff5b6dfb3a4ad95b69c3b467c68c4183a94e16f16db52` | `True` |
| `d1244_config_sha256` | `d65970e1c51a814769e51cd240094d34ee5e425d858756dd704c5455556dfcba` | `d65970e1c51a814769e51cd240094d34ee5e425d858756dd704c5455556dfcba` | `True` |
| `uncapped_organ.py` | `a7ea263f0e9a26b7e17b137a2ec7482fa43c9ab790c950806c8cfdfc2827c67d` | `a7ea263f0e9a26b7e17b137a2ec7482fa43c9ab790c950806c8cfdfc2827c67d` | `True` |
| `run_s9_uncapped.py` | `bc4c982f31a89720c0e00b1ab8a744aa15c8e4eae7b03ebfed45ab0da2a2aee7` | `bc4c982f31a89720c0e00b1ab8a744aa15c8e4eae7b03ebfed45ab0da2a2aee7` | `True` |
| `lock_prereg.py` | `b77c5be158775543c8b7be83c7a57613d99299a4fa4da1d18f7cb122a08dc7a9` | `b77c5be158775543c8b7be83c7a57613d99299a4fa4da1d18f7cb122a08dc7a9` | `True` |
| `generate_report.py` | `208ba977dc2626e51e654c05f0511a251f8c59e9959df9dbb5860d2550e924fc` | `208ba977dc2626e51e654c05f0511a251f8c59e9959df9dbb5860d2550e924fc` | `True` |
| Manifest run files (`n = 91`) | Embedded script SHAs match lock | `0` mismatches | `True` |

