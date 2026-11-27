# Wave 4 Track 4C (`d404_extraspecial32_fs`): True Frobenius-Schur Indicator Falsifier on the Order-32 Extraspecial Pair (`2^{1+4}_+` vs `2^{1+4}_-`)

> **Provenance & Scope:** All analyses study a classical energy-based coupled-oscillator dynamical system whose compact Lie-group transport couplings (`Sp(2)`, `SO(5)`, `SO(4)`, `SU(4)`, `SU(2)`, `U(1)`) are adapted via pure two-phase symmetric Equilibrium Propagation (EP) on order-32 extraspecial Cayley tables. Every table, statistic, p-value, CI, and reconciliation check below is generated programmatically by `generate_report.py` from locked artifacts (`dev_sweep_es32.json`, `PREREG_LOCK.json`, `results_es32.json`) and algebraic verifications in `es32_group_tasks.py`. `PREREG_LOCK.json` was local and self-attested (`1s` before fresh run start) and verified bit-for-bit at both start and end of `--run-fresh`.

## Executive Verdict & Summary

**Verdict:** **Preregistered criterion met (4/4 Holm). Exact Lie-algebra-matched and width-matched Frobenius-Schur dissociation on order-32 extraspecial groups.**

*Pre-run lock verdict rule (`PREREG_LOCK.json`, verbatim):* `TRUE FROBENIUS-SCHUR INDICATOR DISSOCIATION CONFIRMED if ES1, ES2, ES3, and ES4 ALL reject at Holm alpha=0.05 in the predicted positive direction (Sp2 > SO5 and Sp2 > SO4 on FS=-1 E_minus relative to FS=+1 E_plus on both element accuracy and sign-given-coset, AND positive control SU4 > abelian U1 across both E_plus and E_minus); PARTIAL SUPPORT if a proper subset of ES1-ES4 rejects in the predicted direction; FALSIFIED if zero of ES1-ES4 reject in the predicted direction (or if any rejects significantly in the opposite direction).`

Across `n = 15` fresh seeds (`361–375`), separating the Frobenius-Schur indicator `nu_2(chi_4)` (`+1` vs `-1`) completely from `SU(2)`-embeddability (since NEITHER `E_+ = 2^{1+4}_+` nor `E_- = 2^{1+4}_-` admits any non-abelian `SU(2)` homomorphism): (1) **Exact Lie-algebra-matched (`sp(2) ~= so(5)`, dim `20`, rank `4`) crossover (`ES1`)**: `mean = +0.5292` (`t95 [0.3541, 0.7043]`, signs `14/1/0`, exact tie-perm `p = 0.00012207`, Holm `p = 0.000244141`); (2) **Exact state-width-matched (`D_T2 = 16`, `W = 512`) `Sp2_ch2` vs `SO4_ch4` crossover (`ES2`)**: `mean = +0.6156` (`t95 [0.4782, 0.7530]`, signs `15/0/0`, exact `p = 6.10352e-05`, Holm `p = 0.000244141`); (3) **Sign-given-coset (`z`-antipodal) crossover (`ES3`)**: `mean = +0.3574` (`t95 [0.2571, 0.4577]`, signs `14/1/0`, exact `p = 0.00012207`, Holm `p = 0.000244141`); (4) **Positive vs Abelian control (`ES4`, `SU4_ch2` vs `U1_ch8`)**: `mean = +0.5083` (`t95 [0.4402, 0.5764]`, signs `15/0/0`, exact `p = 6.10352e-05`, Holm `p = 0.000244141`). All 4 also replicate on the zero-two-orientation-witness `1-orient` stratum (`ES1_1or = +0.5362`, `ES2_1or = +0.7071`, `ES3_1or = +0.3306`, `ES4_1or = +0.5356`). Non-Latin `random_32` leak detectors sit at chance (`0.0276–0.0361` vs `0.03125`, min `p = 0.0753174`).

## 1. Programmatically Verified Representation Theory & Group Algebra (`E_+` vs `E_-`)

| Group | Order | Center `Z = G'` | Quotient `G/Z` | Conj. Classes | Irrep Degrees | Order 1 / 2 / 4 | Non-Comm / `z`-Anti (Unord) | Intercalates | FS `nu_2(chi_4)` | Unique Bilinear Form | Faithful Embeddings (`SO4 / SO5 / Sp2 / SU4 / SU2 / U1`) |
|---|---:|---|---|---:|---|---|---:|---:|---:|---|---|
| `E_plus` | 32 | `[0, 16]` | `Z_2^4 (abelian, order 16)` | 17 | `1^16, 4^1` | `1 / 19 / 12` | `240 / 240` | 4864 | `+1` | `symmetric` | `YES / YES / no / YES / no / no` |
| `E_minus` | 32 | `[0, 16]` | `Z_2^4 (abelian, order 16)` | 17 | `1^16, 4^1` | `1 / 11 / 20` | `240 / 240` | 2816 | `-1` | `skew-symmetric` | `no / no / YES / YES / no / no` |

**Latin-Square Baselines & Split Mask Diversity (Exact Balanced HiGHS MILP Splits, Seeds `361–375`):**

| Group | Stratum | Unique Masks | Train / Held-Out | `rev_nc` (`z`-anti) | Latin Forced Acc | Latin Uniform Cand Acc |
|---|---|---:|---|---:|---:|---:|
| `E_plus` | `witnessed` | 15/15 | 640 / 384 (k=12) | 160/240 | 0.0047 | 0.2373 |
| `E_plus` | `1-orient` | 15/15 | 576 / 448 (k=14) | 240/240 | 0.0000 | 0.1706 |
| `E_minus` | `witnessed` | 15/15 | 640 / 384 (k=12) | 160/240 | 0.0033 | 0.2369 |
| `E_minus` | `1-orient` | 15/15 | 576 / 448 (k=14) | 240/240 | 0.0003 | 0.1714 |

