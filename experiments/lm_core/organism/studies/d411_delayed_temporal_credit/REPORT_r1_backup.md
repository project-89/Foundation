# Wave 6 Track 6C (`d411_delayed_temporal_credit`): Coupled-Oscillator Commit-Slot Delayed Temporal Credit

- **Claim:** `LM-TEMPORAL-CREDIT` (`TEMPORAL-1`, `TEMPORAL-2`, `TEMPORAL-3`)
- **Pre-Registered Verdict:** **`TEMPORAL CREDIT CONFIRMED`**
- **Fresh Cohort:** `n = 20` independent seeds (`601–620`), strictly disjoint from symmetric dev calibration seeds (`101–105`)
- **Provenance:** Locked `2026-11-27T09:05:32Z` → Started `2026-11-27T09:05:32Z` → Finished `2026-11-27T09:36:08Z` (elapsed `1834.8s` on 1 single-threaded CPU; `sys.flags.optimize = 0`)
- **Physical Framing:** Pure coupled-oscillator physics (`U(1)` reciprocal Kuramoto energy network + strictly forward-in-time bond-local Equilibrium Propagation eligibility and successor traces, ZERO reverse-time traversal in any organism arm). `BPTT_Ref` is strictly a **non-physical mathematical upper-bound ruler** (reverse-time trajectory tape + exact BPTT), never an organism claim.

## 1. Physical Architecture, Parameter Accounting, & Frozen Hyperparameters

| Arm | Physical Organism? | Reverse Traversal? | Body Params | Temporal Organ Params | Total Params | Frozen Hyperparameters (from Dev `101–105`) |
|---|---|---|---:|---:|---:|---|
| `EP_Elig` | Yes | Zero (forward-local) | 144 | 1 | 145 | `lr=0.03`, `gamma_e=0.75`, `t_act=0.5` |
| `EP_SR` | Yes | Zero (forward-local) | 144 | 156 | 300 | `lr=0.02`, `gamma_e=0.8`, `t_act=0.5`, `gamma_sr=0.95`, `alpha_sr_m=0.14`, `alpha_sr_r=0.14` |
| `EP_NoElig` | Yes | Zero (forward-local) | 144 | 1 | 145 | `lr=0.03`, `gamma_e=0.75`, `t_act=0.5` |
| `EP_ShufElig` | Yes | Zero (forward-local) | 144 | 1 | 145 | `lr=0.03`, `gamma_e=0.75`, `t_act=0.5` |
| `EP_Elig_TraceZero` | Yes | Zero (forward-local) | 144 | 1 | 145 | `lr=0.03`, `gamma_e=0.75`, `t_act=0.5` |
| `BPTT_Ref` | No (Oracle Ruler) | Yes (BPTT tape) | 144 | 0 | 144 | `lr=0.05`, `val_coef=0.5`, `grad_clip=5.0` |

Note: All four EP organism arms plus `EP_Elig_TraceZero` share the exact same 22-oscillator (`N_in=6, N_hid=12, N_out=4`) reciprocal Kuramoto body (`P_body = 144` symmetric bonds, `alpha_anchor = 0.95`, `W_max = 0.95`, `w_decay = 0.0005`, `prod_beta = 0.002`). `BPTT_Ref` is exactly parameter-matched to the reciprocal body (`144 = 144` parameters). `EP_SR` adds an explicit `TEMPORAL` organ (`M_SR` in `R^{12x12}` + `w_R` in `R^{12}` = 156 parameters) operating exclusively on continuous sensory boundary phasors `z = [cos(theta_in), sin(theta_in)] / sqrt(6)` with zero oracle discrete state IDs.

## 2. Rung `TEMPORAL-1` Exactness Gate (20/20 Fresh Seeds)

