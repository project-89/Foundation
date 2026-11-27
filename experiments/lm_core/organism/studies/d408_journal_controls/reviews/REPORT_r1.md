# Wave 5 Track 5E (`d408_journal_controls`): Four Pre-Registered *Physical Review Research* Journal Controls (`J1–J4`)

> **Provenance & Scope:** Classical Lie-group transport systems on matched `4 × ℝ^4` state width (`D_T2 = 16`, `S^3` inputs) adapted across `600` full-batch sweeps under BOTH supervised target-nudged two-phase symmetric Equilibrium Propagation (`ep`) and exact feedforward bilinear Riemannian gradient descent (`ff`, `b = M(h) U(g)`, `o = W b`, zero iterative relaxation). Executed on strictly `1` single-threaded CPU process (`sys.flags.optimize = 0` recorded directly in `results_jcontrols.json`; `PREREG_LOCK.json` created `3s` before fresh cohort start, verified bit-for-bit at start and end). All numeric entries below are computed programmatically from the `5` locked artifacts, `PREREG_LOCK.json`, and `results_jcontrols.json`.

## Executive Summary of All Four Pre-Registered Controls (`J1–J4`, `n = 15` Fresh Seeds `401–415`, Holm `m = 4`)

- **J1 (`REJECT (Holm alpha=0.05)`):** Prospective Dyson commutant (`H` vs `C`) at matched non-embeddability (`SU(2) ⊂ U(2)`): `(SU2 - U2)_{E-} - (SU2 - U2)_{E+}` (EP) -> `mean = +0.3826 +/- 0.3920`, `t95 [0.1656, 0.5997]`, `boot95 [0.1849, 0.5707]`, signs `13/2/0`, exact tie-perm `p = 0.00427246`, **Holm `p = 0.00427246`**.
- **J2 (`REJECT (Holm alpha=0.05)`):** Exact width- & param-matched (`D=16, W=384, 960` params) covering crossover: `(SU2 - SO3pad1)_{2T} - (SU2 - SO3pad1)_{S_4}` (EP) -> `mean = +0.7642 +/- 0.1913`, `t95 [0.6583, 0.8701]`, `boot95 [0.6818, 0.8679]`, signs `15/0/0`, exact tie-perm `p = 6.10352e-05`, **Holm `p = 0.000244141`**.
- **J3 (`REJECT (Holm alpha=0.05)`):** Group vs verified non-group Latin loop (`quasigroup_24`): `0.5*(2T + S_4) - quasigroup_24` on `SO4_ch4` (EP) -> `mean = +0.9276 +/- 0.0460`, `t95 [0.9021, 0.9531]`, `boot95 [0.9023, 0.9465]`, signs `15/0/0`, exact tie-perm `p = 6.10352e-05`, **Holm `p = 0.000244141`**.
- **J4 (`REJECT (Holm alpha=0.05)`):** Feedforward bilinear Riemannian-GD ablation (zero EP relaxation): `(SU2 - SO3pad1)_{2T} - (SU2 - SO3pad1)_{S_4}` (FF) -> `mean = +0.7367 +/- 0.2571`, `t95 [0.5943, 0.8791]`, `boot95 [0.6086, 0.8549]`, signs `15/0/0`, exact tie-perm `p = 6.10352e-05`, **Holm `p = 0.000244141`**.

### Required Qualifications

1. **Exact matching vs nested capacity:** In `J2`/`J4`, `SU2_ch4` and `SO3pad1_ch4` match identically on state width (`D_T2 = 16`), `W` params (`384`), `U` DOF (`12`/sym), Lie dim (`12`), rank (`4`), and total params (`960` vs `960`). In `J1`, `SU(2) ⊂ U(2) ⊂ SO(4)` is an exact set-theoretic subgroup chain on `ℝ^4` (`W = 512` matched; Lie dims `12 < 16 < 24`): `SU(2)` and `U(2)` are 100% matched on non-embeddability (zero non-abelian homomorphism of `E_+` or `E_-`, verified via complete irrep spectrum `1^16 + 4^1`).
2. **Dev calibration & grid edges:** Symmetric dev calibration on seeds `101–102` yields `0/6` EP arms on a grid edge and `2/6` FF arms on a grid edge (including `wd_W`). `quasigroup_24` was never seen during dev calibration.
3. **Structural zeros & secondary dependence:** For `SO3pad1_ch4` on `2T`, `Tr(diag(R, 1))/4 >= 0.0 > -0.50` for every `R ∈ SO(3)`, so the `2T` faithful-lift indicator (`z_trace < -0.50`) is **structurally zero by construction** (marked `†`). Secondary BH-FDR contrasts include algebraic identities (`ho = coset - zpr`, `EP - FF`) and are not independent tests.
4. **Self-attested lock & `sys.flags.optimize`:** `PREREG_LOCK.json` is local (`3s` before fresh start); `sys.flags.optimize = 0` is recorded in `results_jcontrols.json`, and all modules use explicit `_require(...)` checks (zero bare `assert`s).
5. **Gradcheck stationary-point degeneracy (`47/48`):** All `32/32` EP gradchecks and `15/16` FF gradchecks pass (`min_cos = 0.999998`, `max_rel = 0.00195`). The sole failing row (`SO4_ch4 | ff | adapted_ff_E_plus_s401 | ff_exact`) has `W` exact (`cos = 1.000000`, `rel_err = 7.38e-09`), while `U_tan`/`R_tan` show degenerate `0 / FD-roundoff` ratios (`cos = -9.54e-14` / `+2.12e-13`, `rel_err = 1.00000` / `1.00000`) because that episode converged to an exact `train_acc = 1.000`, `ho_acc = 1.000`, `ho_acc_mid = 1.000` faithful representation (`opt_res_best_ch = 0.0000`) where unregularized Riemannian tangent gradients on `U` and `R` vanish to machine zero at the stationary point (whereas `W` stays nonzero under `wd_W`).