## 2. Lie-Group Arm Geometry, Parameter Counts, & Symmetric Dev Sweep (`101–102`)

| Arm | Transport | `n_ch` | `d_ch` | State `D_T2` | Lie Dim (`R`) | Torus Rank | `gram_R` | `W` Params | Total Params | Dev Selected Config (`lr_W, lr_op, wd_W`) | Grid Edge | Dev `E+` / `E-` `ho_acc` | Dev101 `min_cos` (`max_rel`) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|
| `Sp2_ch2` | `Sp2` | 2 | 8 | 16 | 20 | 4 | 2.0 | 512 | 1600 | cfg 3 (`0.30, 11.5, 0.015`) | `min lr_W` | 0.978 / 1.000 | 0.99999 (0.0050) |
| `SO5_ch2` | `SO5` | 2 | 5 | 10 | 20 | 4 | 1.0 | 320 | 1216 | cfg 5 (`0.42, 14.0, 0.018`) | `max lr_op` | 0.577 / 0.376 | 1.00000 (0.0016) |
| `SO4_ch4` | `SO4` | 4 | 4 | 16 | 24 | 8 | 1.0 | 512 | 1664 | cfg 2 (`0.50, 11.0, 0.012`) | `interior` | 0.997 / 0.612 | 1.00000 (0.0013) |
| `SU4_ch2` | `SU4` | 2 | 8 | 16 | 30 | 6 | 2.0 | 512 | 1920 | cfg 5 (`0.42, 14.0, 0.018`) | `max lr_op` | 0.961 / 1.000 | 1.00000 (0.0010) |
| `SU2_ch4` | `SU2` | 4 | 4 | 16 | 12 | 4 | 4.0 | 512 | 1280 | cfg 3 (`0.30, 11.5, 0.015`) | `min lr_W` | 0.296 / 0.697 | 1.00000 (0.0010) |
| `U1_ch8` | `U1` | 8 | 2 | 16 | 8 | 8 | 2.0 | 512 | 1024 | cfg 5 (`0.42, 14.0, 0.018`) | `max lr_op` | 0.298 / 0.408 | 1.00000 (0.0019) |

## 3. Pre-Registered Primary Holm-Bonferroni Family (`ES1–ES4`, `n = 15` Fresh Seeds `361–375`)

| ID | Contrast | Mean +/- SD | `t95` CI | Median `[IQR]` | Signs (`+/-/0`) | Exact Tie-Perm `p` | Holm `p` (Two-Sided) | Reject `0.05` |
|---|---|---:|---|---|---|---:|---:|---|
| **ES1** | Exact Lie-algebra-matched (`sp(2) ~= so(5)`, dim 20, rank 4) witnessed elem acc: `(Sp2_ch2 - SO5_ch2)_{E-} - (Sp2_ch2 - SO5_ch2)_{E+}` | +0.5292 +/- 0.3162 | [0.3541, 0.7043] | +0.6250 [0.3125, 0.7617] | 14/1/0 | 4/32768 (0.00012207) | 0.000244141 | YES |
| **ES2** | Exact state-width-matched (`D_T2=16, W=512`) witnessed elem acc: `(Sp2_ch2 - SO4_ch4)_{E-} - (Sp2_ch2 - SO4_ch4)_{E+}` | +0.6156 +/- 0.2482 | [0.4782, 0.7530] | +0.5391 [0.4648, 0.7552] | 15/0/0 | 2/32768 (6.10352e-05) | 0.000244141 | YES |
| **ES3** | State-width-matched (`D_T2=16`) witnessed `sign-given-coset`: `(Sp2_ch2 - SO4_ch4)_{E-} - (Sp2_ch2 - SO4_ch4)_{E+}` | +0.3574 +/- 0.1811 | [0.2571, 0.4577] | +0.3879 [0.2393, 0.4734] | 14/1/0 | 4/32768 (0.00012207) | 0.000244141 | YES |
| **ES4** | Positive vs Abelian control mean witnessed acc across BOTH groups: `0.5*(E+ + E-)(SU4_ch2) - 0.5*(E+ + E-)(U1_ch8)` | +0.5083 +/- 0.1230 | [0.4402, 0.5764] | +0.5352 [0.4694, 0.6042] | 15/0/0 | 2/32768 (6.10352e-05) | 0.000244141 | YES |

### 3B. Sensitivity & Leave-One-Seed-Out (LOO) Robustness for `ES1–ES4`

| ID | Exact Tie-Perm `p` | SciPy Exact Wilcoxon `p` | Sign-Test `p` | Pratt Wilcoxon `p` | Paired-`t` `p` | Worst LOO Tie-Perm `p` (Dropped Seed) |
|---|---:|---:|---:|---:|---:|---|
| **ES1** | 0.00012207 | 0.00012207 | 0.000976562 | 0.00012207 | 1.4456e-05 | 0.000244141 (`any of 14 seeds (361..)`) |
| **ES2** | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 | 1.52894e-07 | 0.00012207 (`any of 15 seeds (361..)`) |
| **ES3** | 0.00012207 | 0.00012207 | 0.000976562 | 0.00012207 | 2.31994e-06 | 0.000244141 (`any of 14 seeds (361..)`) |
| **ES4** | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 | 2.14862e-10 | 0.00012207 (`any of 15 seeds (361..)`) |

## 4. Pre-Specified Secondary Contrasts (Substantive BH-FDR; `random_32` Split Out)

