# Wave 6 Track 6C (`d411_delayed_temporal_credit` — Confirmatory Cohort v3): Coupled-Oscillator Commit-Slot Delayed Temporal Credit

- **Claim:** `LM-TEMPORAL-CREDIT` (`TEMPORAL-1`, `TEMPORAL-2`, `TEMPORAL-3`)
- **Pre-Registered Verdict (Confirmatory Cohort v3):** **`FALSIFIED`**
- **Confirmatory Cohort:** `n = 20` brand-new independent fresh seeds (`621–640`), strictly disjoint from symmetric dev calibration seeds (`101–105`) AND from archived Exploratory Cohort v2 (`601–620`).
- **Provenance:** Locked `2026-11-27T10:04:10Z` (hashing ALL 7 locked artifacts including `generate_report.py` and `AMENDMENT_v1_v2.json`) → Started `2026-11-27T10:04:11Z` → Finished `2026-11-27T10:44:16Z` (elapsed `2405.2s` on 1 single-threaded CPU; `sys.flags.optimize = 0`). **Zero post-lock edits or deviations.**
- **Honest Mechanistic Framing:** The organism consists of a **reciprocal `U(1)` coupled-oscillator physical body** paired with a **digital forward three-factor controller** (commit-gated per-bond eligibility traces `e_ij`, commit-slot sensory boundary latch `z`, and in `EP_SR` a linear forward successor-representation critic `M_SR, w_R`), with **ZERO reverse-time traversal** and **ZERO trajectory tape**. `BPTT_Ref` is strictly a **non-physical recurrent reference** (NOT an organism claim and NOT a same-substrate ceiling; the same-substrate immediate-reward ceiling is `EP_Elig` at `Delta = 0`).

## 1. Physical Architecture, Controller Accounting, & Frozen Hyperparameters

All EP arms share the exact same `22`-oscillator (`N_in=6, N_hid=12, N_out=4`) layered reciprocal Kuramoto body (`P_body = 144` symmetric bonds: `IN<->HID=72, HID<->OUT=48, IN<->OUT=24`; `alpha_anchor=0.95`, `W_max=0.95`, `w_decay=0.0005` applied strictly **once per episode** across ALL arms, `prod_beta=0.002`, `T_act=0.5`). `g_commit` is explicitly disclosed as a **harness-provided decision-timing gate** (`living_mind.json` `agency_gate` port); distractor interference without this gate is measured directly by `EP_Elig_Ungated`.

| Arm | Physical Body? | Reverse Traversal? | Body Params | Controller Params | Total Params | Frozen Hyperparameters (from Dev `101–105`) |
|---|---|---|---:|---:|---:|---|
| `EP_Elig` | Yes | Zero (forward-local) | 144 | 1 | 145 | `lr=0.03`, `gamma_e=0.75`, `t_act=0.5` |
| `EP_SR` | Yes | Zero (forward-local) | 144 | 156 | 300 | `lr=0.02`, `gamma_e=0.8`, `t_act=0.5`, `gamma_sr=0.95`, `alpha_sr_m=0.14`, `alpha_sr_r=0.14` |
| `EP_TD_noSR` | Yes | Zero (forward-local) | 144 | 12 | 156 | `lr=0.02`, `gamma_e=0.8`, `t_act=0.5`, `gamma_sr=0.95`, `alpha_sr_m=0.14`, `alpha_sr_r=0.14` |
| `EP_SR_ShufCritic` | Yes | Zero (forward-local) | 144 | 156 | 300 | `lr=0.02`, `gamma_e=0.8`, `t_act=0.5`, `gamma_sr=0.95`, `alpha_sr_m=0.14`, `alpha_sr_r=0.14` |
| `EP_NoElig` | Yes | Zero (forward-local) | 144 | 1 | 145 | `lr=0.03`, `gamma_e=0.75`, `t_act=0.5` |
| `EP_NoElig_a0` | Yes | Zero (forward-local) | 144 | 1 | 145 | `lr=0.03`, `gamma_e=0.75`, `t_act=0.5` |
| `EP_ShufElig` | Yes | Zero (forward-local) | 144 | 1 | 145 | `lr=0.03`, `gamma_e=0.75`, `t_act=0.5` |
| `EP_Elig_TraceZero` | Yes | Zero (forward-local) | 144 | 1 | 145 | `lr=0.03`, `gamma_e=0.75`, `t_act=0.5` |
| `EP_Elig_Ungated` | Yes | Zero (forward-local) | 144 | 1 | 145 | `lr=0.03`, `gamma_e=0.75`, `t_act=0.5` |
| `BPTT_Ref` | No (RNN Ref) | Yes (BPTT tape) | 144 | 0 | 144 | `lr=0.05`, `val_coef=0.5`, `grad_clip=5.0` |

Note on dev grid edges (`dev_sweep_d411.json`, `101–105`, 9 symmetric configs per tuned arm): `EP_Elig` selected `gamma_e=0.75` (lower edge of `{0.75, 0.80, 0.85}`), `EP_SR` selected `lr=0.02` (lower edge of `{0.02, 0.03, 0.045}`), and `BPTT_Ref` selected `lr=0.05` (upper edge of `{0.015, 0.03, 0.05}`). Sensitivity to `gamma_e` is directly quantified via `EP_Elig_g090`, `EP_Elig_g1`, and `EP_SR_matched_ge`.

## 2. Rung `TEMPORAL-1` Exactness Gate (Non-Crashing, All 4 Actions, `T=0.50`, Init & Trained `W`)