## 1. Pre-Registered Primary Holm-Bonferroni Family (`J1–J4`, `n = 15` Fresh Seeds `401–415`)

| ID | Contrast | Mean +/- SD | `t95` CI | Paired `boot95` CI | Median `[IQR]` | Signs (`+/-/0`) | Exact Tie-Perm `p` | Holm `p` | Reject `0.05` |
|---|---|---:|---|---|---|---|---:|---:|---|
| **J1** | Prospective Dyson commutant (`H` vs `C`) at matched non-embeddability (`SU(2) ⊂ U(2)`): `(SU2 - U2)_{E-} - (SU2 - U2)_{E+}` (EP) | +0.3826 +/- 0.3920 | [0.1656, 0.5997] | [0.1849, 0.5707] | +0.3229 [0.2695, 0.5117] | 13/2/0 | 140/32768 (0.00427246) | 0.00427246 | YES |
| **J2** | Exact width- & param-matched (`D=16, W=384, 960` params) covering crossover: `(SU2 - SO3pad1)_{2T} - (SU2 - SO3pad1)_{S_4}` (EP) | +0.7642 +/- 0.1913 | [0.6583, 0.8701] | [0.6818, 0.8679] | +0.7037 [0.6597, 0.8056] | 15/0/0 | 2/32768 (6.10352e-05) | 0.000244141 | YES |
| **J3** | Group vs verified non-group Latin loop (`quasigroup_24`): `0.5*(2T + S_4) - quasigroup_24` on `SO4_ch4` (EP) | +0.9276 +/- 0.0460 | [0.9021, 0.9531] | [0.9023, 0.9465] | +0.9375 [0.9282, 0.9525] | 15/0/0 | 2/32768 (6.10352e-05) | 0.000244141 | YES |
| **J4** | Feedforward bilinear Riemannian-GD ablation (zero EP relaxation): `(SU2 - SO3pad1)_{2T} - (SU2 - SO3pad1)_{S_4}` (FF) | +0.7367 +/- 0.2571 | [0.5943, 0.8791] | [0.6086, 0.8549] | +0.8148 [0.5972, 0.9028] | 15/0/0 | 2/32768 (6.10352e-05) | 0.000244141 | YES |

### 1B. Post-Hoc Sensitivity & Leave-One-Seed-Out (LOO) Robustness (`J1–J4`)

| ID | Exact Tie-Perm `p` | SciPy Exact Wilcoxon `p` | Sign-Test `p` | Pratt Wilcoxon `p` (Method) | Paired-`t` `p` | Worst LOO `p` (Dropped Seed) |
|---|---:|---:|---:|---:|---:|---|
| **J1** | 0.00427246 | 0.00427246 | 0.00738525 | 0.00427246 (exact) | 0.0020257 | 0.00854492 (`any of 4 seeds (401..)`) |
| **J2** | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 | 0.000653311 (norm-approx) | 3.37779e-10 | 0.00012207 (`any of all 15 seeds`) |
| **J3** | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 | 0.000646749 (norm-approx) | 6.99606e-20 | 0.00012207 (`any of all 15 seeds`) |
| **J4** | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 | 6.10352e-05 (exact) | 2.53409e-08 | 0.00012207 (`any of all 15 seeds`) |

## 2. Control `J1` & `M7` Cell-Level Stratification (`Q8_nc`, `D4_nc`, `comm`) + Involution Collapse (`E_+` vs `E_-`)

**Algebraic verification of `E_+` and `E_-`:** Complete irrep spectrum `1^16 + 4^1` verified (`16*1^2 + 4^2 = 32`), proving ZERO 2D irreps exist -> every homomorphism `E_± → U(2)` (and `SU(2)`) splits into two 1D characters killing `G' = Z = {0, 16}`. Exact ordered cell-type counts: `E_+` has `48` `Q8_nc`, `432` `D4_nc`, `544` `comm`; `E_-` has `240` `Q8_nc`, `240` `D4_nc`, `544` `comm`.

| Mode | Group | Arm | Commutant | Held-Out Acc | `Q8_nc` Acc (`zpr`) | `D4_nc` Acc (`zpr`) | `comm` Acc (`zpr`) | Mean `dist(R_hat(inv), +-I)` | Mean `dist(R_hat(ord4), +-I)` |
|---|---|---|---|---:|---:|---:|---:|---:|---:|
| `ep` | `E_plus` | `SU2_ch4` | `H` | 0.487 | 0.532 (0.084) | 0.497 (0.101) | 0.478 (0.110) | 0.842 | 0.938 |
| `ep` | `E_plus` | `U2_ch4` | `C` | 0.646 | 0.683 (0.090) | 0.657 (0.093) | 0.636 (0.098) | 1.066 | 1.047 |
| `ep` | `E_plus` | `SO4_ch4` | `R` | 0.898 | 0.905 (0.091) | 0.896 (0.082) | 0.898 (0.086) | 1.236 | 1.204 |
| `ep` | `E_minus` | `SU2_ch4` | `H` | 0.833 | 0.840 (0.004) | 0.824 (0.002) | 0.833 (0.001) | 0.870 | 1.091 |
| `ep` | `E_minus` | `U2_ch4` | `C` | 0.609 | 0.635 (0.165) | 0.608 (0.199) | 0.600 (0.185) | 1.036 | 1.017 |
| `ep` | `E_minus` | `SO4_ch4` | `R` | 0.687 | 0.708 (0.280) | 0.670 (0.308) | 0.686 (0.297) | 1.154 | 1.215 |
| `ff` | `E_plus` | `SU2_ch4` | `H` | 0.517 | 0.599 (0.057) | 0.538 (0.119) | 0.498 (0.133) | 0.864 | 0.950 |
| `ff` | `E_plus` | `U2_ch4` | `C` | 0.639 | 0.686 (0.083) | 0.651 (0.099) | 0.627 (0.090) | 1.034 | 1.074 |
| `ff` | `E_plus` | `SO4_ch4` | `R` | 0.930 | 0.922 (0.046) | 0.942 (0.041) | 0.923 (0.060) | 1.225 | 1.175 |
| `ff` | `E_minus` | `SU2_ch4` | `H` | 0.755 | 0.769 (0.000) | 0.756 (0.000) | 0.749 (0.000) | 0.845 | 1.074 |
| `ff` | `E_minus` | `U2_ch4` | `C` | 0.632 | 0.660 (0.111) | 0.642 (0.093) | 0.619 (0.089) | 1.071 | 1.057 |
| `ff` | `E_minus` | `SO4_ch4` | `R` | 0.665 | 0.699 (0.301) | 0.664 (0.336) | 0.653 (0.347) | 1.177 | 1.184 |

