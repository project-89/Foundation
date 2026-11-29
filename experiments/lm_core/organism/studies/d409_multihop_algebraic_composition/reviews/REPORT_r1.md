# Wave 6 Track 6A (`d409_multihop_algebraic_composition`): Zero-Shot Multi-Hop Algebraic Composition & Internal Counterfactual Planning in Coupled-Oscillator Lie-Group Transport Systems

> **Provenance & Scope:** Classical coupled-oscillator Lie-group transport systems on matched state width `D_T2 = 16` (`SU2_ch4`, `SO3pad1_ch4`, `SO4_ch4` on `4 × ℝ^4`; `Sp2_ch2` on `2 × ℍ^2 = ℝ^8`), adapted **strictly on held-in 1-hop (`L = 2`) Cayley-table pairs** across `600` full-batch local Equilibrium Propagation (EP) sweeps — with **ZERO** adaptation exposure to length `≥ 3` words or planning queries, and **ZERO** multi-hop or planning tuning during dev calibration (`dev seeds 101–102` selected strictly by 1-hop held-out accuracy). Executed on strictly `1` single-threaded CPU process (`sys.flags.optimize = 0`; `PREREG_LOCK.json` created `1s` before fresh start, verified bit-for-bit at start and end; `195` fresh episodes in `4293.1s`). All tables, CIs, exact tie-perm p-values (decimal rounding to 12 places), Holm/BH/BY adjustments, LOO checks, and SHA-256 digests are computed programmatically from the locked artifacts and `results_d409.json`.

## Executive Summary of All Four Pre-Registered Primary Tests (`M1–M4`, `n = 15` Fresh Seeds `501–515`, Holm `m = 4`)

- **Overall Pre-Registered Holm Count (`α = 0.05`, two-sided, positive direction):** `4/4` primary hypotheses reject.
- **M1 (`REJECT (Holm alpha=0.05)`):** Zero-shot multi-hop covering crossover (`L ∈ {3,4,6,8}`): `(SU2 - SO3pad1)_{2T} - (SU2 - SO3pad1)_{S_4}` -> `mean = +0.5591 +/- 0.2747`, `t95 [0.4070, 0.7112]`, `boot95 [0.4238, 0.6849]`, signs `14/1/0`, exact tie-perm `p = 0.00012207`, **Holm `p = 0.000244141`**, worst LOO `p = 0.000244141`.
- **M2 (`REJECT (Holm alpha=0.05)`):** Zero-shot multi-hop Frobenius–Schur crossover (`L ∈ {3,4,6,8}`): `(Sp2 - SO4)_{E_-} - (Sp2 - SO4)_{E_+}` -> `mean = +1.0976 +/- 0.1933`, `t95 [0.9905, 1.2047]`, `boot95 [1.0097, 1.1980]`, signs `15/0/0`, exact tie-perm `p = 6.10352e-05`, **Holm `p = 0.000244141`**, worst LOO `p = 0.00012207`.
- **M3 (`REJECT (Holm alpha=0.05)`):** Algebraic-structure falsifier (`L ∈ {3,4,6,8}`): `0.5*(2T + S_4) - quasigroup_24` on `SO4_ch4` -> `mean = +0.8053 +/- 0.1205`, `t95 [0.7386, 0.8720]`, `boot95 [0.7456, 0.8621]`, signs `15/0/0`, exact tie-perm `p = 6.10352e-05`, **Holm `p = 0.000244141`**, worst LOO `p = 0.00012207`.
- **M4 (`REJECT (Holm alpha=0.05)`):** Zero-shot internal counterfactual planning crossover (`d ∈ {2,3,4}`, depth-agnostic `l=1..5`): `(SU2 - SO3pad1)_{2T} - (SU2 - SO3pad1)_{S_4}` -> `mean = +0.6252 +/- 0.3165`, `t95 [0.4499, 0.8005]`, `boot95 [0.4644, 0.7719]`, signs `15/0/0`, exact tie-perm `p = 6.10352e-05`, **Holm `p = 0.000244141`**, worst LOO `p = 0.00012207`.

### Methodological & Physical Scope Notes

1. **Physical silent multi-hop chaining & gauge-return connection:** During 1-hop EP adaptation, all symbols `0..N-1` (including the identity `e = 0`) are initialized Haar-randomly and adapted anonymously. Because the 1-hop energy functional is exactly invariant under the gauge transformation `(U_c, M_c, W_c) ↦ (Q_c U_c, P_c M_c Q_c^T, W_c P_c^T)`, the adapted post-transport oscillator register `b` and pre-transport register `a` differ by a fixed orthogonal gauge connection `G_c = M_c(e) = P_c Q_c^T`. Every intermediate hop `k = 1, ..., L-2` settles the coupled-oscillator energy physically with the readout mouth disconnected (`o ≡ 0`, silent internal transport), normalizes `b_c` onto `S^{d_ch - 1}`, and returns to the `a`-frame via the single fixed orthogonal matrix `M_c(e)^T` (where `e = 0` is verified uniquely identifiable from held-in 1-hop pairs alone on 100% of splits). The readout coupling `W` and mouth oscillators `o` are connected **only** at the final hop `L` — zero intermediate symbol decoding, zero lookup tables, and zero codebook attraction.
2. **Matched state width vs. effective `h`-modulated width (`M1`/`M4`):** `SU2_ch4` and `SO3pad1_ch4` match on state width (`D_T2 = 16`), readout `W` (`384`), Lie dimension (`12`), rank (`4`), and total parameter count (`960`). Because `diag(R, 1)` leaves the 4th coordinate of each channel unmodulated by `h`, `SO(3)` transports 3 of 4 coordinates per channel (effective `h`-modulated width `12` vs. `16`, unavoidable since every faithful 4D real representation of `SO(3)` splits as `3 ⊕ 1`).
3. **Dev calibration interiority & dependence notes:** Exhaustive 2-seed (`101–102`) dev calibration evaluated all `6` interior-bracketed EP configs strictly on 1-hop held-out accuracy (`0/5` arms on a grid edge). `M1–M4` share seeds/splits across Order-24 tasks (four distinct hypotheses; Holm remains valid under arbitrary dependence). Secondary contrasts include algebraic dependencies, so §5 reports both `q_BH` and arbitrary-dependence Benjamini–Yekutieli `q_BY`; percentile `boot95` CIs at `n = 15` are slightly anti-conservative relative to `t95`.
4. **Gradcheck, convergence, & integrity:** `38/38` EP finite-difference gradchecks pass (covering init, non-stationary mid-adaptation `sweep 100`, and final `sweep 600`; non-stationary blocks achieve `min_cos = 0.999968`, `max_rel = 0.00819`; `0` checkpoints had stationary-zero blocks logged with explicit `ep_norm`/`fd_norm`). Total relaxation cap hits across all `195` fresh episodes: `free = 0`, `nudge = 0`; max eval residual = `5.00e-07`; max orthogonality error = `2.22e-15`, max det error = `3.33e-15`.