| Verification Check | Threshold | Observed Across `n = 20` Fresh Seeds | Status |
|---|---|---|---|
| Direct Cost `C(theta*; psi_a)` Centered EP vs Central FD | `cos >= 0.9999`, `rel <= 1e-3` | min `cos = 0.999999995`, max `rel = 1.93e-04` | **PASS (20/20)** |
| Boltzmann Score `log P(a | theta*)` Centered EP vs Central FD | `cos >= 0.9999`, `rel <= 1e-3` | min `cos = 0.999999979`, max `rel = 3.39e-04` | **PASS (20/20)** |
| Sign-Mutation Null (polarity flip) | `cos <= -0.9999` | max `cos = -0.999999979` | **PASS (20/20)** |
| Non-Stationary Perturbed Probe → Production Settle (`tol=1e-5`) | `cos >= 0.99` | mean init `||grad||_2 = 1.553`, 10-step `cos = 0.8610`, prod min `cos = 0.997202` | **PASS (20/20)** |
| Lean `antisymmetric_scalar_debt` (`symPart(sin)` = 0) | `max|symPart| <= 1e-15` | max `= 0.00e+00` | **PASS (20/20)** |
| `BPTT_Ref` Exact Reverse-Mode Gradcheck (seed 601) | `cos >= 0.999999`, `rel <= 1e-5` | `cos = 1.000000000000`, `rel = 9.28e-10` | **PASS** |

## 3. Physical Distractor Erasure of Passive Carry (`n = 20` Fresh Seeds)

| Delay `Delta` | Linear Probe at Commit Slot `t = 0` (Mean ± SD) | Linear Probe at Outcome Slot `t = Delta` (Mean ± SD) | Uniform Chance |
|---:|---:|---:|---:|
| `2` | `0.9988 ± 0.0028` | `0.2627 ± 0.0277` | `0.2500` |
| `4` | `0.9980 ± 0.0050` | `0.2473 ± 0.0193` | `0.2500` |
| `6` | `0.9982 ± 0.0029` | `0.2525 ± 0.0235` | `0.2500` |

## 4. Pre-Registered Primary Holm-Bonferroni Family (`TC1–TC4`, `m = 4`, `n = 20` Fresh Seeds)

| ID | Contrast | Mean Diff | Student-t 95% CI | Boot 95% CI | Median [IQR] | `n_pos/n_nz` | Exact `2^20` DP `p` | Holm `p` (`m=4`) | Sign Test `p` | Verdict |
|---|---|---:|---|---|---|---:|---:|---:|---:|---|
| `TC1` | `ho_acc(EP_Elig, TaskA_d4) - ho_acc(EP_NoElig, TaskA_d4)` | `+0.6347` | `[+0.5711, +0.6984]` | `[+0.5753, +0.6922]` | `+0.6400 [+0.5525, +0.7162]` | `20/20` | `1.91e-06` (`2/1048576`) | `7.63e-06` | `1.91e-06` | **PASS (+)** |
| `TC2` | `ho_acc(EP_Elig, TaskA_d4) - ho_acc(EP_ShufElig, TaskA_d4)` | `+0.6192` | `[+0.5365, +0.7020]` | `[+0.5437, +0.6940]` | `+0.6275 [+0.4813, +0.7562]` | `20/20` | `1.91e-06` (`2/1048576`) | `7.63e-06` | `1.91e-06` | **PASS (+)** |
| `TC3` | `joint_acc(EP_SR, TaskB) - joint_acc(EP_NoElig, TaskB)` | `+0.6537` | `[+0.5296, +0.7779]` | `[+0.5375, +0.7648]` | `+0.6125 [+0.4650, +0.9263]` | `20/20` | `1.91e-06` (`2/1048576`) | `7.63e-06` | `1.91e-06` | **PASS (+)** |
| `TC4` | `mean_{d in {2,4,6}} [ho_acc(EP_Elig, TaskA_d) - ho_acc(EP_Elig_TraceZero, TaskA_d)]` | `+0.6133` | `[+0.5695, +0.6570]` | `[+0.5732, +0.6523]` | `+0.6250 [+0.5367, +0.7008]` | `20/20` | `1.91e-06` (`2/1048576`) | `7.63e-06` | `1.91e-06` | **PASS (+)** |

**Leave-One-Seed-Out (LOO) Stability:** `20/20` LOO cohorts confirm all four primary hypotheses (`TC1–TC4` max LOO Holm `p`: `TC1=1.53e-05`, `TC2=1.53e-05`, `TC3=1.53e-05`, `TC4=1.53e-05`).