| Verification Check | Threshold | Random-Init `W0` (`n=20` Confirmatory) | Trained Final `W` (`EP_Elig`, `n=20`) | Status (Init / Trained) |
|---|---|---|---|---|
| Direct Cost `C_a(theta*)` Centered EP vs FD (all 4 actions) | `cos >= 0.9999`, `rel <= 1e-3` | min `cos=0.999997684`, max `rel=1.04e-02` | min `cos=0.999999283`, max `rel=2.13e-03` | FAIL (19/20) / PARTIAL (19/20) |
| Boltzmann Score `log P(a|theta*)` Centered EP vs FD (all 4 actions) | `cos >= 0.9999`, `rel <= 1e-3` | min `cos=0.999994904`, max `rel=9.28e-03` | min `cos=0.999999297`, max `rel=2.00e-03` | FAIL (19/20) / PARTIAL (19/20) |
| Non-Stationary Perturbed Probe → Production Settle (`tol=1e-5`) | `cos_prod >= 0.99` | init `||g||=1.603`, 10-step `cos=0.9059`, prod min `cos=0.999405` | init `||g||=1.884`, 10-step `cos=0.9253`, prod med `cos=0.999981` (min `0.984459`) | PASS (20/20) / (19/20) |
| Discriminating Mutation 1: Uncentered Contrast (drop `p_bar`) | breaks parity (`cos < 0.99`) | mean `cos=0.7277`, mean `rel=0.924` | mean `cos=0.7757`, mean `rel=2.479` | Discriminating |
| Discriminating Mutation 2: Wrong Action (`(a+1) mod 4`) | breaks parity | mean `cos=-0.0336` | mean `cos=-0.2981` | Discriminating |
| Discriminating Mutation 3: Permuted Bonds | breaks parity | mean `cos=+0.0353` | mean `cos=+0.0035` | Discriminating |
| Operational Lean `antisymmetric_scalar_debt` (sin-trace vs cos-EP update) | `max|sym(sin)|<=1e-15`, `||sym(cos)||>1e-3` | `max|sym(sin)|=0.0e+00`, `min||sym(cos)||=2.198` | `max|sym(sin)|=0.0e+00`, `min||sym(cos)||=0.731` | PASS (20/20) / (20/20) |
| `BPTT_Ref` Reverse-Mode Gradcheck (seed 621) | `cos >= 0.999999`, `rel <= 1e-5` | `cos=1.000000000000`, `rel=8.42e-10` | — | PASS |

## 3. Fast-Phase Erasure on Actual Trained Oscillator Bodies (`Delta in {1, 2, 4, 6}`, `n = 20`)

Note: `Delta = 1` has **zero distractors** (only the neutral blank outcome slot `BLANK_PHASE`), explicitly isolating blank-attractor contraction from distractor overwriting (`Delta = 2, 4, 6`).

| Delay `Delta` (`n_dist`) | Trained `EP_Elig` `t=0` Probe | Trained `EP_Elig` `t=Delta` Probe | Trained `EP_Elig` `tdelta_phasor_std` | Trained `EP_NoElig` `t=0` Probe | Trained `EP_NoElig` `t=Delta` Probe | Trained `EP_NoElig` `tdelta_phasor_std` |
|---:|---:|---:|---:|---:|---:|---:|
| `1` (`0`) | `0.9995 ± 0.0015` | `0.4975 ± 0.1530` | `0.10411` | `0.9980 ± 0.0041` | `0.2845 ± 0.0792` | `0.00004` |
| `2` (`1`) | `0.9992 ± 0.0024` | `0.2497 ± 0.0272` | `0.10594` | `0.9995 ± 0.0015` | `0.2467 ± 0.0157` | `0.00005` |
| `4` (`3`) | `0.9998 ± 0.0011` | `0.2568 ± 0.0273` | `0.10627` | `0.9992 ± 0.0024` | `0.2522 ± 0.0085` | `0.00005` |
| `6` (`5`) | `0.9988 ± 0.0022` | `0.2455 ± 0.0221` | `0.10605` | `0.9995 ± 0.0022` | `0.2505 ± 0.0036` | `0.00005` |

## 4. Pre-Registered Primary Holm-Bonferroni Family (`TC1–TC4`, `m = 4`, `n = 20` Confirmatory Seeds `621–640`)

| ID | Contrast | Mean Diff | Student-t 95% CI | Boot 95% CI | Median [IQR] | `n_pos/n_nz` | Exact `2^{n_nz}` DP `p` | Holm `p` (`m=4`) | Sign `p` | Wilcoxon (`method`) | Verdict |
|---|---|---:|---|---|---|---:|---:|---:|---:|---|---|
| `TC1` | `ho_acc(EP_Elig, TaskA_d4) - ho_acc(EP_NoElig, TaskA_d4)` | `+0.5673` | `[+0.4705, +0.6640]` | `[+0.4808, +0.6555]` | `+0.5550 [+0.4238, +0.6987]` | `20/20` | `1.91e-06` (`2/1048576`) | `7.63e-06` | `1.91e-06` | `1.91e-06` (`exact`) | **PASS (+)** |
| `TC2` | `ho_acc(EP_Elig, TaskA_d4) - ho_acc(EP_ShufElig, TaskA_d4)` | `+0.5690` | `[+0.4876, +0.6504]` | `[+0.4945, +0.6415]` | `+0.6200 [+0.4175, +0.7213]` | `20/20` | `1.91e-06` (`2/1048576`) | `7.63e-06` | `1.91e-06` | `8.84e-05` (`approx`) | **PASS (+)** |
| `TC3` | `joint_acc(EP_SR, TaskB) - joint_acc(EP_NoElig, TaskB)` | `+0.6822` | `[+0.5931, +0.7714]` | `[+0.6005, +0.7615]` | `+0.7225 [+0.5775, +0.8000]` | `20/20` | `1.91e-06` (`2/1048576`) | `7.63e-06` | `1.91e-06` | `8.84e-05` (`approx`) | **PASS (+)** |
| `TC4` | `mean_{d in {2,4,6}} [ho_acc(EP_Elig, TaskA_d) - ho_acc(EP_Elig_TraceZero, TaskA_d)]` | `+0.5710` | `[+0.5075, +0.6345]` | `[+0.5122, +0.6284]` | `+0.5392 [+0.4908, +0.6462]` | `20/20` | `1.91e-06` (`2/1048576`) | `7.63e-06` | `1.91e-06` | `1.91e-06` (`exact`) | **PASS (+)** |