## 1. Pre-Registered Primary Holm-Bonferroni Family (`M1–M4`, `n = 15` Fresh Seeds `501–515`)

| ID | Contrast | Mean +/- SD | `t95` CI | Paired `boot95` CI | Median `[IQR]` | Signs (`+/-/0`) | Exact Tie-Perm `p` | Holm `p` | Reject `0.05` |
|---|---|---:|---|---|---|---|---:|---:|---|
| **M1** | Zero-shot multi-hop covering crossover (`L ∈ {3,4,6,8}`): `(SU2 - SO3pad1)_{2T} - (SU2 - SO3pad1)_{S_4}` | +0.5591 +/- 0.2747 | [0.4070, 0.7112] | [0.4238, 0.6849] | +0.5445 [0.3762, 0.8030] | 14/1/0 | 4/32768 (0.00012207) | 0.000244141 | YES |
| **M2** | Zero-shot multi-hop Frobenius–Schur crossover (`L ∈ {3,4,6,8}`): `(Sp2 - SO4)_{E_-} - (Sp2 - SO4)_{E_+}` | +1.0976 +/- 0.1933 | [0.9905, 1.2047] | [1.0097, 1.1980] | +1.0185 [0.9435, 1.2115] | 15/0/0 | 2/32768 (6.10352e-05) | 0.000244141 | YES |
| **M3** | Algebraic-structure falsifier (`L ∈ {3,4,6,8}`): `0.5*(2T + S_4) - quasigroup_24` on `SO4_ch4` | +0.8053 +/- 0.1205 | [0.7386, 0.8720] | [0.7456, 0.8621] | +0.8430 [0.6881, 0.9113] | 15/0/0 | 2/32768 (6.10352e-05) | 0.000244141 | YES |
| **M4** | Zero-shot internal counterfactual planning crossover (`d ∈ {2,3,4}`, depth-agnostic `l=1..5`): `(SU2 - SO3pad1)_{2T} - (SU2 - SO3pad1)_{S_4}` | +0.6252 +/- 0.3165 | [0.4499, 0.8005] | [0.4644, 0.7719] | +0.6974 [0.4492, 0.8227] | 15/0/0 | 2/32768 (6.10352e-05) | 0.000244141 | YES |

### 1B. Sensitivity & Leave-One-Seed-Out (LOO) Robustness (`M1–M4`)

| ID | Exact Tie-Perm `p` (decimal-12) | SciPy Exact Wilcoxon `p` | Sign-Test `p` | Pratt Wilcoxon `p` (Method) | Paired-`t` `p` | Worst LOO `p` (Dropped Seed) |
|---|---:|---:|---:|---:|---:|---|
| **M1** | 0.00012207 | 0.00012207 | 0.000976562 | 0.00012207 (exact) | 1.62228e-06 | 0.000244141 (`any of 14 seeds (501..)`) |
| **M2** | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 (exact) | 2.96742e-12 | 0.00012207 (`any of all 15 seeds`) |
| **M3** | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 (exact) | 3.1786e-13 | 0.00012207 (`any of all 15 seeds`) |
| **M4** | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 (exact) | 2.2972e-06 | 0.00012207 (`any of all 15 seeds`) |

## 2. Zero-Shot Multi-Hop Accuracy Curves (`L = 2 (ho), 3, 4, 6, 8`), Central-Sign Resolution, & State Drift

| Task | Arm | 1-Hop Train | `L=2` (HO) | `L=3` | `L=4` | `L=6` | `L=8` | Mean `L=3..8` `[t95]` | `mh` `sgc` | `mh` `zpr` | `mh` Coset | `L=8` Drift `best_ch` (`L2`) |
|---|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|
| `2T` | `SU2_ch4` | 0.995 | 0.871 | 0.569 | 0.437 | 0.333 | 0.311 | 0.413 [0.339, 0.486] | 0.976 | 0.005 | 0.418 | 0.242 |
| `2T` | `SO3pad1_ch4` | 0.947 | 0.747 | 0.641 | 0.524 | 0.461 | 0.467 | 0.523 [0.475, 0.572] | 0.565 | 0.405 | 0.929 | 0.217 |
| `2T` | `SO4_ch4` | 0.993 | 0.923 | 0.907 | 0.872 | 0.839 | 0.815 | 0.858 [0.742, 0.975] | 0.891 | 0.096 | 0.954 | 0.240 |
| `S_4` | `SU2_ch4` | 0.901 | 0.403 | 0.131 | 0.055 | 0.043 | 0.050 | 0.070 [0.060, 0.079] | n/a | n/a | n/a | 1.329 |
| `S_4` | `SO3pad1_ch4` | 0.989 | 0.931 | 0.851 | 0.774 | 0.689 | 0.645 | 0.740 [0.620, 0.859] | n/a | n/a | n/a | 0.196 |
| `S_4` | `SO4_ch4` | 0.999 | 0.962 | 0.930 | 0.881 | 0.828 | 0.781 | 0.855 [0.759, 0.951] | n/a | n/a | n/a | 0.218 |
| `quasigroup_24` | `SU2_ch4` | 0.786 | 0.046 | 0.053 | 0.041 | 0.044 | 0.040 | 0.044 [0.042, 0.047] | n/a | n/a | n/a | 1.339 |
| `quasigroup_24` | `SO3pad1_ch4` | 0.744 | 0.042 | 0.056 | 0.040 | 0.041 | 0.041 | 0.045 [0.042, 0.047] | n/a | n/a | n/a | 1.066 |
| `quasigroup_24` | `SO4_ch4` | 0.902 | 0.053 | 0.069 | 0.045 | 0.046 | 0.045 | 0.051 [0.049, 0.054] | n/a | n/a | n/a | 1.237 |
| `E_minus` | `Sp2_ch2` | 1.000 | 0.999 | 0.986 | 0.976 | 0.976 | 0.974 | 0.978 [0.931, 1.000]* | 1.000 | 0.000 | 0.978 | 0.099 |
| `E_minus` | `SO4_ch4` | 0.925 | 0.693 | 0.581 | 0.503 | 0.464 | 0.436 | 0.496 [0.471, 0.521] | 0.534 | 0.433 | 0.929 | 0.226 |
| `E_plus` | `Sp2_ch2` | 0.900 | 0.578 | 0.227 | 0.094 | 0.047 | 0.049 | 0.104 [0.075, 0.134] | 0.602 | 0.051 | 0.156 | 1.372 |
| `E_plus` | `SO4_ch4` | 0.980 | 0.919 | 0.800 | 0.734 | 0.682 | 0.664 | 0.720 [0.610, 0.830] | 0.744 | 0.252 | 0.972 | 0.199 |