## 5. Held-Out Performance Across All 5 Matched Arms + Causal Intervention (`n = 20` Fresh Seeds)

### 5.1 Task A (`TEMPORAL-2`, Single-Commit Distractor-Overwritten, `Delta = 4`, chance = `0.250`)

| Arm | Mean Held-Out Acc | SD | Student-t 95% CI | Median | Min / Max |
|---|---:|---:|---|---:|---|
| `EP_Elig` | `0.8465` | `0.1108` | `[0.7946, 0.8984]` | `0.8500` | `0.620 / 1.000` |
| `EP_SR` | `0.8650` | `0.1195` | `[0.8091, 0.9209]` | `0.8875` | `0.580 / 1.000` |
| `EP_NoElig` | `0.2117` | `0.1107` | `[0.1599, 0.2636]` | `0.1950` | `0.015 / 0.440` |
| `EP_ShufElig` | `0.2273` | `0.1652` | `[0.1499, 0.3046]` | `0.2400` | `0.000 / 0.575` |
| `BPTT_Ref` | `0.9688` | `0.0555` | `[0.9428, 0.9947]` | `1.0000` | `0.875 / 1.000` |
| `EP_Elig_TraceZero` | `0.2373` | `0.1366` | `[0.1733, 0.3012]` | `0.2500` | `0.020 / 0.535` |

### 5.2 Delay-Horizon Scaling (`Delta = 2, 4, 6`) & Physical Failure Boundary (`Delta = 16, 32`)

| Delay `Delta` | `gamma_e^Delta` | `EP_Elig` Mean ± SD | `EP_Elig_TraceZero` Mean ± SD | `EP_NoElig` Mean ± SD | `BPTT_Ref` Mean ± SD |
|---:|---:|---:|---:|---:|---:|
| `2` | `0.5625` | `0.8935 ± 0.0921` | `0.2427 ± 0.1193` | `0.2217 ± 0.0802` | `0.9812 ± 0.0458` |
| `4` | `0.3164` | `0.8465 ± 0.1108` | `0.2373 ± 0.1366` | `0.2117 ± 0.1107` | `0.9688 ± 0.0555` |
| `6` | `0.1780` | `0.8382 ± 0.1207` | `0.2585 ± 0.0979` | `0.2592 ± 0.1321` | `0.9625 ± 0.0588` |
| `16` (boundary) | `0.01002` | `0.7067 ± 0.1918` | `—` | `0.2420 ± 0.1226` | `—` |
| `32` (boundary) | `0.00010` | `0.2790 ± 0.0966` | `—` | `0.2495 ± 0.1001` | `—` |

### 5.3 Task B (`TEMPORAL-3`, Two-Hop Composed Delayed Credit, `Delta_1 = 4, Delta_2 = 4`, chance = `0.125`, Hop-2-only ceiling = `0.500`)

| Arm | Joint Acc (Mean ± SD) | Student-t 95% CI | Hop-1 Viability (chance `0.500`) | Hop-2 Cond Acc (chance `0.250`) |
|---|---:|---|---:|---:|
| `EP_Elig` | `0.6890 ± 0.1868` | `[0.6016, 0.7764]` | `0.7853 ± 0.1542` | `0.8740 ± 0.1330` |
| `EP_SR` | `0.8022 ± 0.1996` | `[0.7088, 0.8957]` | `0.9030 ± 0.1363` | `0.8783 ± 0.1385` |
| `EP_SR_matched_ge` | `0.8393 ± 0.1489` | `[0.7696, 0.9089]` | `0.9425 ± 0.1050` | `0.8910 ± 0.1235` |
| `EP_NoElig` | `0.1485 ± 0.1446` | `[0.0808, 0.2162]` | `0.5353 ± 0.2133` | `0.2447 ± 0.2263` |
| `EP_ShufElig` | `0.1195 ± 0.1446` | `[0.0518, 0.1872]` | `0.5407 ± 0.2174` | `0.2032 ± 0.2123` |
| `BPTT_Ref` | `0.9935 ± 0.0279` | `[0.9804, 1.0066]` | `1.0000 ± 0.0000` | `0.9935 ± 0.0279` |