**Leave-One-Seed-Out (LOO) Robustness:** `20/20` LOO subsets confirm all four contrasts (note: when `n_pos = 20/20`, every 19-seed subset sits at the exact `2^-18` rank floor; min LOO means: `TC1=+0.5479`, `TC2=+0.5561`, `TC3=+0.6663`, `TC4=+0.5561`).

## 5. Held-Out Performance Across All Primary, Control, & Isolating Arms (`n = 20` Confirmatory Seeds `621–640`)

### 5.1 Task A (`TEMPORAL-2`, `Delta = 4`, chance = `0.250`) + Same-Substrate `Delta = 0` Ceiling & `kappa` Dose-Response

| Arm | Role | Mean Held-Out Acc | SD | Student-t 95% CI | Median | Min / Max |
|---|---|---:|---:|---|---:|---|
| `EP_Elig (Delta=0)` | Same-substrate immediate-reward ceiling | `0.8542` | `0.1128` | `[0.8015, 0.9070]` | `0.8575` | `0.640 / 1.000` |
| `EP_Elig` | Primary (`kappa=1.0`, commit-gated) | `0.8458` | `0.1370` | `[0.7816, 0.9099]` | `0.8750` | `0.515 / 1.000` |
| `EP_SR` | Commit-gated + linear SR critic | `0.8380` | `0.1381` | `[0.7734, 0.9026]` | `0.8650` | `0.500 / 1.000` |
| `EP_Elig_Ungated` | Ungated (writes trace on every distractor settle) | `0.6472` | `0.1641` | `[0.5704, 0.7241]` | `0.6850` | `0.295 / 0.880` |
| `EP_Elig_Kappa050` | Mid-delay dose-response (`kappa=0.50`) | `0.8320` | `0.1457` | `[0.7638, 0.9002]` | `0.8650` | `0.555 / 0.990` |
| `EP_Elig_Kappa025` | Mid-delay dose-response (`kappa=0.25`) | `0.8310` | `0.1286` | `[0.7708, 0.8912]` | `0.8500` | `0.530 / 0.985` |
| `EP_Elig_TraceZero` | Mid-delay trace zeroed (`kappa=0.00`) | `0.2947` | `0.1419` | `[0.2283, 0.3612]` | `0.3075` | `0.005 / 0.600` |
| `EP_NoElig` | Outcome-slot 1-step EP (passive argmax) | `0.2785` | `0.1521` | `[0.2073, 0.3497]` | `0.2900` | `0.000 / 0.575` |
| `EP_NoElig_a0` | Outcome-slot 1-step EP (committed `a_0`) | `0.2633` | `0.1451` | `[0.1954, 0.3311]` | `0.2600` | `0.045 / 0.610` |
| `EP_ShufElig` | Magnitude-matched misaligned outcome null | `0.2767` | `0.0938` | `[0.2329, 0.3206]` | `0.2700` | `0.125 / 0.480` |
| `BPTT_Ref` | Non-physical recurrent reference (144 params) | `0.9625` | `0.0714` | `[0.9291, 0.9959]` | `1.0000` | `0.750 / 1.000` |

### 5.2 Delay-Horizon Curve (`Delta = 2, 4, 6`) & Trace-Attenuation Boundary (`Delta = 16, 32`, `gamma_e in {0.75, 0.90, 1.00}`)

| Delay `Delta` | `0.75^Delta` | `EP_Elig (ge=0.75)` | `EP_Elig (ge=0.90)` | `EP_Elig (ge=1.00)` | `EP_Elig_TraceZero` | `EP_NoElig` | `BPTT_Ref` |
|---:|---:|---:|---:|---:|---:|---:|---:|
| `2` | `0.5625` | `0.8627 ± 0.1286` | `—` | `—` | `0.2463 ± 0.1687` | `0.2382 ± 0.1456` | `0.9500 ± 0.0942` |
| `4` | `0.3164` | `0.8458 ± 0.1370` | `—` | `—` | `0.2947 ± 0.1419` | `0.2785 ± 0.1521` | `0.9625 ± 0.0714` |
| `6` | `0.1780` | `0.8305 ± 0.1252` | `—` | `—` | `0.2850 ± 0.1469` | `0.3135 ± 0.1351` | `0.9627 ± 0.0814` |
| `16` | `0.01002` | `0.6757 ± 0.1575` | `—` | `—` | `—` | `0.2533 ± 0.1304` | `—` |
| `32` | `0.00010` | `0.2445 ± 0.1605` | `0.8160 ± 0.1532` | `0.8595 ± 0.1417` | `—` | `0.2263 ± 0.1616` | `—` |

### 5.3 Task B (`TEMPORAL-3`, Two-Hop `Delta_1=4, Delta_2=4`, outcome at `t=10`, chance = `0.125`, Hop-2-only ceiling = `0.500`)