*Note:* `*` indicates the symmetric Student-`t` 95% CI upper/lower bound exceeded `[0, 1]` and is displayed clamped to `[0, 1]` (exact unclamped CIs in `audit_extract.json`).

## 3. Causal Internal-State Mediation Controls (`L ∈ {4, 6, 8}`) & Chaining-Mode Diagnostics

| Task | Arm | Intact Silent (`L=4..8`) | Mid-Scramble (`L=4..8`) | Scramble Drop (`Δ`) | Mid-Zero (`L=4..8`) | Raw No-Gauge (`L=3..8`) | `o`-Live Cont. (`L=3..8`) | Discrete Re-Encode (`L=3..8`) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `2T` | `SU2_ch4` | 0.360 | 0.041 | +0.320 | 0.043 | 0.061 | 0.410 | 0.810 |
| `2T` | `SO3pad1_ch4` | 0.484 | 0.042 | +0.442 | 0.043 | 0.041 | 0.490 | 0.685 |
| `2T` | `SO4_ch4` | 0.842 | 0.041 | +0.801 | 0.043 | 0.038 | 0.813 | 0.909 |
| `S_4` | `SU2_ch4` | 0.049 | 0.043 | +0.006 | 0.042 | 0.038 | 0.070 | 0.324 |
| `S_4` | `SO3pad1_ch4` | 0.702 | 0.042 | +0.661 | 0.042 | 0.068 | 0.669 | 0.908 |
| `S_4` | `SO4_ch4` | 0.830 | 0.041 | +0.789 | 0.042 | 0.047 | 0.805 | 0.944 |
| `quasigroup_24` | `SU2_ch4` | 0.042 | 0.042 | -0.001 | 0.042 | 0.041 | 0.044 | 0.131 |
| `quasigroup_24` | `SO3pad1_ch4` | 0.041 | 0.043 | -0.002 | 0.042 | 0.043 | 0.045 | 0.120 |
| `quasigroup_24` | `SO4_ch4` | 0.045 | 0.039 | +0.006 | 0.042 | 0.040 | 0.052 | 0.178 |
| `E_minus` | `Sp2_ch2` | 0.976 | 0.030 | +0.945 | 0.031 | 0.068 | 0.976 | 0.999 |
| `E_minus` | `SO4_ch4` | 0.468 | 0.032 | +0.436 | 0.031 | 0.055 | 0.480 | 0.650 |
| `E_plus` | `Sp2_ch2` | 0.064 | 0.033 | +0.030 | 0.030 | 0.031 | 0.106 | 0.459 |
| `E_plus` | `SO4_ch4` | 0.693 | 0.030 | +0.663 | 0.030 | 0.057 | 0.690 | 0.875 |

## 4. Zero-Shot Internal Counterfactual Multi-Hop Planning (`M4`, External World OFF)

**Cayley-graph specifications:** `2T` uses generators `[16, 17]` (diameter `5`, `456` queries across `d ∈ {2,3,4}`, `62` depth-agnostic plans `l=1..5`, exact chance macro = `0.0454`, micro = `0.0390`, fixed-depth chance macro = `0.1481`). `S_4` uses generators `[3, 9]` (diameter `5`, `456` queries across `d ∈ {2,3,4}`, `62` depth-agnostic plans `l=1..5`, exact chance macro = `0.0430`, micro = `0.0390`, fixed-depth chance macro = `0.1458`).

| Group | Arm | DA Plan `d=2` | DA Plan `d=3` | DA Plan `d=4` | DA Macro `[t95]` | DA Mid-Scramble | Scramble Drop | DA `z`-Partner | Fixed-Depth Macro |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|
| `2T` | `SU2_ch4` | 0.667 | 0.379 | 0.389 | 0.478 [0.369, 0.588] | 0.025 | +0.453 | 0.004 | 0.540 |
| `2T` | `SO3pad1_ch4` | 0.787 | 0.481 | 0.476 | 0.581 [0.500, 0.663] | 0.017 | +0.564 | 0.354 | 0.907 |
| `2T` | `SO4_ch4` | 0.947 | 0.854 | 0.848 | 0.883 [0.773, 0.992] | 0.006 | +0.876 | 0.106 | 0.973 |
| `S_4` | `SU2_ch4` | 0.110 | 0.056 | 0.039 | 0.069 [0.054, 0.083] | 0.038 | +0.030 | n/a | 0.228 |
| `S_4` | `SO3pad1_ch4` | 0.873 | 0.789 | 0.728 | 0.797 [0.666, 0.928] | 0.009 | +0.787 | n/a | 0.864 |
| `S_4` | `SO4_ch4` | 0.949 | 0.895 | 0.849 | 0.897 [0.819, 0.976] | 0.004 | +0.893 | n/a | 0.925 |

## 5. Pre-Specified Secondary Contrasts (`q_BH` and Arbitrary-Dependence `q_BY`)