| Secondary Contrast | Mean +/- SD | `t95` CI | Signs (`+/-/0`) | Exact Tie-Perm `p` | BH-FDR `q` |
|---|---:|---|---|---:|---:|
| `1or_LieAlgMatched_Sp2_vs_SO5_ho_crossover` | +0.5362 +/- 0.2341 | [0.4065, 0.6658] | 15/0/0 | 6.10352e-05 | 0.00012207 |
| `1or_WidthMatched_Sp2_vs_SO4_ho_crossover` | +0.7071 +/- 0.2723 | [0.5564, 0.8579] | 14/1/0 | 0.00012207 | 0.000189887 |
| `1or_WidthMatched_Sp2_vs_SO4_sgc_crossover` | +0.3306 +/- 0.2158 | [0.2111, 0.4501] | 14/1/0 | 0.000610352 | 0.000813802 |
| `1or_PositiveControl_SU4_vs_U1_mean_ho` | +0.5356 +/- 0.1346 | [0.4611, 0.6102] | 15/0/0 | 6.10352e-05 | 0.00012207 |
| `wit_LieAlgMatched_Sp2_vs_SO5_sgc_crossover` | +0.2458 +/- 0.2854 | [0.0878, 0.4039] | 12/3/0 | 0.00537109 | 0.00653872 |
| `1or_LieAlgMatched_Sp2_vs_SO5_sgc_crossover` | +0.1690 +/- 0.2073 | [0.0542, 0.2838] | 13/2/0 | 0.00671387 | 0.00783285 |
| `1or_za_comm_crossover_SO4_vs_Sp2` | +0.3589 +/- 0.2148 | [0.2400, 0.4778] | 14/1/0 | 0.000305176 | 0.000427246 |
| `1or_za_comm_crossover_SO5_vs_Sp2` | +0.1556 +/- 0.3706 | [-0.0497, 0.3608] | 12/3/0 | 0.0861816 | 0.0893736 |
| `wit_SU4_vs_SU2_mean_ho` | +0.3069 +/- 0.1443 | [0.2270, 0.3869] | 14/1/0 | 0.000183105 | 0.00026984 |
| `wit_SU4_vs_SU2_E_plus` | +0.4863 +/- 0.1819 | [0.3855, 0.5870] | 14/1/0 | 0.00012207 | 0.000189887 |
| `wit_SU4_vs_SU2_E_minus` | +0.1276 +/- 0.1784 | [0.0288, 0.2264] | 13/2/0 | 0.00836182 | 0.00936523 |
| `wit_SU4_vs_U1_E_plus` | +0.4870 +/- 0.2193 | [0.3656, 0.6084] | 14/1/0 | 0.00012207 | 0.000189887 |
| `wit_SU4_vs_U1_E_minus` | +0.5297 +/- 0.1793 | [0.4304, 0.6290] | 14/1/0 | 0.00012207 | 0.000189887 |
| `arm_E_minus_wit_Sp2_vs_SO5` | +0.5415 +/- 0.0991 | [0.4866, 0.5964] | 15/0/0 | 6.10352e-05 | 0.00012207 |
| `arm_E_plus_wit_Sp2_vs_SO5` | +0.0123 +/- 0.2627 | [-0.1331, 0.1578] | 5/10/0 | 0.846924 | 0.846924 |
| `arm_E_minus_wit_Sp2_vs_SO4` | +0.4082 +/- 0.1238 | [0.3396, 0.4767] | 15/0/0 | 6.10352e-05 | 0.00012207 |
| `arm_E_plus_wit_Sp2_vs_SO4` | -0.2075 +/- 0.1587 | [-0.2954, -0.1196] | 0/15/0 | 6.10352e-05 | 0.00012207 |
| `arm_E_minus_wit_Sp2_vs_SU2` | +0.1832 +/- 0.1302 | [0.1111, 0.2553] | 15/0/0 | 6.10352e-05 | 0.00012207 |
| `arm_E_plus_wit_SO4_vs_SU2` | +0.5142 +/- 0.1335 | [0.4403, 0.5882] | 15/0/0 | 6.10352e-05 | 0.00012207 |
| `arm_E_plus_wit_SO5_vs_SU2` | +0.2944 +/- 0.2338 | [0.1650, 0.4239] | 12/3/0 | 0.000854492 | 0.00108754 |
| `train_ES1_Sp2_vs_SO5_wit_crossover` | +0.1565 +/- 0.2021 | [0.0445, 0.2684] | 12/3/0 | 0.0227661 | 0.0245174 |
| `gengap_ES1_Sp2_vs_SO5_wit_crossover` | -0.3727 +/- 0.1709 | [-0.4674, -0.2780] | 0/15/0 | 6.10352e-05 | 0.00012207 |
| `train_ES2_Sp2_vs_SO4_wit_crossover` | +0.1260 +/- 0.0778 | [0.0830, 0.1691] | 15/0/0 | 6.10352e-05 | 0.00012207 |
| `gengap_ES2_Sp2_vs_SO4_wit_crossover` | -0.4896 +/- 0.2077 | [-0.6046, -0.3746] | 0/15/0 | 6.10352e-05 | 0.00012207 |
| `hom_opt_res_Sp2_E_plus_minus_E_minus` | +0.8318 +/- 0.0155 | [0.8232, 0.8403] | 15/0/0 | 6.10352e-05 | 0.00012207 |
| `faithful_hom_lift_Sp2_vs_SO4_wit_crossover` | +1.6000 +/- 0.5071 | [1.3192, 1.8808] | 15/0/0 | 6.10352e-05 | 0.00012207 |
| `faithful_hom_lift_Sp2_vs_SO5_wit_crossover` | +1.0667 +/- 0.2582 | [0.9237, 1.2097] | 15/0/0 | 6.10352e-05 | 0.00012207 |
| `c1_ff_1or_za_SO4_vs_Sp2_crossover` | +1.0979 +/- 0.3609 | [0.8980, 1.2978] | 15/0/0 | 6.10352e-05 | 0.00012207 |