### 2B. `M7` Mechanism Resolution (`H_type` Dyson Commutant Geometry vs `H_loc` Local-$Q_8$ / Involution-Collapse Rival)

- **Monotonic Dyson Threefold-Way ordering across the exact nested chain `SU(2) ⊂ U(2) ⊂ SO(4)` (`E_- - E_+`, EP):** `SU2_ch4` (`H`): `+0.3457` (`q = 0.00177002`) > `U2_ch4` (`C`): `-0.0370` (`q = 0.79967`, neutral) > `SO4_ch4` (`R`): `-0.2109` (`q = 0.0042038`). The same strict monotonic ordering replicates under zero-relaxation FF (`SU2`: `+0.237` > `U2`: `-0.006` > `SO4`: `-0.265`).
- **No within-group local `Q8_nc` preference on `SU2_ch4` (EP):** Within `E_plus`, `Q8_nc - D4_nc = +0.0345` (signs `8/7/0`, `p = 0.524475`, `q = 0.608391`); within `E_minus`, `Q8_nc - D4_nc = +0.0162` (signs `7/7/1`, `p = 0.714844`, `q = 0.767795`).
- **Uniform global jump across ALL THREE pair strata holding pair type fixed (`E_minus - E_plus` on `SU2_ch4`, EP):** `D4_nc`: `+0.3270` (`14/1/0`, `q = 0.00728832`); `Q8_nc`: `+0.3086` (`13/2/0`, `q = 0.00389404`); `comm`: `+0.3551` (`14/1/0`, `q = 0.000953087`). Furthermore, `SU2_ch4` does NOT collapse non-central involutions to `+-I`: mean `dist(R_hat(inv), +-I) = 0.842` (`E_+`) and `0.870` (`E_-`), comparable to order-4 elements (`0.938` / `1.091`). Together, these cell-level diagnostics cleanly refute `H_loc` in favor of global Frobenius-Schur / Dyson commutant geometry (`H_type`).

## 3. Controls `J2`, `J3`, & `J4`: Width-Matched `SU2_ch4` vs `SO3pad1_ch4`, `quasigroup_24`, & EP vs Feedforward

**`quasigroup_24` algebraic non-isotopy verification:** Normalized order-`24` Latin loop (`table_sha256 = 480f5f99d4fda479...`), non-identity associativity = `590/12167` (`4.85%`), Brandt/Albert quadrangle criterion fails on `243628/256036` (`95.15%`) checked quadrangles (`r1=0`), `118` intercalates; weak naked-singles Latin reference on `k=9` splits (`15/15` unique masks): forced = `0.0244`, uniform-cand = `0.3307` (true uniform chance = `0.0417`).

| Mode | Task | Arm | Train Acc | Held-Out Acc `[t95]` | `2T/Z ≅ A_4` Coset (Train / HO) | `sgc` Seed-Mean (Train / HO) | `z`-Partner Rate (Train / HO) |
|---|---|---|---:|---|---|---|---|
| `ep` | `2T` | `SU2_ch4` | 0.995 | 0.905 [0.866, 0.945] | 0.995 / 0.905 | 1.000 / 1.000 | 0.000 / 0.000 |
| `ep` | `2T` | `SO3pad1_ch4` | 0.943 | 0.736 [0.652, 0.820] | 0.992 / 0.938 | 0.951 / 0.796 | 0.049 / 0.202 |
| `ep` | `2T` | `SO4_ch4` | 0.998 | 0.972 [0.919, 1.000]* | 1.000 / 0.997 | 0.998 / 0.975 | 0.002 / 0.025 |
| `ep` | `S_4` | `SU2_ch4` | 0.880 | 0.358 [0.317, 0.400] | n/a | n/a | n/a |
| `ep` | `S_4` | `SO3pad1_ch4` | 0.998 | 0.953 [0.930, 0.977] | n/a | n/a | n/a |
| `ep` | `S_4` | `SO4_ch4` | 0.999 | 0.955 [0.932, 0.978] | n/a | n/a | n/a |
| `ep` | `quasigroup_24` | `SU2_ch4` | 0.788 | 0.052 [0.041, 0.062] | n/a | n/a | n/a |
| `ep` | `quasigroup_24` | `SO3pad1_ch4` | 0.741 | 0.038 [0.029, 0.048] | n/a | n/a | n/a |
| `ep` | `quasigroup_24` | `SO4_ch4` | 0.896 | 0.036 [0.031, 0.041] | n/a | n/a | n/a |
| `ff` | `2T` | `SU2_ch4` | 0.986 | 0.864 [0.779, 0.950] | 0.987 / 0.869 | 0.999 / 0.992 | 0.001 / 0.005 |
| `ff` | `2T` | `SO3pad1_ch4` | 0.943 | 0.716 [0.625, 0.808] | 0.990 / 0.925 | 0.953 / 0.787 | 0.047 / 0.209 |
| `ff` | `2T` | `SO4_ch4` | 1.000 | 0.997 [0.994, 1.000]* | 1.000 / 0.997 | 1.000 / 1.000 | 0.000 / 0.000 |
| `ff` | `S_4` | `SU2_ch4` | 0.855 | 0.384 [0.335, 0.433] | n/a | n/a | n/a |
| `ff` | `S_4` | `SO3pad1_ch4` | 0.997 | 0.973 [0.941, 1.000]* | n/a | n/a | n/a |
| `ff` | `S_4` | `SO4_ch4` | 0.999 | 0.975 [0.940, 1.000]* | n/a | n/a | n/a |
| `ff` | `quasigroup_24` | `SU2_ch4` | 0.776 | 0.050 [0.042, 0.057] | n/a | n/a | n/a |
| `ff` | `quasigroup_24` | `SO3pad1_ch4` | 0.737 | 0.038 [0.031, 0.045] | n/a | n/a | n/a |
| `ff` | `quasigroup_24` | `SO4_ch4` | 0.879 | 0.054 [0.048, 0.060] | n/a | n/a | n/a |