| Arm | Joint Acc (Mean ± SD) | Student-t 95% CI | Hop-1 Viability (chance `0.500`) | Hop-2 Cond Acc (chance `0.250`; valid `n`) |
|---|---:|---|---:|---:|
| `EP_SR` | `0.7715 ± 0.2033` | `[0.6764, 0.8666]` | `0.9265 ± 0.1275` | `0.8262 ± 0.1751` |
| `EP_SR_matched_ge` | `0.7973 ± 0.1489` | `[0.7276, 0.8669]` | `0.9510 ± 0.0696` | `0.8396 ± 0.1504` |
| `EP_TD_noSR` | `0.7965 ± 0.1469` | `[0.7278, 0.8652]` | `0.9140 ± 0.0812` | `0.8732 ± 0.1477` |
| `EP_Elig` | `0.8062 ± 0.1363` | `[0.7424, 0.8701]` | `0.8865 ± 0.1333` | `0.9116 ± 0.0867` |
| `EP_Elig_g1` | `0.7830 ± 0.1640` | `[0.7062, 0.8598]` | `0.9190 ± 0.1296` | `0.8578 ± 0.1525` |
| `EP_SR_ShufCritic` | `0.1017 ± 0.1365` | `[0.0379, 0.1656]` | `0.4660 ± 0.1716` | `0.1998 ± 0.2290` |
| `EP_NoElig` | `0.0893 ± 0.0924` | `[0.0460, 0.1325]` | `0.4850 ± 0.2483` | `0.1787 ± 0.1711 (n=19)` |
| `EP_ShufElig` | `0.0897 ± 0.1336` | `[0.0272, 0.1523]` | `0.4877 ± 0.2110` | `0.1737 ± 0.2217` |
| `BPTT_Ref` | `0.9620 ± 0.0819` | `[0.9237, 1.0003]` | `1.0000 ± 0.0000` | `0.9620 ± 0.0819` |

### 5.4 Task B Long-Span Multi-Hop Dissociation (`Delta_1=8, Delta_2=8`, outcome at `t=18`)

| Arm | Long-Span Joint Acc (Mean ± SD) | Student-t 95% CI | Hop-1 Viability (Mean ± SD) |
|---|---:|---|---:|
| `EP_SR` | `0.7650 ± 0.1964` | `[0.6731, 0.8569]` | `0.9197 ± 0.1327` |
| `EP_SR_matched_ge` | `0.7997 ± 0.1567` | `[0.7264, 0.8731]` | `0.9263 ± 0.0966` |
| `EP_TD_noSR` | `0.7530 ± 0.2250` | `[0.6477, 0.8583]` | `0.9405 ± 0.0958` |
| `EP_Elig` | `0.6207 ± 0.2006` | `[0.5269, 0.7146]` | `0.6975 ± 0.2078` |
| `EP_Elig_g1` | `0.7495 ± 0.1609` | `[0.6742, 0.8248]` | `0.9100 ± 0.1112` |
| `EP_NoElig` | `0.0838 ± 0.0711` | `[0.0505, 0.1170]` | `0.4597 ± 0.2251` |
| `BPTT_Ref` | `0.9998 ± 0.0011` | `[0.9992, 1.0003]` | `1.0000 ± 0.0000` |

### 5.5 Non-Tautological Dayan (1993) Successor-Representation Revaluation Probe (`n = 20`)

After freezing learned `M_SR` and parallel model-free Hop-1 critic `w_MF`, ONLY `w_R` was retrained on 400 Hop-2-only observations with flipped reward signs (`viable -> -1`, `trap -> +1`, zero Hop-1 transitions):
- Learned Hop-2 value separation before flip: `V_SR(viable) - V_SR(trap) = +1.2477 ± 0.7254`, tail SR Bellman MSE `= 0.0377`.
- **`EP_SR` Hop-1 value (`w_R^T M_SR z_1`):** `+0.3563` → `-0.4976` (shift **`-0.8538 ± 0.3749`**; flipped positive→negative on **`19/20`** seeds!).
- **Model-free Hop-1 critic (`w_MF^T z_1`):** shift `= +0.0000` (identically zero without re-experiencing Hop-1 transitions).
- **`M = I` ablation (`w_R^T z_1`):** shift `= -0.0493 ± 0.0903` (zero successor projection).

## 6. Pre-Registered Secondary Contrasts (BH & BY FDR Across 40 Contrasts)