### 4B. Training-Accuracy & Generalization-Gap (`train_acc - ho_acc`) Crossover Decomposition

| Pairing & Stratum | Held-Out Crossover | Train Crossover `[t95]` | Train `p` | Gen-Gap Crossover `[t95]` | Gen-Gap `p` | Gap Share of HO Crossover |
|---|---:|---|---:|---|---:|---:|
| `LieAlgMatched_Sp2_vs_SO5_witnessed` | +0.5292 | +0.1565 [0.045, 0.268] | 0.0227661 | -0.3727 [-0.467, -0.278] | 6.10352e-05 | 70.4% |
| `LieAlgMatched_Sp2_vs_SO5_1-orient` | +0.5362 | +0.0898 [-0.009, 0.188] | 0.0811157 | -0.4463 [-0.575, -0.318] | 6.10352e-05 | 83.2% |
| `WidthMatched_Sp2_vs_SO4_witnessed` | +0.6156 | +0.1260 [0.083, 0.169] | 6.10352e-05 | -0.4896 [-0.605, -0.375] | 6.10352e-05 | 79.5% |
| `WidthMatched_Sp2_vs_SO4_1-orient` | +0.7071 | +0.1089 [0.053, 0.164] | 0.00836182 | -0.5982 [-0.700, -0.496] | 6.10352e-05 | 84.6% |

## 5. Complete `Group x Stratum x Arm` Performance Breakdown (`n = 15` Fresh Seeds)

| Group | Stratum | Arm | Train Acc | Held-Out Acc `[t95]` | Coset (`G/Z`) Acc `[t95]` | `sign-given-coset` (Pooled) | `z`-Partner Errs | `z`-Anti `comm_rate` (`swap_rate`) | `cxc` `z`-Flips |
|---|---|---|---:|---|---|---:|---:|---:|---:|
| `E_plus` | `witnessed` | `Sp2_ch2` | 0.955 | 0.728 [0.646, 0.810] | 0.741 [0.672, 0.809] | 0.983 (4195/4266) | 71/5760 (0.012) | 0.013 (0.011) | 3/30 |
| `E_plus` | `witnessed` | `SO5_ch2` | 0.894 | 0.716 [0.603, 0.829] | 0.872 [0.798, 0.946] | 0.821 (4124/5022) | 898/5760 (0.156) | 0.182 (0.160) | 6/30 |
| `E_plus` | `witnessed` | `SO4_ch4` | 0.992 | 0.936 [0.895, 0.977] | 0.984 [0.973, 0.995] | 0.951 (5390/5668) | 278/5760 (0.048) | 0.053 (0.046) | 1/30 |
| `E_plus` | `witnessed` | `SU4_ch2` | 0.965 | 0.908 [0.806, 1.010] | 0.956 [0.907, 1.005] | 0.949 (5229/5508) | 279/5760 (0.048) | 0.050 (0.049) | 3/30 |
| `E_plus` | `witnessed` | `SU2_ch4` | 0.794 | 0.422 [0.355, 0.488] | 0.496 [0.411, 0.581] | 0.849 (2428/2859) | 431/5760 (0.075) | 0.096 (0.075) | 9/30 |
| `E_plus` | `witnessed` | `U1_ch8` | 0.807 | 0.421 [0.374, 0.468] | 0.722 [0.612, 0.832] | 0.583 (2424/4158) | 1734/5760 (0.301) | 0.315 (0.294) | 15/30 |
| `E_plus` | `1-orient` | `Sp2_ch2` | 0.944 | 0.593 [0.485, 0.700] | 0.597 [0.492, 0.702] | 0.993 (3983/4010) | 27/6720 (0.004) | 0.007 (0.004) | 0/30 |
| `E_plus` | `1-orient` | `SO5_ch2` | 0.858 | 0.619 [0.514, 0.724] | 0.852 [0.753, 0.951] | 0.726 (4159/5725) | 1566/6720 (0.233) | 0.297 (0.237) | 6/30 |
| `E_plus` | `1-orient` | `SO4_ch4` | 0.964 | 0.861 [0.757, 0.964] | 0.965 [0.931, 1.000] | 0.891 (5783/6488) | 705/6720 (0.105) | 0.109 (0.103) | 3/30 |
| `E_plus` | `1-orient` | `SU4_ch2` | 0.993 | 0.927 [0.852, 1.001] | 0.940 [0.879, 1.000] | 0.986 (6229/6315) | 86/6720 (0.013) | 0.016 (0.014) | 1/30 |
| `E_plus` | `1-orient` | `SU2_ch4` | 0.819 | 0.375 [0.287, 0.463] | 0.528 [0.380, 0.677] | 0.710 (2522/3551) | 1029/6720 (0.153) | 0.185 (0.152) | 1/30 |
| `E_plus` | `1-orient` | `U1_ch8` | 0.791 | 0.372 [0.324, 0.421] | 0.645 [0.530, 0.760] | 0.577 (2502/4333) | 1831/6720 (0.272) | 0.319 (0.272) | 11/30 |
| `E_minus` | `witnessed` | `Sp2_ch2` | 1.000 | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 (5760/5760) | 0/5760 (0.000) | 0.000 (0.000) | 0/30 |
| `E_minus` | `witnessed` | `SO5_ch2` | 0.782 | 0.459 [0.404, 0.513] | 0.802 [0.681, 0.922] | 0.572 (2641/4617) | 1976/5760 (0.343) | 0.374 (0.334) | 10/30 |
| `E_minus` | `witnessed` | `SO4_ch4` | 0.911 | 0.592 [0.523, 0.660] | 0.964 [0.939, 0.988] | 0.614 (3409/5551) | 2142/5760 (0.372) | 0.386 (0.370) | 12/30 |
| `E_minus` | `witnessed` | `SU4_ch2` | 0.973 | 0.944 [0.848, 1.041] | 0.990 [0.980, 1.000] | 0.954 (5440/5703) | 263/5760 (0.046) | 0.041 (0.046) | 2/30 |
| `E_minus` | `witnessed` | `SU2_ch4` | 0.944 | 0.817 [0.745, 0.889] | 0.819 [0.749, 0.890] | 0.997 (4705/4720) | 15/5760 (0.003) | 0.013 (0.002) | 0/30 |
| `E_minus` | `witnessed` | `U1_ch8` | 0.806 | 0.415 [0.366, 0.463] | 0.750 [0.652, 0.849] | 0.553 (2389/4322) | 1933/5760 (0.336) | 0.346 (0.320) | 15/30 |
| `E_minus` | `1-orient` | `Sp2_ch2` | 1.000 | 0.999 [0.996, 1.002] | 0.999 [0.996, 1.002] | 1.000 (6711/6711) | 0/6720 (0.000) | 0.000 (0.000) | 0/30 |
| `E_minus` | `1-orient` | `SO5_ch2` | 0.824 | 0.489 [0.438, 0.540] | 0.869 [0.780, 0.958] | 0.562 (3284/5842) | 2558/6720 (0.381) | 0.445 (0.388) | 14/30 |
| `E_minus` | `1-orient` | `SO4_ch4` | 0.911 | 0.559 [0.503, 0.616] | 0.982 [0.960, 1.003] | 0.570 (3759/6596) | 2837/6720 (0.422) | 0.461 (0.428) | 10/30 |
| `E_minus` | `1-orient` | `SU4_ch2` | 0.989 | 0.903 [0.799, 1.008] | 0.941 [0.881, 1.000] | 0.960 (6069/6322) | 253/6720 (0.038) | 0.039 (0.037) | 0/30 |
| `E_minus` | `1-orient` | `SU2_ch4` | 0.944 | 0.773 [0.700, 0.846] | 0.775 [0.702, 0.848] | 0.997 (5194/5209) | 15/6720 (0.002) | 0.008 (0.004) | 0/30 |
| `E_minus` | `1-orient` | `U1_ch8` | 0.828 | 0.386 [0.336, 0.437] | 0.627 [0.522, 0.733] | 0.616 (2597/4216) | 1619/6720 (0.241) | 0.284 (0.247) | 2/30 |