**`EP_SR` Forward Successor-Operator Verification:** Learned Hop-2 value contrast `V_SR(viable) - V_SR(trap) = +1.1138 ± 0.4464`, tail SR Bellman MSE `= 0.0427`, exact 1-step zero-shot revaluation sign-flip `= 20/20` seeds.

### 5.4 Task B Long-Span Multi-Hop Dissociation Probe (`Delta_1 = 8, Delta_2 = 8`, total span = 18 steps)

| Arm | Long-Span Joint Acc (Mean ± SD) | Student-t 95% CI | Hop-1 Viability (Mean ± SD) |
|---|---:|---|---:|
| `EP_SR` | `0.7930 ± 0.2009` | `[0.6990, 0.8870]` | `0.9240 ± 0.1142` |
| `EP_SR_matched_ge` | `0.8088 ± 0.1789` | `[0.7250, 0.8925]` | `0.9155 ± 0.0960` |
| `EP_Elig` | `0.6125 ± 0.1850` | `[0.5259, 0.6991]` | `0.7198 ± 0.1862` |
| `EP_NoElig` | `0.1055 ± 0.1100` | `[0.0540, 0.1570]` | `0.5095 ± 0.2250` |
| `BPTT_Ref` | `0.9812 ± 0.0458` | `[0.9598, 1.0027]` | `1.0000 ± 0.0000` |

## 6. Pre-Specified Secondary Contrasts (BH & BY FDR Across 23 Contrasts)