| ID | Contrast | Mean Diff | Student-t 95% CI | `n_pos/n_nz` | Exact `2^{n_nz}` DP `p` | BH `q` | BY `q` |
|---|---|---:|---|---:|---:|---:|---:|
| `S1_A4_Elig_vs_NoElig_a0` | Task A (d=4): EP_Elig - EP_NoElig_a0 (committed a0 passive carry) | `+0.5825` | `[+0.4831, +0.6819]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.47e-06` | `1.48e-05` |
| `S2_A4_Elig_vs_Ungated` | Task A (d=4): EP_Elig - EP_Elig_Ungated (commit-gate isolation) | `+0.1985` | `[+0.1141, +0.2829]` | `19/20` | `2.10e-05` (`22/1048576`) | `3.23e-05` | `0.000138` |
| `S3_A4_Ungated_vs_NoElig` | Task A (d=4): EP_Elig_Ungated - EP_NoElig | `+0.3688` | `[+0.2659, +0.4716]` | `19/20` | `3.81e-06` (`4/1048576`) | `6.36e-06` | `2.72e-05` |
| `S4_A_Delta0_vs_d4_Elig` | Task A Same-Substrate Delay Cost: EP_Elig(d=0) - EP_Elig(d=4) | `+0.0085` | `[-0.0321, +0.0491]` | `9/18` | `0.646873` (`169574/262144`) | `0.718748` | `1.000000` |
| `S5_A4_SR_vs_NoElig` | Task A (d=4): EP_SR - EP_NoElig | `+0.5595` | `[+0.4570, +0.6620]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.47e-06` | `1.48e-05` |
| `S6_A4_SR_vs_ShufElig` | Task A (d=4): EP_SR - EP_ShufElig | `+0.5613` | `[+0.4751, +0.6474]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.47e-06` | `1.48e-05` |
| `S7_A4_Elig_vs_SR` | Task A (d=4): EP_Elig - EP_SR | `+0.0078` | `[-0.0335, +0.0490]` | `8/15` | `0.793335` (`25996/32768`) | `0.819353` | `1.000000` |
| `S8_A4_BPTT_vs_Elig` | Task A (d=4): BPTT_Ref - EP_Elig (non-physical ref gap) | `+0.1167` | `[+0.0632, +0.1703]` | `17/18` | `0.000114` (`30/262144`) | `0.000163` | `0.000699` |
| `S9_A4_Kappa050_vs_000` | Task A (d=4) Dose-Response: kappa=0.50 - kappa=0.00 | `+0.5372` | `[+0.4406, +0.6339]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.47e-06` | `1.48e-05` |
| `S10_A4_Kappa100_vs_025` | Task A (d=4) Dose-Response: kappa=1.00 - kappa=0.25 | `+0.0148` | `[-0.0267, +0.0562]` | `12/19` | `0.400925` (`210200/524288`) | `0.485969` | `1.000000` |
| `S11_B_SR_vs_ShufElig` | Task B (4,4): EP_SR - EP_ShufElig | `+0.6817` | `[+0.5768, +0.7867]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.47e-06` | `1.48e-05` |
| `S12_B_SR_vs_SRShufCritic` | Task B (4,4): EP_SR - EP_SR_ShufCritic (300-param matched null) | `+0.6698` | `[+0.5680, +0.7715]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.47e-06` | `1.48e-05` |
| `S13_B_SR_vs_TDnoSR` | Task B (4,4): EP_SR - EP_TD_noSR (M_sr isolation) | `-0.0250` | `[-0.1287, +0.0787]` | `6/19` | `0.508823` (`266770/524288`) | `0.581512` | `1.000000` |
| `S14_B_SR_vs_Elig` | Task B (4,4): EP_SR - EP_Elig | `-0.0348` | `[-0.1036, +0.0341]` | `6/18` | `0.298172` (`78164/262144`) | `0.384738` | `1.000000` |
| `S15_B_SRmge_vs_Elig` | Task B (4,4): EP_SR(matched ge) - EP_Elig | `-0.0090` | `[-0.0708, +0.0528]` | `13/20` | `0.491610` (`515490/1048576`) | `0.578364` | `1.000000` |
| `S16_B_SR_vs_Elig_g1` | Task B (4,4): EP_SR - EP_Elig(gamma_e=1.0) | `-0.0115` | `[-0.1283, +0.1053]` | `9/20` | `0.805201` (`844314/1048576`) | `0.819353` | `1.000000` |
| `S17_B_Elig_vs_NoElig` | Task B (4,4): EP_Elig - EP_NoElig | `+0.7170` | `[+0.6541, +0.7799]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.47e-06` | `1.48e-05` |
| `S18_B_BPTT_vs_SR` | Task B (4,4): BPTT_Ref - EP_SR (non-physical ref gap) | `+0.1905` | `[+0.0881, +0.2929]` | `18/20` | `0.000162` (`170/1048576`) | `0.000224` | `0.000957` |
| `S19_B_H1_SR_vs_NoElig` | Task B (4,4) Hop-1 Viability: EP_SR - EP_NoElig | `+0.4415` | `[+0.3055, +0.5775]` | `19/20` | `5.72e-06` (`6/1048576`) | `9.16e-06` | `3.92e-05` |
| `S20_B_H2_SR_vs_NoElig` | Task B (4,4) Hop-2 Cond Acc: EP_SR - EP_NoElig | `+0.6525` | `[+0.5477, +0.7573]` | `19/19` | `3.81e-06` (`2/524288`) | `6.36e-06` | `2.72e-05` |
| `S21_BL_SR_vs_Elig` | Task B Long (8,8): EP_SR - EP_Elig | `+0.1442` | `[+0.0362, +0.2523]` | `14/19` | `0.011173` (`5858/524288`) | `0.014898` | `0.063740` |
| `S22_BL_SRmge_vs_Elig` | Task B Long (8,8): EP_SR(matched ge) - EP_Elig | `+0.1790` | `[+0.0962, +0.2618]` | `17/19` | `2.67e-05` (`14/524288`) | `3.96e-05` | `0.000169` |
| `S23_BL_SR_vs_TDnoSR` | Task B Long (8,8): EP_SR - EP_TD_noSR | `+0.0120` | `[-0.0760, +0.1000]` | `10/20` | `0.819353` (`859154/1048576`) | `0.819353` | `1.000000` |
| `S24_BL_SR_vs_Elig_g1` | Task B Long (8,8): EP_SR - EP_Elig(gamma_e=1.0) | `+0.0155` | `[-0.0927, +0.1237]` | `10/20` | `0.763039` (`800104/1048576`) | `0.819353` | `1.000000` |
| `S25_BL_SR_vs_NoElig` | Task B Long (8,8): EP_SR - EP_NoElig | `+0.6813` | `[+0.5923, +0.7702]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.47e-06` | `1.48e-05` |
| `S26_Reval_SR_vs_MF` | SR Revaluation Shift (Dayan 1993): (-Delta V_SR) - (-Delta V_MF) | `+0.8538` | `[+0.6784, +1.0293]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.47e-06` | `1.48e-05` |
| `S27_Reval_SR_vs_noSR` | SR Revaluation Shift (M_sr vs M=I): (-Delta V_SR) - (-Delta V_noSR) | `+0.8045` | `[+0.6028, +1.0062]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.47e-06` | `1.48e-05` |
| `S28_Hor_d2_Elig_vs_NoE` | Horizon d=2: EP_Elig - EP_NoElig | `+0.6245` | `[+0.5447, +0.7043]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.47e-06` | `1.48e-05` |
| `S29_Hor_d6_Elig_vs_NoE` | Horizon d=6: EP_Elig - EP_NoElig | `+0.5170` | `[+0.4371, +0.5969]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.47e-06` | `1.48e-05` |
| `S30_Hor_d2_Elig_vs_TZ` | Horizon d=2: EP_Elig - EP_Elig_TraceZero | `+0.6165` | `[+0.5239, +0.7091]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.47e-06` | `1.48e-05` |
| `S31_Hor_d4_Elig_vs_TZ` | Horizon d=4: EP_Elig - EP_Elig_TraceZero | `+0.5510` | `[+0.4598, +0.6422]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.47e-06` | `1.48e-05` |
| `S32_Hor_d6_Elig_vs_TZ` | Horizon d=6: EP_Elig - EP_Elig_TraceZero | `+0.5455` | `[+0.4543, +0.6367]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.47e-06` | `1.48e-05` |
| `S33_Bnd_d16_Elig_vs_NoE` | Attenuation Boundary d=16 (ge=0.75): EP_Elig - EP_NoElig | `+0.4225` | `[+0.3413, +0.5037]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.47e-06` | `1.48e-05` |
| `S34_Bnd_d32_Elig_vs_NoE` | Attenuation Boundary d=32 (ge=0.75): EP_Elig - EP_NoElig | `+0.0182` | `[-0.0143, +0.0508]` | `12/17` | `0.346634` (`45434/131072`) | `0.433292` | `1.000000` |
| `S35_Bnd_d32_g090_vs_g075` | Boundary Shift d=32: EP_Elig(ge=0.90) - EP_Elig(ge=0.75) | `+0.5715` | `[+0.4753, +0.6677]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.47e-06` | `1.48e-05` |
| `S36_Bnd_d32_g100_vs_g075` | Boundary Flat d=32: EP_Elig(ge=1.00) - EP_Elig(ge=0.75) | `+0.6150` | `[+0.5277, +0.7023]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.47e-06` | `1.48e-05` |
| `S37_Passive_d1_t0_vs_td` | Trained-W Passive Probe d=1 (blank only): t=0 - t=1 | `+0.5020` | `[+0.4302, +0.5738]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.47e-06` | `1.48e-05` |
| `S38_Passive_d2_t0_vs_td` | Trained-W Passive Probe d=2: t=0 - t=2 | `+0.7495` | `[+0.7368, +0.7622]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.47e-06` | `1.48e-05` |
| `S39_Passive_d4_t0_vs_td` | Trained-W Passive Probe d=4: t=0 - t=4 | `+0.7430` | `[+0.7299, +0.7561]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.47e-06` | `1.48e-05` |
| `S40_Passive_d6_t0_vs_td` | Trained-W Passive Probe d=6: t=0 - t=6 | `+0.7532` | `[+0.7427, +0.7638]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.47e-06` | `1.48e-05` |