## 6. Joint Per-Channel Homomorphism Diagnostics (Same-Channel `(opt_res, z_trace)`) & `C1` Antipodality

Unlike independent channel minimums, `Best-Ch Opt Res` and `Same-Ch z-Trace` below are ALWAYS recorded on the **exact same best-homomorphism channel `c*`** per seed. A seed is counted as a **Faithful Homomorphism Lift** iff at least one channel simultaneously satisfies `opt_gauge_rel_anti_res < 0.25` AND `center_trace < -0.50` (exact faithful targets: `z_trace = -1.000` for `Sp(2)`, `SO(4)`, `SU(4)`, and `z_trace = -3/5 = -0.600` for `SO(4) subset SO(5)`!). A **Quotient Homomorphism** simultaneously satisfies `opt_gauge_rel_anti_res < 0.25` AND `center_trace > +0.50` (`z -> +I`, abelian quotient `Z_2^4` only).

| Group | Stratum | Arm | `z`-Anti `ff_cos` (`== b_o0`) | `z`-Anti `b_free_cos` | Opt-Gauge Anti Res (All-Ch Mean / Best-Ch Mean) | Same-Ch `z`-Trace (Best Ch) | All-Ch `z`-Trace Mean | Faithful Lifts (`opt<0.25 & z<-0.5`) | Quotient Homs (`opt<0.25 & z>+0.5`) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| `E_plus` | `witnessed` | `Sp2_ch2` | -0.149 | -0.169 | 0.902 / 0.884 | -0.683 | -0.411 | 0/15 | 0/15 |
| `E_plus` | `witnessed` | `SO5_ch2` | +0.469 | +0.421 | 0.522 / 0.393 | +0.405 | +0.306 | 1/15 | 6/15 |
| `E_plus` | `witnessed` | `SO4_ch4` | +0.427 | +0.405 | 0.458 / 0.130 | -0.074 | +0.150 | 9/15 | 11/15 |
| `E_plus` | `witnessed` | `SU4_ch2` | -0.363 | -0.330 | 0.459 / 0.253 | -0.540 | -0.299 | 11/15 | 0/15 |
| `E_plus` | `witnessed` | `SU2_ch4` | +0.161 | +0.212 | 0.916 / 0.843 | +0.706 | -0.121 | 0/15 | 0/15 |
| `E_plus` | `witnessed` | `U1_ch8` | +0.515 | +0.535 | 0.659 / 0.443 | +0.945 | +0.367 | 0/15 | 0/15 |
| `E_plus` | `1-orient` | `Sp2_ch2` | -0.130 | -0.124 | 0.914 / 0.901 | -0.559 | -0.349 | 0/15 | 0/15 |
| `E_plus` | `1-orient` | `SO5_ch2` | +0.639 | +0.607 | 0.522 / 0.380 | +0.567 | +0.392 | 2/15 | 4/15 |
| `E_plus` | `1-orient` | `SO4_ch4` | +0.464 | +0.434 | 0.492 / 0.232 | -0.005 | +0.203 | 8/15 | 10/15 |
| `E_plus` | `1-orient` | `SU4_ch2` | -0.435 | -0.414 | 0.392 / 0.236 | -0.675 | -0.366 | 12/15 | 0/15 |
| `E_plus` | `1-orient` | `SU2_ch4` | +0.251 | +0.326 | 0.904 / 0.839 | +0.781 | +0.219 | 0/15 | 0/15 |
| `E_plus` | `1-orient` | `U1_ch8` | +0.521 | +0.539 | 0.672 / 0.464 | +0.890 | +0.330 | 0/15 | 0/15 |
| `E_minus` | `witnessed` | `Sp2_ch2` | -0.956 | -0.959 | 0.081 / 0.052 | -0.999 | -0.965 | 15/15 | 0/15 |
| `E_minus` | `witnessed` | `SO5_ch2` | +0.759 | +0.740 | 0.539 / 0.341 | +0.845 | +0.487 | 0/15 | 6/15 |
| `E_minus` | `witnessed` | `SO4_ch4` | +0.737 | +0.736 | 0.594 / 0.289 | +0.945 | +0.387 | 0/15 | 7/15 |
| `E_minus` | `witnessed` | `SU4_ch2` | -0.407 | -0.384 | 0.395 / 0.159 | -0.799 | -0.358 | 13/15 | 0/15 |
| `E_minus` | `witnessed` | `SU2_ch4` | -0.092 | -0.056 | 0.858 / 0.832 | +0.566 | -0.253 | 0/15 | 0/15 |
| `E_minus` | `witnessed` | `U1_ch8` | +0.565 | +0.585 | 0.640 / 0.441 | +0.940 | +0.409 | 0/15 | 0/15 |
| `E_minus` | `1-orient` | `Sp2_ch2` | -0.915 | -0.919 | 0.118 / 0.064 | -0.999 | -0.932 | 15/15 | 0/15 |
| `E_minus` | `1-orient` | `SO5_ch2` | +0.791 | +0.768 | 0.525 / 0.327 | +0.843 | +0.493 | 0/15 | 9/15 |
| `E_minus` | `1-orient` | `SO4_ch4` | +0.777 | +0.768 | 0.565 / 0.284 | +0.912 | +0.461 | 0/15 | 8/15 |
| `E_minus` | `1-orient` | `SU4_ch2` | -0.395 | -0.353 | 0.439 / 0.237 | -0.627 | -0.325 | 12/15 | 0/15 |
| `E_minus` | `1-orient` | `SU2_ch4` | -0.121 | -0.084 | 0.863 / 0.829 | +0.543 | -0.321 | 0/15 | 0/15 |
| `E_minus` | `1-orient` | `U1_ch8` | +0.475 | +0.493 | 0.684 / 0.458 | +0.914 | +0.266 | 0/15 | 0/15 |