## 4. Pre-Specified Secondary Contrasts (BH-FDR; Note Algebraic Dependence)

| Secondary Contrast (Locked Key) | Mean +/- SD | `t95` CI | Paired `boot95` CI | Signs (`+/-/0`) | Exact Tie-Perm `p` | BH-FDR `q` |
|---|---:|---|---|---|---:|---:|
| `J1s_EP_SU2_vs_SO4_Eminus_vs_Eplus` | +0.5566 +/- 0.3306 | [0.3735, 0.7397] | [0.3891, 0.7094] | 14/1/0 | 0.00012207 | 0.000354004 |
| `J1s_EP_U2_vs_SO4_Eminus_vs_Eplus` | +0.1740 +/- 0.3151 | [-0.0005, 0.3485] | [0.0147, 0.3179] | 11/4/0 | 0.0571289 | 0.0788923 |
| `J1s_EP_SU2_within_Eminus_minus_Eplus` | +0.3457 +/- 0.2376 | [0.2141, 0.4772] | [0.2201, 0.4505] | 14/1/0 | 0.000854492 | 0.00177002 |
| `J1s_EP_U2_within_Eminus_minus_Eplus` | -0.0370 +/- 0.2162 | [-0.1567, 0.0827] | [-0.1429, 0.0665] | 8/7/0 | 0.772095 | 0.79967 |
| `J1s_EP_SO4_within_Eminus_minus_Eplus` | -0.2109 +/- 0.1971 | [-0.3201, -0.1018] | [-0.3049, -0.1113] | 2/12/1 | 0.00231934 | 0.0042038 |
| `M7_EP_SU2_Eminus_minus_Eplus_on_D4_nc` | +0.3270 +/- 0.2765 | [0.1738, 0.4801] | [0.1751, 0.4458] | 14/1/0 | 0.00427246 | 0.00728832 |
| `M7_EP_SU2_Eminus_minus_Eplus_on_Q8_nc` | +0.3086 +/- 0.3320 | [0.1248, 0.4925] | [0.1451, 0.4708] | 13/2/0 | 0.00201416 | 0.00389404 |
| `M7_EP_SU2_Eminus_minus_Eplus_on_comm` | +0.3551 +/- 0.2229 | [0.2316, 0.4785] | [0.2378, 0.4545] | 14/1/0 | 0.000427246 | 0.000953087 |
| `M7_EP_SU2_within_Eplus_Q8nc_minus_D4nc` | +0.0345 +/- 0.1926 | [-0.0722, 0.1412] | [-0.0595, 0.1287] | 8/7/0 | 0.524475 | 0.608391 |
| `M7_EP_SU2_within_Eminus_Q8nc_minus_D4nc` | +0.0162 +/- 0.0906 | [-0.0340, 0.0663] | [-0.0272, 0.0605] | 7/7/1 | 0.714844 | 0.767795 |
| `J2s_EP_2T_SU2_vs_SO3pad1_ho` | +0.1691 +/- 0.1651 | [0.0777, 0.2605] | [0.0978, 0.2574] | 14/1/0 | 0.000183105 | 0.000482733 |
| `J2s_EP_S4_SO3pad1_vs_SU2_ho` | +0.5951 +/- 0.0934 | [0.5433, 0.6468] | [0.5478, 0.6401] | 15/0/0 | 6.10352e-05 | 0.000295003 |
| `J2s_EP_2T_SU2_vs_SO3pad1_sgc` | +0.2045 +/- 0.1651 | [0.1130, 0.2959] | [0.1353, 0.2935] | 14/0/1 | 0.00012207 | 0.000354004 |
| `J2s_EP_2T_SO3pad1_vs_SU2_ho_zpr` | +0.2019 +/- 0.1667 | [0.1096, 0.2942] | [0.1318, 0.2917] | 14/0/1 | 0.00012207 | 0.000354004 |
| `J2s_EP_2T_SO3pad1_vs_SU2_train_zpr` | +0.0491 +/- 0.0776 | [0.0061, 0.0920] | [0.0206, 0.0919] | 13/0/2 | 0.000244141 | 0.000590007 |
| `J2s_EP_2T_SU2_vs_SO3pad1_coset` | -0.0327 +/- 0.1564 | [-0.1193, 0.0539] | [-0.1003, 0.0522] | 2/13/0 | 0.0710449 | 0.0936501 |
| `J3s_EP_SU2_2T_minus_Q24` | +0.8537 +/- 0.0700 | [0.8150, 0.8925] | [0.8176, 0.8858] | 15/0/0 | 6.10352e-05 | 0.000295003 |
| `J3s_EP_SO3pad1_S4_minus_Q24` | +0.9151 +/- 0.0468 | [0.8892, 0.9410] | [0.8914, 0.9367] | 15/0/0 | 6.10352e-05 | 0.000295003 |
| `J3s_EP_SO4_Q24_minus_chance24` | -0.0059 +/- 0.0090 | [-0.0108, -0.0009] | [-0.0102, -0.0015] | 3/10/2 | 0.0249023 | 0.0380088 |
| `J4s_FF_SU2_vs_U2_Eminus_vs_Eplus` | +0.2434 +/- 0.2676 | [0.0952, 0.3916] | [0.1115, 0.3736] | 11/4/0 | 0.0102539 | 0.0165202 |
| `J4s_FF_SU2_vs_SO4_Eminus_vs_Eplus` | +0.5028 +/- 0.2599 | [0.3588, 0.6467] | [0.3707, 0.6240] | 14/1/0 | 0.00012207 | 0.000354004 |
| `J4s_FF_SO4_mean2TS4_minus_Q24` | +0.9323 +/- 0.0352 | [0.9128, 0.9517] | [0.9133, 0.9463] | 15/0/0 | 6.10352e-05 | 0.000295003 |
| `J4s_FF_2T_SU2_vs_SO3pad1_ho` | +0.1478 +/- 0.2447 | [0.0123, 0.2833] | [0.0355, 0.2738] | 11/4/0 | 0.0410156 | 0.0594727 |
| `J4s_FF_S4_SO3pad1_vs_SU2_ho` | +0.5889 +/- 0.1197 | [0.5226, 0.6552] | [0.5272, 0.6438] | 15/0/0 | 6.10352e-05 | 0.000295003 |
| `J4s_FF_2T_SU2_vs_SO3pad1_sgc` | +0.2057 +/- 0.1795 | [0.1062, 0.3051] | [0.1340, 0.3045] | 15/0/0 | 6.10352e-05 | 0.000295003 |
| `J4s_EP_minus_FF_J2_2T_S4_crossover` | +0.0275 +/- 0.2977 | [-0.1374, 0.1923] | [-0.1086, 0.1796] | 8/7/0 | 0.835693 | 0.835693 |
| `J4s_EP_minus_FF_J1_SU2_U2_crossover` | +0.1392 +/- 0.3951 | [-0.0795, 0.3580] | [-0.0590, 0.3252] | 10/5/0 | 0.16449 | 0.198758 |
| `J4s_EP_minus_FF_SU2_SO4_E_crossover` | +0.0538 +/- 0.3745 | [-0.1536, 0.2612] | [-0.1290, 0.2387] | 8/7/0 | 0.638672 | 0.712365 |
| `J4s_EP_minus_FF_SO4_2T_S4_mean` | -0.0228 +/- 0.0616 | [-0.0570, 0.0113] | [-0.0545, 0.0052] | 3/12/0 | 0.103821 | 0.130904 |