## 7. Settling Convergence, Branch-Guard, Update Norms, & `max_steps=5000` Sensitivity

| Condition / Arm | Mean Non-Conv Rate | Max Non-Conv Rate | Mean Branch-Guard Skips | Max Branch-Guard Skips | Mean Bond Update Norm |
|---|---:|---:|---:|---:|---:|
| `TaskA_d4_EP_Elig` | `3.74%` | `7.06%` | `2.0` | `10` | `0.02318` |
| `TaskA_d4_EP_SR` | `3.36%` | `5.85%` | `2.2` | `5` | `0.01776` |
| `TaskA_d4_EP_Elig_Ungated` | `2.29%` | `3.85%` | `22.7` | `55` | `0.08535` |
| `TaskA_d4_EP_NoElig` | `2.70%` | `8.83%` | `0.4` | `6` | `0.00183` |
| `TaskA_d4_EP_NoElig_a0` | `2.38%` | `10.40%` | `0.4` | `6` | `0.00256` |
| `TaskA_d4_EP_ShufElig` | `2.49%` | `8.19%` | `0.6` | `5` | `0.01918` |
| `TaskA_d4_EP_Elig_TraceZero` | `2.57%` | `6.11%` | `2.6` | `17` | `0.00000` |
| `TaskB_EP_SR` | `3.12%` | `8.28%` | `16.1` | `32` | `0.02322` |
| `TaskB_EP_TD_noSR` | `2.46%` | `3.79%` | `12.8` | `29` | `0.02351` |
| `TaskB_EP_Elig` | `2.48%` | `4.58%` | `12.9` | `33` | `0.02026` |
| `TaskB_EP_Elig_g1` | `5.42%` | `7.86%` | `25.9` | `40` | `0.05788` |
| `TaskB_EP_SR_ShufCritic` | `0.90%` | `1.92%` | `2.9` | `11` | `0.02754` |
| `TaskB_EP_NoElig` | `1.41%` | `4.40%` | `0.5` | `4` | `0.00046` |
| `TaskB_EP_ShufElig` | `1.16%` | `3.55%` | `3.7` | `11` | `0.01006` |

**High-Precision Settling Sensitivity (`max_steps = 5000` vs `1200`, seeds `621–623`):**

| Seed | Task A `EP_Elig` (`1200` vs `5000`) | Task A Non-Conv (`1200` vs `5000`) | Task B `EP_SR` (`1200` vs `5000`) | Task B Non-Conv (`1200` vs `5000`) |
|---:|---:|---:|---:|---:|
| `621` | `0.875` vs `0.780` | `4.00%` vs `0.14%` | `0.925` vs `0.635` | `2.80%` vs `0.34%` |
| `622` | `0.745` vs `0.735` | `0.95%` vs `0.06%` | `0.985` vs `0.880` | `1.35%` vs `0.16%` |
| `623` | `0.935` vs `0.995` | `5.86%` vs `0.40%` | `0.955` vs `0.980` | `1.86%` vs `0.15%` |