## 7. Separately Reported Non-Latin Random-Table Leak Detectors (`random_32`, Chance = `1/32 = 0.03125`)

| Leak Detector | Chance | Arm | Mean Held-Out `[t95]` | `Delta` vs Chance | Exact Tie-Perm `p` |
|---|---:|---|---:|---:|---:|
| `random_32` | 0.03125 | `Sp2_ch2` | 0.0361 [0.0303, 0.0419] | +0.0049 | 0.116089 |
| `random_32` | 0.03125 | `SO5_ch2` | 0.0304 [0.0263, 0.0345] | -0.0009 | 0.71051 |
| `random_32` | 0.03125 | `SO4_ch4` | 0.0299 [0.0259, 0.0338] | -0.0014 | 0.381348 |
| `random_32` | 0.03125 | `SU4_ch2` | 0.0300 [0.0261, 0.0339] | -0.0012 | 0.120605 |
| `random_32` | 0.03125 | `SU2_ch4` | 0.0311 [0.0271, 0.0350] | -0.0002 | 0.967285 |
| `random_32` | 0.03125 | `U1_ch8` | 0.0276 [0.0227, 0.0325] | -0.0036 | 0.0753174 |

## 8. EP Gradient Fidelity (Init & Adapted, Both `ideal` and `finite_beta_prod` on Both `E_+` & `E_-`) & Cap-Hit Breakdown

**Gradcheck & Manifold Summary:** `36/36` checked rows satisfy `cos >= 0.9999` and `rel_err <= 0.015` (observed `min_cos = 0.999998`, `max_rel = 0.00190`). Manifold precision across all checked states: `max_orth_err = 2.33e-15`, `max_sp2_symp_err = 8.73e-16`, `max_su4_det_err = 3.22e-15`.