| ID | Contrast | Mean Diff | Student-t 95% CI | `n_pos/n_nz` | Exact `2^20` `p` | BH `q` | BY `q` |
|---|---|---:|---|---:|---:|---:|---:|
| `S1_TaskA_SR_vs_NoElig` | Task A (d=4): EP_SR - EP_NoElig | `+0.6532` | `[+0.5911, +0.7154]` | `20/20` | `1.91e-06` | `3.13e-06` | `1.17e-05` |
| `S2_TaskA_SR_vs_ShufElig` | Task A (d=4): EP_SR - EP_ShufElig | `+0.6378` | `[+0.5532, +0.7223]` | `20/20` | `1.91e-06` | `3.13e-06` | `1.17e-05` |
| `S3_TaskA_Elig_vs_SR` | Task A (d=4): EP_Elig - EP_SR | `-0.0185` | `[-0.0526, +0.0156]` | `9/17` | `0.524612` | `0.524612` | `1.000000` |
| `S4_TaskA_BPTT_vs_Elig` | Task A (d=4): BPTT_Ref - EP_Elig (ceiling gap) | `+0.1223` | `[+0.0770, +0.1675]` | `17/17` | `1.53e-05` | `2.34e-05` | `8.74e-05` |
| `S5_TaskB_SR_vs_ShufElig` | Task B (4,4): EP_SR - EP_ShufElig | `+0.6827` | `[+0.5702, +0.7953]` | `20/20` | `1.91e-06` | `3.13e-06` | `1.17e-05` |
| `S6_TaskB_SR_vs_Elig` | Task B (4,4): EP_SR - EP_Elig | `+0.1133` | `[+0.0005, +0.2260]` | `14/18` | `0.029633` | `0.032455` | `0.121195` |
| `S6b_TaskB_SRmge_vs_Elig` | Task B (4,4): EP_SR(matched ge) - EP_Elig | `+0.1503` | `[+0.0401, +0.2604]` | `16/19` | `0.008232` | `0.009467` | `0.035352` |
| `S7_TaskB_Elig_vs_NoElig` | Task B (4,4): EP_Elig - EP_NoElig | `+0.5405` | `[+0.4170, +0.6640]` | `20/20` | `1.91e-06` | `3.13e-06` | `1.17e-05` |
| `S8_TaskB_BPTT_vs_SR` | Task B (4,4): BPTT_Ref - EP_SR (ceiling gap) | `+0.1913` | `[+0.0941, +0.2884]` | `19/20` | `5.72e-05` | `7.74e-05` | `0.000289` |
| `S9_TaskB_H1_SR_vs_NoElig` | Task B (4,4) Hop-1 Viability: EP_SR - EP_NoElig | `+0.3678` | `[+0.2413, +0.4942]` | `17/20` | `2.67e-05` | `3.84e-05` | `0.000143` |
| `S10_TaskB_H2_SR_vs_NoElig` | Task B (4,4) Hop-2 Cond Acc: EP_SR - EP_NoElig | `+0.6335` | `[+0.4988, +0.7682]` | `20/20` | `1.91e-06` | `3.13e-06` | `1.17e-05` |
| `S11_TaskBLong_SR_vs_Elig` | Task B Long (8,8): EP_SR - EP_Elig (multi-hop reset) | `+0.1805` | `[+0.0876, +0.2734]` | `16/19` | `0.000790` | `0.000956` | `0.003570` |
| `S11b_TaskBLong_SRmge_vs_Elig` | Task B Long (8,8): EP_SR(matched ge) - EP_Elig | `+0.1963` | `[+0.1087, +0.2838]` | `16/19` | `0.000267` | `0.000341` | `0.001274` |
| `S12_TaskBLong_SR_vs_NoElig` | Task B Long (8,8): EP_SR - EP_NoElig | `+0.6875` | `[+0.5729, +0.8021]` | `20/20` | `1.91e-06` | `3.13e-06` | `1.17e-05` |
| `S13_TaskBLong_Elig_vs_NoElig` | Task B Long (8,8): EP_Elig - EP_NoElig | `+0.5070` | `[+0.3958, +0.6182]` | `20/20` | `1.91e-06` | `3.13e-06` | `1.17e-05` |
| `S14_Horizon_d2_Elig_vs_NoElig` | Horizon d=2: EP_Elig - EP_NoElig | `+0.6718` | `[+0.6175, +0.7260]` | `20/20` | `1.91e-06` | `3.13e-06` | `1.17e-05` |
| `S15_Horizon_d6_Elig_vs_NoElig` | Horizon d=6: EP_Elig - EP_NoElig | `+0.5790` | `[+0.4903, +0.6677]` | `20/20` | `1.91e-06` | `3.13e-06` | `1.17e-05` |
| `S16_Horizon_d2_Elig_vs_TZ` | Horizon d=2: EP_Elig - EP_Elig_TraceZero | `+0.6507` | `[+0.5842, +0.7173]` | `20/20` | `1.91e-06` | `3.13e-06` | `1.17e-05` |
| `S17_Horizon_d4_Elig_vs_TZ` | Horizon d=4: EP_Elig - EP_Elig_TraceZero | `+0.6093` | `[+0.5443, +0.6742]` | `20/20` | `1.91e-06` | `3.13e-06` | `1.17e-05` |
| `S18_Horizon_d6_Elig_vs_TZ` | Horizon d=6: EP_Elig - EP_Elig_TraceZero | `+0.5797` | `[+0.5099, +0.6496]` | `20/20` | `1.91e-06` | `3.13e-06` | `1.17e-05` |
| `S19_Boundary_d16_Elig_vs_NoElig` | Boundary d=16: EP_Elig - EP_NoElig | `+0.4647` | `[+0.3632, +0.5663]` | `20/20` | `1.91e-06` | `3.13e-06` | `1.17e-05` |
| `S20_Boundary_d32_Elig_vs_NoElig` | Boundary d=32: EP_Elig - EP_NoElig (failure boundary) | `+0.0295` | `[-0.0025, +0.0615]` | `13/19` | `0.089298` | `0.093357` | `0.348623` |
| `S21_PassiveProbe_d4_t0_vs_td` | Passive-Carry Probe d=4: probe(t=0) - probe(t=4) | `+0.7508` | `[+0.7412, +0.7603]` | `20/20` | `1.91e-06` | `3.13e-06` | `1.17e-05` |

## 7. Equilibrium Settling, Branch-Continuation Guard, & Update Norm Diagnostics