## 8. Full Per-Seed Table (`n = 20` Confirmatory Fresh Seeds `621–640`)

| Seed | `T1` | A4 `Elig` | A4 `Ung` | A4 `NoE` | A4 `NoEa0` | A4 `Shuf` | A4 `TZ` | A4 `BPTT` | B `SR` | B `TDnoSR` | B `Elig` | B `Eg1` | B `ShufC` | B `NoE` | `Reval` | `TC1` | `TC2` | `TC3` | `TC4` |
|---:|:---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `621` | OK | 0.875 | 0.745 | 0.270 | 0.350 | 0.480 | 0.265 | 1.000 | 0.925 | 1.000 | 0.995 | 0.985 | 0.000 | 0.260 | -1.58 | +0.605 | +0.395 | +0.665 | +0.488 |
| `622` | OK | 0.745 | 0.715 | 0.435 | 0.200 | 0.285 | 0.220 | 1.000 | 0.985 | 0.495 | 0.740 | 0.740 | 0.000 | 0.000 | -1.07 | +0.310 | +0.460 | +0.985 | +0.525 |
| `623` | OK | 0.935 | 0.880 | 0.000 | 0.145 | 0.175 | 0.315 | 1.000 | 0.955 | 0.810 | 0.905 | 0.740 | 0.010 | 0.140 | -1.09 | +0.935 | +0.760 | +0.815 | +0.655 |
| `624` | OK | 0.750 | 0.725 | 0.330 | 0.330 | 0.125 | 0.330 | 1.000 | 0.860 | 0.985 | 0.995 | 0.990 | 0.245 | 0.000 | -1.22 | +0.420 | +0.625 | +0.860 | +0.502 |
| `625` | OK | 0.630 | 0.685 | 0.460 | 0.495 | 0.350 | 0.495 | 1.000 | 0.750 | 0.760 | 0.820 | 0.735 | 0.000 | 0.140 | -0.37 | +0.170 | +0.280 | +0.610 | +0.473 |
| `626` | OK | 0.995 | 0.750 | 0.185 | 0.175 | 0.255 | 0.215 | 1.000 | 0.325 | 0.840 | 0.775 | 0.820 | 0.000 | 0.000 | -0.25 | +0.810 | +0.740 | +0.325 | +0.797 |
| `627` | FAIL | 0.735 | 0.495 | 0.205 | 0.250 | 0.310 | 0.350 | 0.875 | 0.730 | 0.760 | 0.750 | 0.505 | 0.135 | 0.000 | -0.64 | +0.530 | +0.425 | +0.730 | +0.543 |
| `628` | OK | 0.965 | 0.600 | 0.440 | 0.365 | 0.250 | 0.450 | 1.000 | 0.605 | 0.815 | 0.720 | 0.680 | 0.250 | 0.125 | -0.74 | +0.525 | +0.715 | +0.480 | +0.643 |
| `629` | OK | 0.745 | 0.615 | 0.310 | 0.270 | 0.355 | 0.340 | 1.000 | 0.780 | 0.860 | 0.665 | 0.765 | 0.000 | 0.020 | -0.70 | +0.435 | +0.390 | +0.760 | +0.492 |
| `630` | OK | 1.000 | 0.640 | 0.290 | 0.275 | 0.250 | 0.275 | 1.000 | 0.795 | 0.860 | 0.830 | 0.910 | 0.000 | 0.025 | -0.92 | +0.710 | +0.750 | +0.770 | +0.853 |
| `631` | OK | 0.990 | 0.860 | 0.350 | 0.310 | 0.375 | 0.265 | 0.875 | 0.990 | 0.990 | 0.995 | 0.875 | 0.395 | 0.015 | -1.23 | +0.640 | +0.615 | +0.975 | +0.693 |
| `632` | OK | 0.740 | 0.580 | 0.290 | 0.270 | 0.375 | 0.300 | 0.875 | 0.500 | 0.920 | 0.735 | 0.700 | 0.125 | 0.050 | -0.54 | +0.450 | +0.365 | +0.450 | +0.535 |
| `633` | OK | 0.875 | 0.715 | 0.225 | 0.125 | 0.130 | 0.230 | 1.000 | 0.865 | 0.645 | 0.750 | 0.495 | 0.130 | 0.070 | -1.09 | +0.650 | +0.745 | +0.795 | +0.633 |
| `634` | OK | 0.515 | 0.295 | 0.135 | 0.230 | 0.250 | 0.155 | 0.750 | 0.995 | 0.765 | 0.995 | 0.915 | 0.060 | 0.280 | -1.19 | +0.380 | +0.265 | +0.715 | +0.240 |
| `635` | OK | 0.875 | 0.830 | 0.180 | 0.120 | 0.375 | 0.325 | 1.000 | 0.735 | 0.695 | 0.735 | 0.955 | 0.095 | 0.000 | -0.50 | +0.695 | +0.500 | +0.735 | +0.625 |
| `636` | OK | 0.960 | 0.420 | 0.075 | 0.110 | 0.145 | 0.010 | 1.000 | 0.355 | 0.455 | 0.510 | 0.740 | 0.000 | 0.005 | -0.49 | +0.885 | +0.815 | +0.350 | +0.712 |
| `637` | OK | 1.000 | 0.670 | 0.575 | 0.610 | 0.285 | 0.600 | 1.000 | 0.985 | 0.795 | 0.975 | 0.440 | 0.445 | 0.125 | -1.38 | +0.425 | +0.715 | +0.860 | +0.503 |
| `638` | OK | 0.950 | 0.295 | 0.370 | 0.120 | 0.320 | 0.405 | 1.000 | 0.835 | 0.900 | 0.860 | 0.950 | 0.000 | 0.155 | -0.77 | +0.580 | +0.630 | +0.680 | +0.560 |
| `639` | OK | 0.760 | 0.745 | 0.420 | 0.470 | 0.250 | 0.345 | 0.875 | 0.595 | 0.705 | 0.645 | 0.785 | 0.145 | 0.155 | -0.34 | +0.340 | +0.510 | +0.440 | +0.482 |
| `640` | OK | 0.875 | 0.685 | 0.025 | 0.045 | 0.195 | 0.005 | 1.000 | 0.865 | 0.875 | 0.730 | 0.935 | 0.000 | 0.220 | -0.96 | +0.850 | +0.680 | +0.645 | +0.465 |