| Arm | Checkpoint | Regime | `W` cos (rel_err) | `U_tan` cos (rel_err) | `R_tan` cos (rel_err) | Max Res | Check |
|---|---|---|---|---|---|---:|---|
| `Sp2_ch2` | `init_N32` | `ideal` | 1.000000 (0.00002) | 1.000000 (0.00006) | 1.000000 (0.00003) | 9.9e-13 | PASS |
| `Sp2_ch2` | `init_N32` | `finite_beta_prod` | 1.000000 (0.00040) | 1.000000 (0.00097) | 1.000000 (0.00051) | 5.0e-07 | PASS |
| `Sp2_ch2` | `adapted_E_plus_wit_s361` | `finite_beta_prod` | 1.000000 (0.00039) | 1.000000 (0.00069) | 1.000000 (0.00101) | 5.0e-07 | PASS |
| `Sp2_ch2` | `adapted_E_plus_wit_s361` | `ideal` | 1.000000 (0.00002) | 1.000000 (0.00007) | 1.000000 (0.00006) | 1.0e-12 | PASS |
| `Sp2_ch2` | `adapted_E_minus_wit_s361` | `finite_beta_prod` | 1.000000 (0.00026) | 1.000000 (0.00060) | 0.999998 (0.00190) | 5.0e-07 | PASS |
| `Sp2_ch2` | `adapted_E_minus_wit_s361` | `ideal` | 1.000000 (0.00001) | 1.000000 (0.00002) | 1.000000 (0.00005) | 1.0e-12 | PASS |
| `SO5_ch2` | `init_N32` | `ideal` | 1.000000 (0.00004) | 1.000000 (0.00008) | 1.000000 (0.00004) | 9.9e-13 | PASS |
| `SO5_ch2` | `init_N32` | `finite_beta_prod` | 1.000000 (0.00068) | 1.000000 (0.00105) | 1.000000 (0.00060) | 5.0e-07 | PASS |
| `SO5_ch2` | `adapted_E_plus_wit_s361` | `finite_beta_prod` | 1.000000 (0.00087) | 1.000000 (0.00073) | 0.999999 (0.00161) | 5.0e-07 | PASS |
| `SO5_ch2` | `adapted_E_plus_wit_s361` | `ideal` | 1.000000 (0.00005) | 1.000000 (0.00003) | 1.000000 (0.00007) | 1.0e-12 | PASS |
| `SO5_ch2` | `adapted_E_minus_wit_s361` | `finite_beta_prod` | 1.000000 (0.00044) | 1.000000 (0.00076) | 0.999999 (0.00152) | 5.0e-07 | PASS |
| `SO5_ch2` | `adapted_E_minus_wit_s361` | `ideal` | 1.000000 (0.00002) | 1.000000 (0.00002) | 1.000000 (0.00007) | 1.0e-12 | PASS |
| `U1_ch8` | `init_N32` | `ideal` | 1.000000 (0.00001) | 1.000000 (0.00002) | 1.000000 (0.00002) | 9.9e-13 | PASS |
| `U1_ch8` | `init_N32` | `finite_beta_prod` | 1.000000 (0.00025) | 1.000000 (0.00078) | 1.000000 (0.00051) | 5.0e-07 | PASS |
| `U1_ch8` | `adapted_E_plus_wit_s361` | `finite_beta_prod` | 1.000000 (0.00047) | 1.000000 (0.00077) | 1.000000 (0.00047) | 5.0e-07 | PASS |
| `U1_ch8` | `adapted_E_plus_wit_s361` | `ideal` | 1.000000 (0.00003) | 1.000000 (0.00002) | 1.000000 (0.00002) | 1.0e-12 | PASS |
| `U1_ch8` | `adapted_E_minus_wit_s361` | `finite_beta_prod` | 1.000000 (0.00041) | 0.999999 (0.00117) | 1.000000 (0.00063) | 5.0e-07 | PASS |
| `U1_ch8` | `adapted_E_minus_wit_s361` | `ideal` | 1.000000 (0.00002) | 1.000000 (0.00002) | 1.000000 (0.00001) | 1.0e-12 | PASS |
| `SU4_ch2` | `init_N32` | `ideal` | 1.000000 (0.00002) | 1.000000 (0.00001) | 1.000000 (0.00001) | 9.9e-13 | PASS |
| `SU4_ch2` | `init_N32` | `finite_beta_prod` | 1.000000 (0.00031) | 1.000000 (0.00042) | 1.000000 (0.00040) | 4.9e-07 | PASS |
| `SU4_ch2` | `adapted_E_plus_wit_s361` | `finite_beta_prod` | 1.000000 (0.00016) | 1.000000 (0.00050) | 1.000000 (0.00075) | 5.0e-07 | PASS |
| `SU4_ch2` | `adapted_E_plus_wit_s361` | `ideal` | 1.000000 (0.00001) | 1.000000 (0.00002) | 1.000000 (0.00003) | 1.0e-12 | PASS |
| `SU4_ch2` | `adapted_E_minus_wit_s361` | `finite_beta_prod` | 1.000000 (0.00044) | 0.999999 (0.00176) | 0.999999 (0.00142) | 5.0e-07 | PASS |
| `SU4_ch2` | `adapted_E_minus_wit_s361` | `ideal` | 1.000000 (0.00003) | 1.000000 (0.00010) | 1.000000 (0.00009) | 1.0e-12 | PASS |
| `SO4_ch4` | `init_N32` | `ideal` | 1.000000 (0.00001) | 1.000000 (0.00002) | 1.000000 (0.00001) | 1.0e-12 | PASS |
| `SO4_ch4` | `init_N32` | `finite_beta_prod` | 1.000000 (0.00016) | 1.000000 (0.00074) | 1.000000 (0.00022) | 5.0e-07 | PASS |
| `SO4_ch4` | `adapted_E_plus_wit_s361` | `finite_beta_prod` | 1.000000 (0.00027) | 1.000000 (0.00099) | 1.000000 (0.00075) | 5.0e-07 | PASS |
| `SO4_ch4` | `adapted_E_plus_wit_s361` | `ideal` | 1.000000 (0.00001) | 1.000000 (0.00002) | 1.000000 (0.00001) | 1.0e-12 | PASS |
| `SO4_ch4` | `adapted_E_minus_wit_s361` | `finite_beta_prod` | 1.000000 (0.00026) | 1.000000 (0.00062) | 1.000000 (0.00093) | 5.0e-07 | PASS |
| `SO4_ch4` | `adapted_E_minus_wit_s361` | `ideal` | 1.000000 (0.00001) | 1.000000 (0.00001) | 1.000000 (0.00003) | 1.0e-12 | PASS |
| `SU2_ch4` | `init_N32` | `ideal` | 1.000000 (0.00002) | 1.000000 (0.00001) | 1.000000 (0.00001) | 9.8e-13 | PASS |
| `SU2_ch4` | `init_N32` | `finite_beta_prod` | 1.000000 (0.00035) | 1.000000 (0.00034) | 1.000000 (0.00042) | 4.9e-07 | PASS |
| `SU2_ch4` | `adapted_E_plus_wit_s361` | `finite_beta_prod` | 1.000000 (0.00044) | 1.000000 (0.00071) | 1.000000 (0.00078) | 5.0e-07 | PASS |
| `SU2_ch4` | `adapted_E_plus_wit_s361` | `ideal` | 1.000000 (0.00003) | 1.000000 (0.00002) | 1.000000 (0.00003) | 1.0e-12 | PASS |
| `SU2_ch4` | `adapted_E_minus_wit_s361` | `finite_beta_prod` | 1.000000 (0.00052) | 0.999999 (0.00162) | 1.000000 (0.00059) | 5.0e-07 | PASS |
| `SU2_ch4` | `adapted_E_minus_wit_s361` | `ideal` | 1.000000 (0.00004) | 1.000000 (0.00005) | 1.000000 (0.00003) | 1.0e-12 | PASS |