## 5. Joint Same-Channel Approximate Homomorphism Diagnostics (`opt_res < 0.25`, Uncalibrated Against Null)

*Structural-zero note (`†`):* For `SO3pad1_ch4` on `2T`, `Tr(diag(R, 1))/4 >= 0.0 > -0.50` for all `R ∈ SO(3)`, so `0/15†` faithful lifts is structurally zero by construction.

| Mode | Group | Arm | Opt-Gauge Anti Res (All-Ch / Best-Ch) | Best-Ch Witness (`z_trace` / `v4_dev`) | Best-Ch `comm_norm` | Faithful Lifts (Same-Ch) | Quotient Homs (All / Non-Abelian) |
|---|---|---|---:|---:|---:|---:|---:|
| `ep` | `E_plus` | `SU2_ch4` | 0.911 / 0.852 | +0.773 | 0.608 | 0/15 | 0/15 (0/15) |
| `ep` | `E_plus` | `U2_ch4` | 0.770 / 0.614 | +0.697 | 0.911 | 0/15 | 0/15 (0/15) |
| `ep` | `E_plus` | `SO4_ch4` | 0.415 / 0.110 | +0.194 | 0.993 | 8/15 | 11/15 (1/15) |
| `ep` | `E_minus` | `SU2_ch4` | 0.867 / 0.854 | +0.065 | 1.064 | 0/15 | 0/15 (0/15) |
| `ep` | `E_minus` | `U2_ch4` | 0.752 / 0.576 | +0.911 | 0.831 | 0/15 | 0/15 (0/15) |
| `ep` | `E_minus` | `SO4_ch4` | 0.519 / 0.173 | +0.991 | 0.404 | 0/15 | 11/15 (0/15) |
| `ep` | `2T` | `SU2_ch4` | 0.644 / 0.131 | -0.998 | 2.077 | 14/15 | 0/15 (0/15) |
| `ep` | `2T` | `SO3pad1_ch4` | 0.418 / 0.116 | +0.931 | 1.900 | 0/15† | 14/15 (14/15) |
| `ep` | `2T` | `SO4_ch4` | 0.234 / 0.075 | +0.199 | 1.990 | 14/15 | 15/15 (15/15) |
| `ep` | `S_4` | `SU2_ch4` | 0.943 / 0.903 | 0.590 | 1.274 | 0/15 | 0/15 (0/15) |
| `ep` | `S_4` | `SO3pad1_ch4` | 0.398 / 0.063 | 0.765 | 1.695 | 13/15 | 11/15 (11/15) |
| `ep` | `S_4` | `SO4_ch4` | 0.388 / 0.178 | 1.364 | 2.096 | 12/15 | 0/15 (0/15) |
| `ff` | `E_plus` | `SU2_ch4` | 0.913 / 0.848 | +0.703 | 0.648 | 0/15 | 0/15 (0/15) |
| `ff` | `E_plus` | `U2_ch4` | 0.706 / 0.525 | +0.891 | 0.724 | 0/15 | 0/15 (0/15) |
| `ff` | `E_plus` | `SO4_ch4` | 0.463 / 0.184 | +0.181 | 1.054 | 7/15 | 8/15 (0/15) |
| `ff` | `E_minus` | `SU2_ch4` | 0.873 / 0.867 | +0.733 | 0.367 | 0/15 | 0/15 (0/15) |
| `ff` | `E_minus` | `U2_ch4` | 0.721 / 0.557 | +0.748 | 0.810 | 0/15 | 0/15 (0/15) |
| `ff` | `E_minus` | `SO4_ch4` | 0.454 / 0.118 | +0.984 | 0.262 | 0/15 | 11/15 (0/15) |
| `ff` | `2T` | `SU2_ch4` | 0.667 / 0.102 | -0.870 | 1.996 | 13/15 | 0/15 (0/15) |
| `ff` | `2T` | `SO3pad1_ch4` | 0.395 / 0.036 | +0.995 | 1.830 | 0/15† | 14/15 (14/15) |
| `ff` | `2T` | `SO4_ch4` | 0.243 / 0.005 | -0.600 | 2.021 | 15/15 | 13/15 (13/15) |
| `ff` | `S_4` | `SU2_ch4` | 0.934 / 0.895 | 0.373 | 1.431 | 0/15 | 0/15 (0/15) |
| `ff` | `S_4` | `SO3pad1_ch4` | 0.357 / 0.005 | 0.944 | 1.777 | 11/15 | 12/15 (12/15) |
| `ff` | `S_4` | `SO4_ch4` | 0.370 / 0.085 | 1.301 | 2.036 | 13/15 | 1/15 (1/15) |