| Condition / Arm | Mean Non-Conv Rate | Max Non-Conv Rate | Mean Branch-Guard Skips | Max Branch-Guard Skips | Mean Bond Update Norm |
|---|---:|---:|---:|---:|---:|
| `TaskA_d4_EP_Elig` | `3.30%` | `5.95%` | `1.8` | `5` | `0.02473` |
| `TaskA_d4_EP_SR` | `4.03%` | `9.17%` | `2.6` | `17` | `0.01695` |
| `TaskA_d4_EP_NoElig` | `3.28%` | `11.01%` | `0.5` | `3` | `0.00117` |
| `TaskA_d4_EP_ShufElig` | `2.57%` | `7.13%` | `0.8` | `4` | `0.01913` |
| `TaskA_d4_EP_Elig_TraceZero` | `2.31%` | `5.84%` | `1.1` | `5` | `0.00000` |
| `TaskB_EP_Elig` | `2.50%` | `7.68%` | `15.0` | `38` | `0.02032` |
| `TaskB_EP_SR` | `2.18%` | `4.30%` | `10.2` | `23` | `0.02879` |
| `TaskB_EP_NoElig` | `1.10%` | `4.43%` | `1.7` | `22` | `0.00121` |
| `TaskB_EP_ShufElig` | `1.04%` | `2.77%` | `4.7` | `13` | `0.00967` |

## 8. Full Per-Seed Table (`n = 20` Fresh Seeds `601–620`)

| Seed | `T1` Pass | A4 `EP_Elig` | A4 `EP_SR` | A4 `EP_NoElig` | A4 `EP_Shuf` | A4 `TraceZero` | A4 `BPTT` | B `EP_SR` | B `EP_Elig` | B `EP_NoElig` | B `EP_Shuf` | B `BPTT` | BL `EP_SR` | BL `EP_Elig` | `TC1` | `TC2` | `TC3` | `TC4` |
|---:|:---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `601` | OK | 1.000 | 1.000 | 0.185 | 0.370 | 0.250 | 1.000 | 0.975 | 0.715 | 0.045 | 0.125 | 1.000 | 0.485 | 0.655 | +0.815 | +0.630 | +0.930 | +0.720 |
| `602` | OK | 1.000 | 0.985 | 0.440 | 0.375 | 0.535 | 1.000 | 0.830 | 0.640 | 0.240 | 0.445 | 1.000 | 0.635 | 0.455 | +0.560 | +0.625 | +0.590 | +0.698 |
| `603` | OK | 0.850 | 0.945 | 0.205 | 0.575 | 0.320 | 1.000 | 0.625 | 0.625 | 0.000 | 0.000 | 0.995 | 0.670 | 0.320 | +0.645 | +0.275 | +0.625 | +0.485 |
| `604` | OK | 0.885 | 0.875 | 0.250 | 0.500 | 0.190 | 1.000 | 0.775 | 0.480 | 0.355 | 0.125 | 1.000 | 0.940 | 0.375 | +0.635 | +0.385 | +0.420 | +0.715 |
| `605` | OK | 0.965 | 1.000 | 0.125 | 0.130 | 0.275 | 1.000 | 0.975 | 0.745 | 0.025 | 0.000 | 1.000 | 1.000 | 0.765 | +0.840 | +0.835 | +0.950 | +0.608 |
| `606` | OK | 0.750 | 0.750 | 0.220 | 0.000 | 0.380 | 0.875 | 0.990 | 0.535 | 0.005 | 0.375 | 1.000 | 0.740 | 0.740 | +0.530 | +0.750 | +0.985 | +0.517 |
| `607` | OK | 0.860 | 1.000 | 0.330 | 0.000 | 0.250 | 1.000 | 0.925 | 0.565 | 0.000 | 0.000 | 1.000 | 0.990 | 0.560 | +0.530 | +0.860 | +0.925 | +0.733 |
| `608` | OK | 0.740 | 0.900 | 0.090 | 0.250 | 0.255 | 1.000 | 0.325 | 0.935 | 0.010 | 0.250 | 1.000 | 0.680 | 0.535 | +0.650 | +0.490 | +0.315 | +0.543 |
| `609` | OK | 0.795 | 0.765 | 0.170 | 0.250 | 0.050 | 1.000 | 1.000 | 1.000 | 0.005 | 0.245 | 0.875 | 1.000 | 0.945 | +0.625 | +0.545 | +0.995 | +0.668 |
| `610` | OK | 0.750 | 0.740 | 0.380 | 0.390 | 0.380 | 0.875 | 0.740 | 0.630 | 0.260 | 0.000 | 1.000 | 0.445 | 0.475 | +0.370 | +0.360 | +0.480 | +0.457 |
| `611` | OK | 0.750 | 0.760 | 0.155 | 0.000 | 0.090 | 1.000 | 0.705 | 0.470 | 0.125 | 0.000 | 1.000 | 0.750 | 0.600 | +0.595 | +0.750 | +0.580 | +0.647 |
| `612` | OK | 0.955 | 0.930 | 0.105 | 0.070 | 0.155 | 1.000 | 0.985 | 0.855 | 0.000 | 0.000 | 1.000 | 1.000 | 0.985 | +0.850 | +0.885 | +0.985 | +0.640 |
| `613` | OK | 0.780 | 0.945 | 0.415 | 0.325 | 0.405 | 1.000 | 0.530 | 0.360 | 0.210 | 0.250 | 1.000 | 0.730 | 0.360 | +0.365 | +0.455 | +0.320 | +0.443 |
| `614` | OK | 0.870 | 0.865 | 0.245 | 0.065 | 0.240 | 1.000 | 0.445 | 0.755 | 0.310 | 0.000 | 1.000 | 0.945 | 0.490 | +0.625 | +0.805 | +0.135 | +0.608 |
| `615` | OK | 1.000 | 1.000 | 0.250 | 0.225 | 0.295 | 1.000 | 0.985 | 0.750 | 0.420 | 0.000 | 1.000 | 0.910 | 0.810 | +0.750 | +0.775 | +0.565 | +0.708 |
| `616` | OK | 0.850 | 0.735 | 0.145 | 0.250 | 0.150 | 0.875 | 0.950 | 0.960 | 0.130 | 0.140 | 1.000 | 0.990 | 0.750 | +0.705 | +0.600 | +0.820 | +0.722 |
| `617` | OK | 0.805 | 0.860 | 0.160 | 0.230 | 0.040 | 0.875 | 0.870 | 0.705 | 0.000 | 0.090 | 1.000 | 0.955 | 0.735 | +0.645 | +0.575 | +0.870 | +0.610 |
| `618` | OK | 0.985 | 0.920 | 0.225 | 0.290 | 0.345 | 1.000 | 0.845 | 0.945 | 0.220 | 0.030 | 1.000 | 0.980 | 0.605 | +0.760 | +0.695 | +0.625 | +0.647 |
| `619` | OK | 0.620 | 0.580 | 0.125 | 0.165 | 0.120 | 0.875 | 0.920 | 0.700 | 0.320 | 0.315 | 1.000 | 0.495 | 0.590 | +0.495 | +0.455 | +0.600 | +0.510 |
| `620` | OK | 0.720 | 0.745 | 0.015 | 0.085 | 0.020 | 1.000 | 0.650 | 0.410 | 0.290 | 0.000 | 1.000 | 0.520 | 0.500 | +0.705 | +0.635 | +0.360 | +0.585 |