### 8B. Cap-Hit & Evaluation-Residual Breakdown by `Arm x Group x Stratum` (`0/450` Unconverged Eval Episodes)

*Metric note:* `Cap Hits / 100 Sweeps` = `100 * (free_cap_hits + nudge_cap_hits) / total_sweeps`. Per-arm totals: `Sp2_ch2` = `0.000`, `SO5_ch2` = `0.000`, `SO4_ch4` = `0.000`, `SU4_ch2` = `0.000`, `SU2_ch4` = `0.000`, `U1_ch8` = `0.000`. Converged evaluation residuals (`< 1e-6`) are formatted as `<1e-6`.

| Arm | Group | Stratum | Sweeps | Free Cap Hits | Nudge Cap Hits | Cap Hits / 100 Sweeps | Max Free/Nudge Res | Unconv Eval (`>=1e-6`) | Max Eval Res |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| `Sp2_ch2` | `E_plus` | `witnessed` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <1e-6 |
| `Sp2_ch2` | `E_plus` | `1-orient` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <1e-6 |
| `Sp2_ch2` | `E_minus` | `witnessed` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <1e-6 |
| `Sp2_ch2` | `E_minus` | `1-orient` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <1e-6 |
| `Sp2_ch2` | `random_32` | `random_32` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <1e-6 |
| `SO5_ch2` | `E_plus` | `witnessed` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <1e-6 |
| `SO5_ch2` | `E_plus` | `1-orient` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <1e-6 |
| `SO5_ch2` | `E_minus` | `witnessed` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <1e-6 |
| `SO5_ch2` | `E_minus` | `1-orient` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <1e-6 |
| `SO5_ch2` | `random_32` | `random_32` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <1e-6 |
| `SO4_ch4` | `E_plus` | `witnessed` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <1e-6 |
| `SO4_ch4` | `E_plus` | `1-orient` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <1e-6 |
| `SO4_ch4` | `E_minus` | `witnessed` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <1e-6 |
| `SO4_ch4` | `E_minus` | `1-orient` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <1e-6 |
| `SO4_ch4` | `random_32` | `random_32` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <1e-6 |
| `SU4_ch2` | `E_plus` | `witnessed` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <1e-6 |
| `SU4_ch2` | `E_plus` | `1-orient` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <1e-6 |
| `SU4_ch2` | `E_minus` | `witnessed` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <1e-6 |
| `SU4_ch2` | `E_minus` | `1-orient` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <1e-6 |
| `SU4_ch2` | `random_32` | `random_32` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <1e-6 |
| `SU2_ch4` | `E_plus` | `witnessed` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <1e-6 |
| `SU2_ch4` | `E_plus` | `1-orient` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <1e-6 |
| `SU2_ch4` | `E_minus` | `witnessed` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <1e-6 |
| `SU2_ch4` | `E_minus` | `1-orient` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <1e-6 |
| `SU2_ch4` | `random_32` | `random_32` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <1e-6 |
| `U1_ch8` | `E_plus` | `witnessed` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <1e-6 |
| `U1_ch8` | `E_plus` | `1-orient` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <1e-6 |
| `U1_ch8` | `E_minus` | `witnessed` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <1e-6 |
| `U1_ch8` | `E_minus` | `1-orient` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <1e-6 |
| `U1_ch8` | `random_32` | `random_32` | 9000 | 0 | 0 | 0.000 | 5.0e-07 | 0/15 | <1e-6 |

## 9. Preregistration Lock & External `shasum -a 256` Provenance Digests

- **Preregistration locked at (UTC):** `2026-11-26T17:10:25Z` (`1s` before fresh run start)
- **Fresh cohort started (UTC):** `2026-11-26T17:10:26Z` | **Finished (UTC):** `2026-11-26T19:09:43Z` (`7157.5s`)
- **Environment:** Python `3.11.2`, NumPy `2.3.5`, SciPy `1.17.0`, Numba `0.64.0`

```text
b01cda0281d9958d16b50acdf90b6a091588812941a9a10246fa32bda49445a4  es32_group_tasks.py
46e9a8fa119b6331969a12ff124cdf17b110e7e4d9727326f18567fbabfbce22  ep_es32_engine.py
a76b5a2c5d906a685cf89d785bb33f37bd38e90a01e6927148d81aa51a2ff4db  dev_sweep_es32.py
e97381b18e11c680edbe8cb891a4334ed1298ce7deb6643f720b36ebfab89def  run_es32_falsifier.py
94704c11714aff015ee63d7a7c6b3336a76b1054e3e3276d7694e35f70d9c2cf  dev_sweep_es32.json
8b1ae54907c9c4b2d772b7b93085d458ff20fe063dec8e0844f4ec1ffdc1be18  PREREG_LOCK.json
2eab11ecf38e64c6ad8891b3bb02a54a793bb851807f3b30ed10690ce181eada  results_es32.json
f49a5281ae964f74513291c4a918071b4694d6cc1abd4e6581d67ac616a7501a  audit_extract.json
653374afe462385c403fda0c1231d8ff7e4ddf8fcd8558f14ffc39b71ba49552  generate_report.py
```