## 6. Symmetric Dev Calibration (`101–102`), Grid-Edge Audit (incl. `wd_W`), & Dev-vs-Fresh Check

| Suite | Arm | Selected Cfg (`lr_W, lr_op, wd_W`) | Grid Edge | Dev `g1` / `g2` | Fresh `g1` `[t95]` (`Delta`) | Fresh `g2` `[t95]` (`Delta`) |
|---|---|---|---|---|---|---|
| `es32_ep` | `SU2_ch4` | cfg 4 (`0.38, 16.0, 0.018`) | `interior` | 0.510 / 0.811 | 0.487 [0.410, 0.564] (-0.023) | 0.833 [0.751, 0.915] (+0.022) |
| `es32_ep` | `U2_ch4` | cfg 1 (`0.32, 12.0, 0.014`) | `interior` | 0.803 / 0.612 | 0.646 [0.568, 0.724] (-0.158) | 0.609 [0.531, 0.687] (-0.003) |
| `es32_ep` | `SO4_ch4` | cfg 4 (`0.38, 16.0, 0.018`) | `interior` | 0.815 / 0.646 | 0.898 [0.818, 0.978] (+0.083) | 0.687 [0.589, 0.785] (+0.041) |
| `oct24_ep` | `SU2_ch4` | cfg 4 (`0.38, 16.0, 0.018`) | `interior` | 0.921 / 0.359 | 0.905 [0.866, 0.945] (-0.016) | 0.358 [0.317, 0.400] (-0.000) |
| `oct24_ep` | `SO3pad1_ch4` | cfg 3 (`0.50, 14.0, 0.016`) | `interior` | 0.646 / 1.000 | 0.736 [0.652, 0.820] (+0.090) | 0.953 [0.930, 0.977] (-0.047) |
| `oct24_ep` | `SO4_ch4` | cfg 1 (`0.32, 12.0, 0.014`) | `interior` | 0.808 / 0.961 | 0.972 [0.919, 1.000]* (+0.164) | 0.955 [0.932, 0.978] (-0.006) |
| `es32_ff` | `SU2_ch4` | cfg 7 (`1.20, 24.0, 0.045`) | `interior` | 0.527 / 0.831 | 0.517 [0.437, 0.598] (-0.010) | 0.755 [0.693, 0.816] (-0.076) |
| `es32_ff` | `U2_ch4` | cfg 7 (`1.20, 24.0, 0.045`) | `interior` | 0.773 / 0.741 | 0.639 [0.529, 0.748] (-0.135) | 0.632 [0.551, 0.714] (-0.108) |
| `es32_ff` | `SO4_ch4` | cfg 8 (`1.80, 36.0, 0.065`) | `max lr_W, max lr_op, max wd_W` | 0.961 / 0.658 | 0.930 [0.876, 0.985] (-0.031) | 0.665 [0.542, 0.788] (+0.007) |
| `oct24_ff` | `SU2_ch4` | cfg 8 (`1.80, 36.0, 0.065`) | `max lr_W, max lr_op, max wd_W` | 0.903 / 0.359 | 0.864 [0.779, 0.950] (-0.039) | 0.384 [0.335, 0.433] (+0.025) |
| `oct24_ff` | `SO3pad1_ch4` | cfg 7 (`1.20, 24.0, 0.045`) | `interior` | 0.796 / 0.958 | 0.716 [0.625, 0.808] (-0.080) | 0.973 [0.941, 1.000]* (+0.015) |
| `oct24_ff` | `SO4_ch4` | cfg 7 (`1.20, 24.0, 0.045`) | `interior` | 1.000 / 1.000 | 0.997 [0.994, 1.000]* (-0.003) | 0.975 [0.940, 1.000]* (-0.025) |

## 7. EP & Feedforward Gradient Fidelity, Manifold Integrity, & Cap-Hit Audit

**Summary:** `47/48` gradcheck rows (`32/32` EP + `15/16` FF) satisfy `cos >= 0.9999` and `rel_err <= 0.015` (across the `47` passing rows: `min_cos = 0.999998`, `max_rel = 0.00195`). The sole failing row (`SO4_ch4 | ff | adapted_ff_E_plus_s401 | ff_exact`) has `W` exact (`cos = 1.000000`, `rel_err = 7.38e-09`), while `U_tan`/`R_tan` exhibit a stationary-point `0 / FD-roundoff` degeneracy because that episode converged to an exact `train_acc = 1.000`, `ho_acc = 1.000` faithful representation (`opt_res_best_ch = 0.0000`) where unregularized `U`/`R` tangent gradients vanish to machine zero. Across ALL `450` fresh episodes (`225` EP + `225` FF; `135,000` EP sweeps): **`0` EP cap hits**, `0/225` unconverged EP eval episodes (`max_ep_eval_res = 4.9999978e-07` vs `EVAL_TOL = 5e-07`), `max_orth_err = 2.665e-15`, `max_det_err = 3.775e-15`, `max_u_norm_err = 3.331e-16`, `max_u2_unitary_err = 1.998e-15`, `max_so3pad1_pad_err = 0.000e+00`.