## 9. Protocol Deviations, Explicit Scope Limitations, & SHA-256 Provenance

### 9.1 Forensic Record of Prior Cohort v1/v2 (Archived Exploratory Cohort `601–620`)

- **Lock v1 (`2026-11-27T09:02:58Z`, engine SHA `eeba4a6e2790...`):** ran seeds `601` (`65.2s`) and `602` (`52.7s`, sum `117.9s`), then aborted at `2026-11-27T09:04:57Z` inside `run_temporal1_gradcheck(603)` when the intentionally unconverged 10-step probe triggered `BRANCH_GUARD_RAD`. Seed `601` and `602` printed console outcomes were observed prior to editing 9 lines inside `run_temporal1_gradcheck` and re-locking as Lock v2 (`2026-11-27T09:05:32Z`, engine SHA `1c052169ac65...`). Full verbatim v1 log and timing reconciliation are archived in `AMENDMENT_v1_v2.json` and `v1_aborted_run.log`.
- **Archived Exploratory Cohort v2 (`results_d411_v2_seeds601_620.json`, seeds `601..620`):** preserved untouched for full transparency (`TC1=+0.6347`, `TC2=+0.6192`, `TC3=+0.6537`). Because seeds `601–602` were observed before the v1→v2 diagnostic edit and to address all Round-1 referee repairs (`C1, C2, M1–M9, m1–m12`), **Confirmatory Cohort v3 (`621–640`)** was locked cleanly with `generate_report.py` included and executed with zero deviations.

### 9.2 Explicit Scope & Methodological Limitations

1. **Harness-Provided Decision Gate (`g_commit`):** Primary `EP_Elig` and `EP_SR` receive a commit-slot timing gate (`living_mind.json` `agency_gate` port). Performance without this gate under continuous distractor overwriting is explicitly bounded by `EP_Elig_Ungated` (`S2`, `S3`).
2. **Digital Three-Factor Controller:** Per-bond traces `e_ij`, sensory boundary latch `z`, and linear critic `(M_SR, w_R)` are implemented as a forward-in-time digital controller around the physical reciprocal Kuramoto body (not yet analog hardware).
3. **What `TEMPORAL-3` Isolates:** `TC3` (`EP_SR - EP_NoElig`) establishes two-hop forward credit above passive carry; isolating the **successor matrix `M_SR`** specifically from a linear TD critic (`M = I`) or zero-decay eligibility (`gamma_e = 1.0`) rests on `S12` (`EP_SR - EP_SR_ShufCritic`), `S13/S23` (`EP_SR - EP_TD_noSR`), `S16/S24` (`EP_SR - EP_Elig_g1`), and the non-tautological Dayan (1993) revaluation test (`S26`, `S27`).
4. **Evaluation & Generalization Scope:** Deterministic held-out evaluation tests fresh continuous Gaussian sensory perturbations around the same 8 (Task A) or 4 (Task B) prototypes (not zero-shot novel cue classes); Task A held-out evaluation measures commit-slot readout without subsequent distractors, and sequential evaluation carries `th_ev` across episodes (so episode order can perturb boundary cases).
5. **Trace-Attenuation Boundary (`Delta = 32`):** The decay collapse at `Delta = 32` for `gamma_e = 0.75` is a `gamma_e^Delta` trace-attenuation boundary (`0.75^32 = 1.0e-4`), directly confirmed by recovery at `gamma_e = 0.90` (`S35`) and flattening at `gamma_e = 1.00` (`S36`).

### 9.3 Determinism & Locked SHA-256 Provenance

- **Determinism (`seed 621`, checking bit-exact reproducibility & zero assertion dependence under `python3` vs `python3 -O` + lock SHA verification):** `opt0_vs_res=0.0`, `opt1_vs_res=0.0`, `opt0_vs_opt1=0.0`, `lock_sha_match=(True, True)`
- **Locked Artifact SHA-256 Manifest:**
```text
394ac79e6ccacd92349eb15938c46d42627adbd27df0cf77c3e01e1e2719417d  temporal_credit_tasks.py
0e4de9acaa3c3db579e538d7f550c92746b8c70ebe06f6fc20bfde94bcc7f046  oscillator_credit_engine.py
e7cd48a3c81d7028f0201cbfffc7bf4ea913a158d52fade42107b2e402a47d4b  dev_sweep_d411.py
7356ee341071f1e4de0f91d0e6e86c465a7143de8268c09445bf96cd459ebc82  run_d411_temporal_credit.py
2f08fb3804cf97a329593a9c95291f66d12eddcf57e945bb08f338967d3addc0  generate_report.py
097987365787f0971fa366169be4f21d2d0ec21104e79c464521f7e5b98b8a73  dev_sweep_d411.json
3a82fe8e2ab46f16d30d268383940c2c539690e108c1dec12122d86fe2d4d1b9  AMENDMENT_v1_v2.json
7f96b9e42e45a941eda1caba5aab526366e5e3c4fbbe475ee6d81dff04f0a2e2  PREREG_LOCK.json
54df2a3e393b429e7df74b7f16d70294ff6e9b5c4ca418ec23ad3ace71c5b9cb  results_d411.json
```