## 9. Pre-Registration Lock, Determinism, & SHA-256 Provenance

- **Determinism (`seed 601`, `python3` vs `python3 -O` vs `results_d411.json`):** `opt0_vs_res=0.0`, `opt1_vs_res=0.0`, `opt0_vs_opt1=0.0`
- **Locked Artifact SHA-256 Manifest:**
```text
cc3bf87af31621f0e058c79b48357edd52a83def6364fc5aee0ed63aafa7e447  temporal_credit_tasks.py
1c052169ac65bf6d10d4bcf86bb7e1ea882e77b3fd06cfd10ff49d689ee492a7  oscillator_credit_engine.py
e7cd48a3c81d7028f0201cbfffc7bf4ea913a158d52fade42107b2e402a47d4b  dev_sweep_d411.py
430b54a22d4464a2e9af6715099c55ce3e70aa89091e79648b735f2a542a0c3d  run_d411_temporal_credit.py
097987365787f0971fa366169be4f21d2d0ec21104e79c464521f7e5b98b8a73  dev_sweep_d411.json
8a14c960d831161e4fbda2ba10f171abcdbc5c8637ab3be3cb9feb97fc951496  PREREG_LOCK.json
e2928833d5de13cbe563f8bbb3312ee6185e7ea9398c1ab7e01b12d33a516309  results_d411.json
```