| Arm | Mode | Checkpoint | Regime | `W` cos (rel_err) | `U_tan` cos (rel_err) | `R_tan` cos (rel_err) | Check |
|---|---|---|---|---|---|---|---|
| `SU2_ch4` | `ep` | `init_N24_ep` | `ideal` | 1.000000 (0.00001) | 1.000000 (0.00001) | 1.000000 (0.00001) | PASS |
| `SU2_ch4` | `ep` | `init_N24_ep` | `finite_beta_prod` | 1.000000 (0.00030) | 1.000000 (0.00063) | 1.000000 (0.00075) | PASS |
| `SU2_ch4` | `ff` | `init_N24_ff` | `ff_exact` | 1.000000 (0.00000) | 1.000000 (0.00000) | 1.000000 (0.00000) | PASS |
| `U2_ch4` | `ep` | `init_N24_ep` | `ideal` | 1.000000 (0.00001) | 1.000000 (0.00001) | 1.000000 (0.00001) | PASS |
| `U2_ch4` | `ep` | `init_N24_ep` | `finite_beta_prod` | 1.000000 (0.00020) | 1.000000 (0.00033) | 1.000000 (0.00040) | PASS |
| `U2_ch4` | `ff` | `init_N24_ff` | `ff_exact` | 1.000000 (0.00000) | 1.000000 (0.00000) | 1.000000 (0.00000) | PASS |
| `SO3pad1_ch4` | `ep` | `init_N24_ep` | `ideal` | 1.000000 (0.00001) | 1.000000 (0.00001) | 1.000000 (0.00001) | PASS |
| `SO3pad1_ch4` | `ep` | `init_N24_ep` | `finite_beta_prod` | 1.000000 (0.00009) | 1.000000 (0.00057) | 1.000000 (0.00045) | PASS |
| `SO3pad1_ch4` | `ff` | `init_N24_ff` | `ff_exact` | 1.000000 (0.00000) | 1.000000 (0.00000) | 1.000000 (0.00000) | PASS |
| `SO4_ch4` | `ep` | `init_N24_ep` | `ideal` | 1.000000 (0.00002) | 1.000000 (0.00002) | 1.000000 (0.00001) | PASS |
| `SO4_ch4` | `ep` | `init_N24_ep` | `finite_beta_prod` | 1.000000 (0.00040) | 1.000000 (0.00069) | 1.000000 (0.00048) | PASS |
| `SO4_ch4` | `ff` | `init_N24_ff` | `ff_exact` | 1.000000 (0.00000) | 1.000000 (0.00000) | 1.000000 (0.00000) | PASS |
| `SU2_ch4` | `ep` | `adapted_ep_E_plus_s401` | `finite_beta_prod` | 1.000000 (0.00040) | 1.000000 (0.00058) | 1.000000 (0.00040) | PASS |
| `SU2_ch4` | `ep` | `adapted_ep_E_plus_s401` | `ideal` | 1.000000 (0.00002) | 1.000000 (0.00001) | 1.000000 (0.00001) | PASS |
| `U2_ch4` | `ep` | `adapted_ep_E_plus_s401` | `finite_beta_prod` | 1.000000 (0.00043) | 1.000000 (0.00032) | 1.000000 (0.00087) | PASS |
| `U2_ch4` | `ep` | `adapted_ep_E_plus_s401` | `ideal` | 1.000000 (0.00003) | 1.000000 (0.00001) | 1.000000 (0.00002) | PASS |
| `SO4_ch4` | `ep` | `adapted_ep_E_plus_s401` | `finite_beta_prod` | 1.000000 (0.00082) | 0.999999 (0.00101) | 0.999999 (0.00125) | PASS |
| `SO4_ch4` | `ep` | `adapted_ep_E_plus_s401` | `ideal` | 1.000000 (0.00002) | 1.000000 (0.00002) | 1.000000 (0.00003) | PASS |
| `SU2_ch4` | `ep` | `adapted_ep_E_minus_s401` | `finite_beta_prod` | 1.000000 (0.00050) | 1.000000 (0.00052) | 0.999998 (0.00195) | PASS |
| `SU2_ch4` | `ep` | `adapted_ep_E_minus_s401` | `ideal` | 1.000000 (0.00002) | 1.000000 (0.00002) | 1.000000 (0.00006) | PASS |
| `U2_ch4` | `ep` | `adapted_ep_E_minus_s401` | `finite_beta_prod` | 1.000000 (0.00066) | 1.000000 (0.00077) | 1.000000 (0.00056) | PASS |
| `U2_ch4` | `ep` | `adapted_ep_E_minus_s401` | `ideal` | 1.000000 (0.00003) | 1.000000 (0.00003) | 1.000000 (0.00002) | PASS |
| `SO4_ch4` | `ep` | `adapted_ep_E_minus_s401` | `finite_beta_prod` | 1.000000 (0.00061) | 1.000000 (0.00071) | 0.999999 (0.00123) | PASS |
| `SO4_ch4` | `ep` | `adapted_ep_E_minus_s401` | `ideal` | 1.000000 (0.00003) | 1.000000 (0.00003) | 1.000000 (0.00006) | PASS |
| `SU2_ch4` | `ep` | `adapted_ep_2T_s401` | `finite_beta_prod` | 1.000000 (0.00038) | 1.000000 (0.00080) | 0.999999 (0.00121) | PASS |
| `SU2_ch4` | `ep` | `adapted_ep_2T_s401` | `ideal` | 1.000000 (0.00002) | 1.000000 (0.00002) | 1.000000 (0.00002) | PASS |
| `SO3pad1_ch4` | `ep` | `adapted_ep_2T_s401` | `finite_beta_prod` | 1.000000 (0.00023) | 0.999999 (0.00109) | 0.999999 (0.00132) | PASS |
| `SO3pad1_ch4` | `ep` | `adapted_ep_2T_s401` | `ideal` | 1.000000 (0.00001) | 1.000000 (0.00003) | 1.000000 (0.00002) | PASS |
| `SO4_ch4` | `ep` | `adapted_ep_2T_s401` | `finite_beta_prod` | 1.000000 (0.00040) | 1.000000 (0.00091) | 1.000000 (0.00066) | PASS |
| `SO4_ch4` | `ep` | `adapted_ep_2T_s401` | `ideal` | 1.000000 (0.00002) | 1.000000 (0.00003) | 1.000000 (0.00001) | PASS |
| `SU2_ch4` | `ep` | `adapted_ep_S_4_s401` | `finite_beta_prod` | 1.000000 (0.00049) | 1.000000 (0.00082) | 0.999999 (0.00116) | PASS |
| `SU2_ch4` | `ep` | `adapted_ep_S_4_s401` | `ideal` | 1.000000 (0.00003) | 1.000000 (0.00003) | 1.000000 (0.00004) | PASS |
| `SO3pad1_ch4` | `ep` | `adapted_ep_S_4_s401` | `finite_beta_prod` | 1.000000 (0.00023) | 1.000000 (0.00040) | 0.999999 (0.00142) | PASS |
| `SO3pad1_ch4` | `ep` | `adapted_ep_S_4_s401` | `ideal` | 1.000000 (0.00001) | 1.000000 (0.00001) | 1.000000 (0.00007) | PASS |
| `SO4_ch4` | `ep` | `adapted_ep_S_4_s401` | `finite_beta_prod` | 1.000000 (0.00027) | 0.999999 (0.00145) | 1.000000 (0.00079) | PASS |
| `SO4_ch4` | `ep` | `adapted_ep_S_4_s401` | `ideal` | 1.000000 (0.00002) | 1.000000 (0.00006) | 1.000000 (0.00005) | PASS |
| `SU2_ch4` | `ff` | `adapted_ff_E_plus_s401` | `ff_exact` | 1.000000 (0.00000) | 1.000000 (0.00000) | 1.000000 (0.00000) | PASS |
| `U2_ch4` | `ff` | `adapted_ff_E_plus_s401` | `ff_exact` | 1.000000 (0.00000) | 1.000000 (0.00001) | 1.000000 (0.00000) | PASS |
| `SO4_ch4` | `ff` | `adapted_ff_E_plus_s401` | `ff_exact` | 1.000000 (0.00000) | -0.000000 (1.00000) | 0.000000 (1.00000) | FAIL |
| `SU2_ch4` | `ff` | `adapted_ff_E_minus_s401` | `ff_exact` | 1.000000 (0.00000) | 1.000000 (0.00001) | 1.000000 (0.00000) | PASS |
| `U2_ch4` | `ff` | `adapted_ff_E_minus_s401` | `ff_exact` | 1.000000 (0.00000) | 1.000000 (0.00000) | 1.000000 (0.00000) | PASS |
| `SO4_ch4` | `ff` | `adapted_ff_E_minus_s401` | `ff_exact` | 1.000000 (0.00000) | 1.000000 (0.00001) | 1.000000 (0.00001) | PASS |
| `SU2_ch4` | `ff` | `adapted_ff_2T_s401` | `ff_exact` | 1.000000 (0.00000) | 1.000000 (0.00000) | 1.000000 (0.00000) | PASS |
| `SO3pad1_ch4` | `ff` | `adapted_ff_2T_s401` | `ff_exact` | 1.000000 (0.00000) | 1.000000 (0.00001) | 1.000000 (0.00000) | PASS |
| `SO4_ch4` | `ff` | `adapted_ff_2T_s401` | `ff_exact` | 1.000000 (0.00000) | 1.000000 (0.00001) | 1.000000 (0.00001) | PASS |
| `SU2_ch4` | `ff` | `adapted_ff_S_4_s401` | `ff_exact` | 1.000000 (0.00000) | 1.000000 (0.00000) | 1.000000 (0.00000) | PASS |
| `SO3pad1_ch4` | `ff` | `adapted_ff_S_4_s401` | `ff_exact` | 1.000000 (0.00000) | 1.000000 (0.00000) | 1.000000 (0.00000) | PASS |
| `SO4_ch4` | `ff` | `adapted_ff_S_4_s401` | `ff_exact` | 1.000000 (0.00000) | 1.000000 (0.00001) | 1.000000 (0.00000) | PASS |