| Secondary Contrast (Locked Key) | Mean +/- SD | `t95` CI | Paired `boot95` CI | Signs (`+/-/0`) | Exact Tie-Perm `p` | BH-FDR `q_BH` | BY-FDR `q_BY` |
|---|---:|---|---|---|---:|---:|---:|
| `M1s_2T_SU2_vs_SO3pad1_mh` | -0.1107 +/- 0.1778 | [-0.2092, -0.0123] | [-0.1966, -0.0231] | 5/10/0 | 0.0615845 | 0.0686227 | 0.29189 |
| `M1s_S4_SO3pad1_vs_SU2_mh` | +0.6699 +/- 0.2220 | [0.5469, 0.7928] | [0.5601, 0.7739] | 15/0/0 | 6.10352e-05 | 9.15527e-05 | 0.000389423 |
| `M1s_2T_SU2_vs_SO3pad1_mh_sgc` | +0.4107 +/- 0.1063 | [0.3519, 0.4696] | [0.3512, 0.4490] | 15/0/0 | 6.10352e-05 | 9.15527e-05 | 0.000389423 |
| `M1s_2T_SO3pad1_vs_SU2_mh_zpr` | +0.4004 +/- 0.0870 | [0.3523, 0.4486] | [0.3555, 0.4379] | 15/0/0 | 6.10352e-05 | 9.15527e-05 | 0.000389423 |
| `M1s_2T_SU2_vs_SO3pad1_mh_coset` | -0.5112 +/- 0.2225 | [-0.6344, -0.3880] | [-0.6074, -0.3942] | 1/14/0 | 0.00012207 | 0.000148773 | 0.000632813 |
| `M2s_Eminus_Sp2_vs_SO4_mh` | +0.4820 +/- 0.0973 | [0.4281, 0.5359] | [0.4302, 0.5218] | 15/0/0 | 6.10352e-05 | 9.15527e-05 | 0.000389423 |
| `M2s_Eplus_SO4_vs_Sp2_mh` | +0.6156 +/- 0.2036 | [0.5028, 0.7283] | [0.5199, 0.7200] | 15/0/0 | 6.10352e-05 | 9.15527e-05 | 0.000389423 |
| `M2s_FS_Sp2_vs_SO4_mh_sgc_crossover` | +0.6077 +/- 0.2013 | [0.4962, 0.7191] | [0.5115, 0.7102] | 15/0/0 | 6.10352e-05 | 9.15527e-05 | 0.000389423 |
| `M2s_Eplus_Sp2_1hop_minus_mh_collapse` | +0.4738 +/- 0.1521 | [0.3896, 0.5580] | [0.3954, 0.5438] | 15/0/0 | 6.10352e-05 | 9.15527e-05 | 0.000389423 |
| `M2s_Eminus_Sp2_1hop_minus_mh_drift` | +0.0212 +/- 0.0821 | [-0.0243, 0.0667] | [0.0000, 0.0636] | 1/0/14 | 1 | 1 | 1 |
| `M3s_SU2_2T_minus_Q24_mh` | +0.3684 +/- 0.1320 | [0.2953, 0.4415] | [0.3025, 0.4315] | 15/0/0 | 6.10352e-05 | 9.15527e-05 | 0.000389423 |
| `M3s_SO3pad1_S4_minus_Q24_mh` | +0.6950 +/- 0.2154 | [0.5757, 0.8143] | [0.5898, 0.7958] | 15/0/0 | 6.10352e-05 | 9.15527e-05 | 0.000389423 |
| `M3s_SO4_Q24_mh_minus_chance24` | +0.0096 +/- 0.0050 | [0.0069, 0.0124] | [0.0071, 0.0120] | 14/1/0 | 0.00012207 | 0.000148773 | 0.000632813 |
| `C_ScrambleDrop_2T_SU2` | +0.3199 +/- 0.1301 | [0.2478, 0.3919] | [0.2556, 0.3827] | 15/0/0 | 6.10352e-05 | 9.15527e-05 | 0.000389423 |
| `C_ScrambleDrop_S4_SO3pad1` | +0.6607 +/- 0.2419 | [0.5267, 0.7946] | [0.5426, 0.7744] | 15/0/0 | 6.10352e-05 | 9.15527e-05 | 0.000389423 |
| `C_ScrambleDrop_2T_SO4` | +0.8012 +/- 0.2289 | [0.6745, 0.9280] | [0.6810, 0.9037] | 15/0/0 | 6.10352e-05 | 9.15527e-05 | 0.000389423 |
| `C_ScrambleDrop_S4_SO4` | +0.7893 +/- 0.1994 | [0.6789, 0.8998] | [0.6898, 0.8798] | 15/0/0 | 6.10352e-05 | 9.15527e-05 | 0.000389423 |
| `C_ScrambleDrop_Eminus_Sp2` | +0.9454 +/- 0.0929 | [0.8940, 0.9969] | [0.8967, 0.9713] | 15/0/0 | 6.10352e-05 | 9.15527e-05 | 0.000389423 |
| `C_ScrambleDrop_Eplus_SO4` | +0.6631 +/- 0.2141 | [0.5445, 0.7817] | [0.5618, 0.7713] | 15/0/0 | 6.10352e-05 | 9.15527e-05 | 0.000389423 |
| `C_GaugeReturn_Eminus_Sp2_silent_minus_raw` | +0.9105 +/- 0.0803 | [0.8660, 0.9550] | [0.8667, 0.9386] | 15/0/0 | 6.10352e-05 | 9.15527e-05 | 0.000389423 |
| `C_GaugeReturn_S4_SO3pad1_silent_minus_raw` | +0.6716 +/- 0.2109 | [0.5548, 0.7884] | [0.5679, 0.7696] | 15/0/0 | 6.10352e-05 | 9.15527e-05 | 0.000389423 |
| `C_Silent_minus_Discrete_Eminus_Sp2` | -0.0212 +/- 0.0820 | [-0.0666, 0.0242] | [-0.0635, 0.0000] | 0/1/14 | 1 | 1 | 1 |
| `C_Silent_minus_OLive_Eminus_Sp2` | +0.0023 +/- 0.0089 | [-0.0026, 0.0072] | [0.0000, 0.0069] | 1/0/14 | 1 | 1 | 1 |
| `M4s_2T_SU2_vs_SO3pad1_da_plan` | -0.1030 +/- 0.2724 | [-0.2539, 0.0479] | [-0.2451, 0.0246] | 4/11/0 | 0.0946045 | 0.102488 | 0.435938 |
| `M4s_S4_SO3pad1_vs_SU2_da_plan` | +0.7282 +/- 0.2407 | [0.5949, 0.8615] | [0.6051, 0.8364] | 15/0/0 | 6.10352e-05 | 9.15527e-05 | 0.000389423 |
| `M4s_2T_SO3pad1_vs_SU2_da_plan_zpr` | +0.3499 +/- 0.1472 | [0.2684, 0.4315] | [0.2764, 0.4208] | 15/0/0 | 6.10352e-05 | 9.15527e-05 | 0.000389423 |
| `M4s_FixedDepth_SU2_vs_SO3pad1_2T_vs_S4` | +0.2686 +/- 0.2742 | [0.1167, 0.4204] | [0.1292, 0.3954] | 14/1/0 | 0.00335693 | 0.0038506 | 0.0163787 |
| `M4s_PlanScrambleDrop_2T_SU2` | +0.4531 +/- 0.2055 | [0.3393, 0.5669] | [0.3494, 0.5495] | 14/1/0 | 0.00012207 | 0.000148773 | 0.000632813 |
| `M4s_PlanScrambleDrop_S4_SO3pad1` | +0.7874 +/- 0.2516 | [0.6481, 0.9267] | [0.6577, 0.8996] | 15/0/0 | 6.10352e-05 | 9.15527e-05 | 0.000389423 |
| `M4s_SO4_2T_da_plan_minus_chance` | +0.8372 +/- 0.1984 | [0.7273, 0.9471] | [0.7338, 0.9253] | 15/0/0 | 6.10352e-05 | 9.15527e-05 | 0.000389423 |
| `M4s_SO4_S4_da_plan_minus_chance` | +0.8543 +/- 0.1415 | [0.7760, 0.9327] | [0.7823, 0.9172] | 15/0/0 | 6.10352e-05 | 9.15527e-05 | 0.000389423 |
| `M1s_L3_crossover` | +0.6476 +/- 0.2716 | [0.4972, 0.7980] | [0.5120, 0.7711] | 14/1/0 | 0.00012207 | 0.000148773 | 0.000632813 |
| `M2s_L3_crossover` | +0.9780 +/- 0.1774 | [0.8797, 1.0763] | [0.8972, 1.0696] | 15/0/0 | 6.10352e-05 | 9.15527e-05 | 0.000389423 |
| `M1s_L4_crossover` | +0.6319 +/- 0.2777 | [0.4781, 0.7857] | [0.4927, 0.7581] | 14/1/0 | 0.00012207 | 0.000148773 | 0.000632813 |
| `M2s_L4_crossover` | +1.1132 +/- 0.1930 | [1.0063, 1.2201] | [1.0261, 1.2137] | 15/0/0 | 6.10352e-05 | 9.15527e-05 | 0.000389423 |
| `M1s_L6_crossover` | +0.5181 +/- 0.3043 | [0.3496, 0.6867] | [0.3693, 0.6587] | 14/1/0 | 0.00012207 | 0.000148773 | 0.000632813 |
| `M2s_L6_crossover` | +1.1460 +/- 0.2155 | [1.0266, 1.2654] | [1.0461, 1.2565] | 15/0/0 | 6.10352e-05 | 9.15527e-05 | 0.000389423 |
| `M1s_L8_crossover` | +0.4389 +/- 0.2922 | [0.2771, 0.6007] | [0.2976, 0.5741] | 14/1/0 | 0.000183105 | 0.000216397 | 0.000920456 |
| `M2s_L8_crossover` | +1.1532 +/- 0.2089 | [1.0375, 1.2689] | [1.0547, 1.2604] | 15/0/0 | 6.10352e-05 | 9.15527e-05 | 0.000389423 |

## 6. Homomorphism Structure, Channel Purity, & Algebraic Baselines

| Group | Arm | Mean `opt_res` (Best Ch) | Mean `opt_res` (All Ch) | Mean Hom. Channels (`<0.25`) | Faithful-Lift Seeds | Quotient-Hom Seeds | Best-Ch `Tr(R_hat(z))/d` |
|---|---|---:|---:|---:|---|---|---:|
| `2T` | `SU2_ch4` | 0.1176 | 0.6652 | 0.93/4 | 14/15 | 0/15 | -0.869 |
| `2T` | `SO3pad1_ch4` | 0.0681 | 0.3834 | 2.00/4 | 0/15† | 15/15 | +0.997 |
| `2T` | `SO4_ch4` | 0.1255 | 0.3060 | 2.07/4 | 11/15 | 10/15 | -0.081 |
| `S_4` | `SU2_ch4` | 0.9022 | 0.9428 | 0.00/4 | 0/15† | 0/15 | n/a |
| `S_4` | `SO3pad1_ch4` | 0.0801 | 0.3548 | 2.00/4 | 14/15 | 8/15 | n/a |
| `S_4` | `SO4_ch4` | 0.1405 | 0.3544 | 1.67/4 | 12/15 | 1/15 | n/a |
| `E_minus` | `Sp2_ch2` | 0.0486 | 0.0780 | 1.93/2 | 15/15 | 0/15 | -0.999 |
| `E_minus` | `SO4_ch4` | 0.1299 | 0.4892 | 1.27/4 | 0/15† | 13/15 | +0.986 |
| `E_plus` | `Sp2_ch2` | 0.8951 | 0.9162 | 0.00/2 | 0/15† | 0/15 | -0.404 |
| `E_plus` | `SO4_ch4` | 0.1195 | 0.4140 | 1.67/4 | 6/15 | 11/15 | +0.453 |

*Note:* `†` marks cells where an exact faithful Lie-group homomorphism is mathematically impossible (`2T ⊄ SO(3)`, `S_4 ⊄ SU(2)`, `E_+ ⊄ Sp(2)`, `E_- ⊄ SO(4)`).

### 6B. Weak Naked-Singles Latin Reference Baselines & Algebraic Certificates (`n = 15` Fresh Splits)

| Task | Order `N` | Unique Masks | Forced-Cell Acc | Uniform-Cand Latin Acc | Uniform Chance `1/N` | Table SHA-256 (prefix) |
|---|---:|---|---:|---:|---:|---|
| `2T` | 24 | 15/15 | 0.0228 | 0.3254 | 0.0417 | `42465c788b5389d3...` |
| `S_4` | 24 | 15/15 | 0.0349 | 0.3379 | 0.0417 | `bcd31f5e5a403ea2...` |
| `quasigroup_24` | 24 | 15/15 | 0.0321 | 0.3389 | 0.0417 | `480f5f99d4fda479...` |
| `E_plus` | 32 | 15/15 | 0.0019 | 0.2351 | 0.0312 | `72a82504a3fcb79a...` |
| `E_minus` | 32 | 15/15 | 0.0038 | 0.2367 | 0.0312 | `2acfa81e03c1acb8...` |