## 8. Preregistration Lock & External `shasum -a 256` Provenance Digests

- **Preregistration locked (UTC):** `2026-11-27T04:03:47Z` (`3s` before fresh start)
- **Fresh cohort (UTC):** `2026-11-27T04:03:50Z` to `2026-11-27T05:23:19Z` (`4769.0s`, `sys.flags.optimize = 0`)
- **Environment:** Python `3.11.2`, NumPy `2.3.5`, SciPy `1.17.0`, Numba `0.64.0`

```text
e6bb7d326f9fe57e7575d2f21d697052061c201af7991bdcbc7723fc046e67bb  jcontrols_tasks.py
4ebfaced7ede011ed94875340fcd9d1f81e01ebce743b250be47b9708840f9a1  jcontrols_engine.py
1293b4b31601d8c774343e0a983f666c86fcd8a6c5b29d7e08a7d1c592f2164b  dev_sweep_jcontrols.py
eb30c2f8df7f121f589a6996559248cf9094d6721a38b96359b012ba125ed025  run_jcontrols.py
73ab1e481021f1b6d0dae1937070353dea9ad438aeb5d01afc3f7d3c1b43564e  dev_sweep_jcontrols.json
3146b33fe0c3d4c22d50db6e6c222ec06441b7698e07659249e923c03c39f79e  PREREG_LOCK.json
1020ad2e91aa66cf249b25cb69b876fde2950db7c25025eff17365a20ab9e3e6  results_jcontrols.json
2f07c4d402cc9127e027dcf22125866bf6c360a22e0481f92e524b1f24abada6  audit_extract.json
540deb3294e529d75d8e39d81497f874d50915d33e5d0de2801714e069d5d2fa  generate_report.py
```