**`quasigroup_24` non-group certificate:** Normalized order-24 Latin loop (`nonid_assoc = 590/12167 = 4.85%`, non-associativity proves non-isotopy to every group of order 24 by Albert's theorem; redundant Brandt/Frolov quadrangle criterion fails on `243628/256036 = 95.15%` of `r1=0` quadrangles; `118` intercalates).

## 7. Dev Calibration (`101–102`), Interiority, Dev-to-Fresh Comparison, & Parameter Matching

| Suite | Arm | Selected Cfg | `(lr_W, lr_op, wd_W)` | Interior? | Dev 1-Hop HO | Fresh 1-Hop HO | Δ (Fresh − Dev) | Total Params (`W` + Ops) |
|---|---|---:|---|---|---:|---:|---:|---|
| `oct24_ep` | `SU2_ch4` | cfg 4 | `(0.38, 16.0, 0.018)` | YES | 0.616 | 0.637 | +0.021 | 960 (`W=384`, `ops=576`, `D=16`) |
| `oct24_ep` | `SO3pad1_ch4` | cfg 1 | `(0.32, 12.0, 0.014)` | YES | 0.840 | 0.839 | -0.002 | 960 (`W=384`, `ops=576`, `D=16`) |
| `oct24_ep` | `SO4_ch4` | cfg 4 | `(0.38, 16.0, 0.018)` | YES | 0.997 | 0.943 | -0.054 | 1248 (`W=384`, `ops=864`, `D=16`) |
| `es32_ep` | `Sp2_ch2` | cfg 2 | `(0.42, 10.5, 0.011)` | YES | 0.889 | 0.789 | -0.101 | 1600 (`W=512`, `ops=1088`, `D=16`) |
| `es32_ep` | `SO4_ch4` | cfg 4 | `(0.38, 16.0, 0.018)` | YES | 0.731 | 0.806 | +0.075 | 1664 (`W=512`, `ops=1152`, `D=16`) |

## 8. EP Finite-Difference Gradchecks (Init, Mid-Adaptation `sw100`, & Final `sw600`)

**Pass summary:** `38/38` passed (mixed criterion: `(cos >= 0.9999 and rel_err <= 0.015)` OR `(ep_norm <= 1e-9 and fd_norm <= 1e-9)`).

| Arm | Checkpoint | Regime | `W` cos / rel (`||ep||`, `||fd||`) | `U_tan` cos / rel (`||ep||`, `||fd||`) | `R_tan` cos / rel (`||ep||`, `||fd||`) | Pass |
|---|---|---|---|---|---|---|
| `SU2_ch4` | `init_N24` | `ideal` | 1.000000 / 8.10e-06 (`3.6e-01`, `3.6e-01`) | 1.000000 / 2.63e-05 (`4.2e-02`, `4.2e-02`) | 1.000000 / 2.02e-05 (`3.3e-02`, `3.3e-02`) | PASS |
| `SU2_ch4` | `init_N24` | `finite_beta_prod` | 1.000000 / 1.82e-04 (`3.6e-01`, `3.6e-01`) | 1.000000 / 9.34e-04 (`4.2e-02`, `4.2e-02`) | 1.000000 / 7.14e-04 (`3.3e-02`, `3.3e-02`) | PASS |
| `SO3pad1_ch4` | `init_N24` | `ideal` | 1.000000 / 1.04e-05 (`4.5e-01`, `4.5e-01`) | 1.000000 / 8.23e-06 (`5.0e-02`, `5.0e-02`) | 1.000000 / 1.22e-05 (`3.1e-02`, `3.1e-02`) | PASS |
| `SO3pad1_ch4` | `init_N24` | `finite_beta_prod` | 1.000000 / 2.27e-04 (`4.5e-01`, `4.5e-01`) | 1.000000 / 6.47e-04 (`5.0e-02`, `5.0e-02`) | 1.000000 / 4.81e-04 (`3.1e-02`, `3.1e-02`) | PASS |
| `SO4_ch4` | `init_N24` | `ideal` | 1.000000 / 1.21e-05 (`3.6e-01`, `3.6e-01`) | 1.000000 / 1.00e-05 (`4.0e-02`, `4.0e-02`) | 1.000000 / 1.14e-05 (`1.8e-02`, `1.8e-02`) | PASS |
| `SO4_ch4` | `init_N24` | `finite_beta_prod` | 1.000000 / 3.38e-04 (`3.6e-01`, `3.6e-01`) | 1.000000 / 6.84e-04 (`4.0e-02`, `4.0e-02`) | 1.000000 / 6.83e-04 (`1.8e-02`, `1.8e-02`) | PASS |
| `Sp2_ch2` | `init_N32` | `ideal` | 1.000000 / 2.27e-05 (`3.3e-01`, `3.3e-01`) | 1.000000 / 2.00e-05 (`5.2e-02`, `5.2e-02`) | 1.000000 / 2.50e-05 (`2.6e-02`, `2.6e-02`) | PASS |
| `Sp2_ch2` | `init_N32` | `finite_beta_prod` | 1.000000 / 3.44e-04 (`3.3e-01`, `3.3e-01`) | 1.000000 / 4.45e-04 (`5.2e-02`, `5.2e-02`) | 1.000000 / 3.89e-04 (`2.6e-02`, `2.6e-02`) | PASS |
| `SU2_ch4` | `mid_sw100_2T_s501` | `finite_beta_prod` | 0.999993 / 3.93e-03 (`4.1e-03`, `4.1e-03`) | 0.999997 / 2.62e-03 (`1.1e-03`, `1.1e-03`) | 1.000000 / 7.00e-04 (`3.4e-03`, `3.4e-03`) | PASS |
| `SU2_ch4` | `adapted_sw600_2T_s501` | `finite_beta_prod` | 1.000000 / 6.87e-04 (`4.1e-02`, `4.1e-02`) | 0.999998 / 2.13e-03 (`1.9e-03`, `1.9e-03`) | 0.999999 / 1.52e-03 (`2.1e-03`, `2.1e-03`) | PASS |
| `SU2_ch4` | `adapted_sw600_2T_s501` | `ideal` | 1.000000 / 4.05e-05 (`4.1e-02`, `4.1e-02`) | 1.000000 / 3.13e-05 (`1.9e-03`, `1.9e-03`) | 1.000000 / 7.07e-05 (`2.1e-03`, `2.1e-03`) | PASS |
| `SO3pad1_ch4` | `mid_sw100_2T_s501` | `finite_beta_prod` | 0.999984 / 6.49e-03 (`5.9e-03`, `5.9e-03`) | 0.999998 / 2.08e-03 (`1.1e-03`, `1.1e-03`) | 1.000000 / 4.49e-04 (`2.1e-03`, `2.1e-03`) | PASS |
| `SO3pad1_ch4` | `adapted_sw600_2T_s501` | `finite_beta_prod` | 1.000000 / 7.85e-04 (`3.0e-02`, `3.0e-02`) | 0.999999 / 1.61e-03 (`1.9e-03`, `1.9e-03`) | 0.999999 / 1.95e-03 (`7.1e-04`, `7.1e-04`) | PASS |
| `SO3pad1_ch4` | `adapted_sw600_2T_s501` | `ideal` | 1.000000 / 4.42e-05 (`3.0e-02`, `3.0e-02`) | 1.000000 / 7.55e-05 (`1.9e-03`, `1.9e-03`) | 1.000000 / 6.12e-05 (`7.1e-04`, `7.1e-04`) | PASS |
| `SO4_ch4` | `mid_sw100_2T_s501` | `finite_beta_prod` | 0.999994 / 4.21e-03 (`4.1e-03`, `4.1e-03`) | 0.999999 / 1.38e-03 (`1.5e-03`, `1.5e-03`) | 1.000000 / 7.45e-04 (`1.7e-03`, `1.7e-03`) | PASS |
| `SO4_ch4` | `adapted_sw600_2T_s501` | `finite_beta_prod` | 1.000000 / 5.55e-04 (`6.5e-02`, `6.5e-02`) | 1.000000 / 6.79e-04 (`5.8e-03`, `5.8e-03`) | 0.999999 / 1.21e-03 (`1.2e-03`, `1.2e-03`) | PASS |
| `SO4_ch4` | `adapted_sw600_2T_s501` | `ideal` | 1.000000 / 2.39e-05 (`6.5e-02`, `6.5e-02`) | 1.000000 / 1.99e-05 (`5.8e-03`, `5.8e-03`) | 1.000000 / 5.43e-05 (`1.2e-03`, `1.2e-03`) | PASS |
| `SU2_ch4` | `mid_sw100_S_4_s501` | `finite_beta_prod` | 0.999992 / 6.00e-03 (`5.5e-03`, `5.5e-03`) | 0.999992 / 4.20e-03 (`6.2e-04`, `6.2e-04`) | 1.000000 / 9.44e-04 (`2.6e-03`, `2.6e-03`) | PASS |
| `SU2_ch4` | `adapted_sw600_S_4_s501` | `finite_beta_prod` | 1.000000 / 6.96e-04 (`4.3e-02`, `4.2e-02`) | 0.999998 / 1.80e-03 (`1.8e-03`, `1.8e-03`) | 1.000000 / 8.96e-04 (`3.2e-03`, `3.2e-03`) | PASS |
| `SU2_ch4` | `adapted_sw600_S_4_s501` | `ideal` | 1.000000 / 2.42e-05 (`4.2e-02`, `4.2e-02`) | 1.000000 / 4.30e-05 (`1.8e-03`, `1.8e-03`) | 1.000000 / 2.56e-05 (`3.2e-03`, `3.2e-03`) | PASS |
| `SO3pad1_ch4` | `mid_sw100_S_4_s501` | `finite_beta_prod` | 0.999993 / 4.49e-03 (`8.1e-03`, `8.1e-03`) | 0.999998 / 1.97e-03 (`1.6e-03`, `1.6e-03`) | 1.000000 / 5.09e-04 (`2.0e-03`, `2.0e-03`) | PASS |
| `SO3pad1_ch4` | `adapted_sw600_S_4_s501` | `finite_beta_prod` | 1.000000 / 5.09e-04 (`1.3e-01`, `1.3e-01`) | 0.999999 / 1.69e-03 (`5.7e-03`, `5.7e-03`) | 1.000000 / 8.82e-04 (`3.4e-03`, `3.4e-03`) | PASS |
| `SO3pad1_ch4` | `adapted_sw600_S_4_s501` | `ideal` | 1.000000 / 2.38e-05 (`1.3e-01`, `1.3e-01`) | 1.000000 / 8.50e-05 (`5.7e-03`, `5.7e-03`) | 1.000000 / 5.75e-05 (`3.4e-03`, `3.4e-03`) | PASS |
| `SO4_ch4` | `mid_sw100_S_4_s501` | `finite_beta_prod` | 0.999998 / 2.71e-03 (`6.6e-03`, `6.6e-03`) | 0.999998 / 2.25e-03 (`1.2e-03`, `1.2e-03`) | 1.000000 / 6.31e-04 (`1.5e-03`, `1.5e-03`) | PASS |
| `SO4_ch4` | `adapted_sw600_S_4_s501` | `finite_beta_prod` | 1.000000 / 2.83e-04 (`8.9e-02`, `8.9e-02`) | 1.000000 / 6.95e-04 (`6.4e-03`, `6.4e-03`) | 1.000000 / 8.96e-04 (`1.6e-03`, `1.6e-03`) | PASS |
| `SO4_ch4` | `adapted_sw600_S_4_s501` | `ideal` | 1.000000 / 1.53e-05 (`8.9e-02`, `8.9e-02`) | 1.000000 / 1.38e-05 (`6.4e-03`, `6.4e-03`) | 1.000000 / 1.86e-05 (`1.6e-03`, `1.6e-03`) | PASS |
| `Sp2_ch2` | `mid_sw100_E_plus_s501` | `finite_beta_prod` | 0.999968 / 8.07e-03 (`3.3e-03`, `3.3e-03`) | 0.999996 / 3.12e-03 (`6.8e-04`, `6.8e-04`) | 1.000000 / 3.17e-04 (`2.3e-03`, `2.3e-03`) | PASS |
| `Sp2_ch2` | `adapted_sw600_E_plus_s501` | `finite_beta_prod` | 1.000000 / 5.54e-04 (`8.4e-02`, `8.4e-02`) | 0.999999 / 1.61e-03 (`3.2e-03`, `3.2e-03`) | 0.999999 / 1.68e-03 (`1.3e-03`, `1.3e-03`) | PASS |
| `Sp2_ch2` | `adapted_sw600_E_plus_s501` | `ideal` | 1.000000 / 3.13e-05 (`8.4e-02`, `8.4e-02`) | 1.000000 / 8.65e-05 (`3.2e-03`, `3.2e-03`) | 1.000000 / 6.30e-05 (`1.3e-03`, `1.3e-03`) | PASS |
| `SO4_ch4` | `mid_sw100_E_plus_s501` | `finite_beta_prod` | 0.999974 / 8.19e-03 (`4.3e-03`, `4.2e-03`) | 0.999999 / 1.67e-03 (`1.3e-03`, `1.2e-03`) | 1.000000 / 4.56e-04 (`1.3e-03`, `1.3e-03`) | PASS |
| `SO4_ch4` | `adapted_sw600_E_plus_s501` | `finite_beta_prod` | 1.000000 / 2.40e-04 (`9.2e-02`, `9.2e-02`) | 1.000000 / 7.60e-04 (`2.7e-03`, `2.7e-03`) | 0.999999 / 1.37e-03 (`6.4e-04`, `6.4e-04`) | PASS |
| `SO4_ch4` | `adapted_sw600_E_plus_s501` | `ideal` | 1.000000 / 1.42e-05 (`9.2e-02`, `9.2e-02`) | 1.000000 / 4.39e-05 (`2.7e-03`, `2.7e-03`) | 1.000000 / 5.90e-05 (`6.4e-04`, `6.4e-04`) | PASS |
| `Sp2_ch2` | `mid_sw100_E_minus_s501` | `finite_beta_prod` | 0.999995 / 3.20e-03 (`6.7e-03`, `6.7e-03`) | 1.000000 / 9.95e-04 (`1.8e-03`, `1.8e-03`) | 1.000000 / 2.21e-04 (`3.6e-03`, `3.6e-03`) | PASS |
| `Sp2_ch2` | `adapted_sw600_E_minus_s501` | `finite_beta_prod` | 1.000000 / 4.62e-04 (`8.2e-02`, `8.2e-02`) | 0.999999 / 1.19e-03 (`2.9e-03`, `2.9e-03`) | 1.000000 / 1.05e-03 (`8.3e-04`, `8.3e-04`) | PASS |
| `Sp2_ch2` | `adapted_sw600_E_minus_s501` | `ideal` | 1.000000 / 1.27e-05 (`8.2e-02`, `8.2e-02`) | 1.000000 / 1.84e-05 (`2.9e-03`, `2.9e-03`) | 1.000000 / 2.98e-05 (`8.3e-04`, `8.3e-04`) | PASS |
| `SO4_ch4` | `mid_sw100_E_minus_s501` | `finite_beta_prod` | 0.999996 / 4.67e-03 (`5.5e-03`, `5.5e-03`) | 1.000000 / 6.95e-04 (`2.1e-03`, `2.1e-03`) | 1.000000 / 4.92e-04 (`1.2e-03`, `1.2e-03`) | PASS |
| `SO4_ch4` | `adapted_sw600_E_minus_s501` | `finite_beta_prod` | 1.000000 / 4.51e-04 (`6.4e-02`, `6.4e-02`) | 1.000000 / 5.48e-04 (`4.5e-03`, `4.5e-03`) | 1.000000 / 9.22e-04 (`7.0e-04`, `7.0e-04`) | PASS |
| `SO4_ch4` | `adapted_sw600_E_minus_s501` | `ideal` | 1.000000 / 2.04e-05 (`6.4e-02`, `6.4e-02`) | 1.000000 / 8.44e-06 (`4.5e-03`, `4.5e-03`) | 1.000000 / 3.22e-05 (`7.0e-04`, `7.0e-04`) | PASS |

## 9. Complete Per-Seed Primary Contrasts (`n = 15` Fresh Seeds `501–515`)

| Seed | `M1` (MH Cover) | `M2` (MH FS) | `M3` (MH Struct) | `M4` (Plan Cover) |
|---:|---:|---:|---:|---:|
| 501 | +0.8365 | +1.2060 | +0.7350 | +1.1602 |
| 502 | -0.0590 | +0.9320 | +0.9315 | +0.0265 |
| 503 | +0.9190 | +1.2170 | +0.6787 | +0.9416 |
| 504 | +0.7880 | +1.0910 | +0.8113 | +0.6974 |
| 505 | +0.3160 | +0.9480 | +0.6975 | +0.5435 |
| 506 | +0.4680 | +1.0185 | +0.6385 | +0.1077 |
| 507 | +0.7255 | +1.5090 | +0.9030 | +0.7981 |
| 508 | +0.3970 | +1.0330 | +0.6765 | +0.5120 |
| 509 | +0.9145 | +0.9660 | +0.9133 | +0.9392 |
| 510 | +0.5770 | +1.3630 | +0.8798 | +0.4826 |
| 511 | +0.3510 | +0.9190 | +0.8430 | +0.3488 |
| 512 | +0.3555 | +0.9390 | +0.6038 | +0.4159 |
| 513 | +0.5445 | +1.3910 | +0.9255 | +0.8472 |
| 514 | +0.4355 | +0.9985 | +0.9327 | +0.7745 |
| 515 | +0.8180 | +0.9330 | +0.9093 | +0.7828 |

## 10. Cryptographic Provenance & Pre-Registration Lock Verification

- `PREREG_LOCK.json` timestamp: `2026-11-27T10:46:28Z`
- Fresh cohort start / finish UTC: `2026-11-27T10:46:29Z` -> `2026-11-27T11:58:02Z` (lock-to-start `1s`, runtime `4293.1s`)
- `sys.flags.optimize`: lock=`0`, fresh=`0`
- Libraries: Python `3.11.2`, NumPy `2.3.5`, SciPy `1.17.0`, Numba `0.64.0`

| Artifact | SHA-256 Digest |
|---|---|
| `d409_tasks.py` | `b186937aa1cd566c13f10c1da0272e0f21d893f88023f76d97e9a2bacb841f10` |
| `d409_engine.py` | `7c55dc3a81cf4eefa18667c450a95347c2253a86de4903fa89bf947c67249272` |
| `dev_sweep_d409.py` | `66424b9a864601341e8d98bf1e8a9eb28b805ff406bdde4bc3f298caefb2a9fc` |
| `run_d409.py` | `18c587a16e4acd9dbb9555c3239d7f44641754a7eed55ee71e7d20f8b59d967f` |
| `dev_sweep_d409.json` | `c3a7892035331eb596fa3e952e981f9f148e284603fbc712dce581ee18742689` |
| `PREREG_LOCK.json` | `8f879bad9cc557ed7159bab5bbd8a7650d6875188f630f532c05b49814c78fe9` |
| `results_d409.json` | `4a5e4a9b5785aedad5583d438893eda703f7ec67adfa39780b1fca3e33d24d78` |

