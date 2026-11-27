# Wave 6 Track 6C (`d411_delayed_temporal_credit_v4` — Stage 0 Closure): Coupled-Oscillator Delayed Temporal Credit & Policy-Level Revaluation

- **Claim:** `LM-TEMPORAL-CREDIT` (Separate Pre-Registered Per-Rung Verdicts)
- **Per-Rung Confirmatory Verdicts (`n = 20`, Fresh Disjoint Seeds `641–660`):**
  - **`TEMPORAL-1` (Exact $O(\beta^2)$ Centered Two-Phase EP Identity):** **`CONFIRMED`** (random-init `W0`: `20/20`; trained `W` on Task A cue: `20/20`)
  - **`TEMPORAL-2` (Single-Commit Delayed Credit & Fast-Phase Erasure):** **`CONFIRMED`** (`TC1`, `TC2`, `TC4` under global Holm `m = 5`)
  - **`TEMPORAL-3` (Two-Hop Forward Credit & Policy-Level Revaluation in `W`):** **`CONFIRMED`** (`TC3`, `TC5` under global Holm `m = 5`)
- **Seed Disjointness:** Fresh confirmatory seeds `641–660` (`n = 20`) are strictly disjoint from dev calibration seeds `101–105`, archived v2 seeds `601–620`, and archived v3 seeds `621–640`.
- **Provenance (Programmatically Verified):** Locked `2026-11-27T19:16:39Z` → Started `2026-11-27T19:16:50Z` → Finished `2026-11-27T20:21:05Z` (elapsed `3854.9s` on 1 single-threaded CPU; `sys.flags.optimize = 0`). All `6` locked artifacts (including `generate_report.py`) AND `dev_sweep_d411_v4.json`'s embedded engine SHA-256 match disk byte-for-byte (`all_hashes_match=True`).
- **Honest Mechanistic Framing:** The organism is a **reciprocal `U(1)` coupled-oscillator physical body (`144` symmetric bonds)** paired with a **digital forward three-factor controller** (commit-gated per-bond traces `e_ij`, boundary phasor latch `z`, and in `EP_SR` an action-conditioned linear forward successor critic `M_SR[u], w_R`) with **ZERO reverse-time traversal**. `BPTT_Ref` is strictly a **non-physical recurrent reference** (NOT an organism claim and NOT a same-substrate ceiling; the same-substrate ceiling is `EP_Elig` at `Delta = 0` on the shared initial body `W0`).

## 1. Physical Architecture, Parameter Accounting, & Fresh Dev Calibration (M7)

All EP arms share the identical `22`-oscillator (`N_in=6, N_hid=12, N_out=4`) reciprocal Kuramoto body (`P_body = 144` symmetric bonds: `IN<->HID=72, HID<->OUT=48, IN<->OUT=24`; `alpha_anchor=0.95`, `W_max=0.95`, `w_decay=0.0005` applied strictly once per episode, `T_act=0.5`, `PROD_BETA=0.002`, `PROD_TOL=1e-05`, `PROD_MAX_STEPS=5000`). In Task A, all `Delta` conditions on a seed share the exact same initial body `W0` (`shared_w0_across_deltas=True`). Held-out evaluation resets `theta_ev = 0` at the start of every episode (zero sequential episode-order carry).

| Arm | Body Params | Temporal-Organ Params | Total | Physical Organism? | Reverse Traversal? | Frozen Hyperparameters (from `dev_sweep_d411_v4.json`) |
|---|---:|---:|---:|:---:|:---:|---|
| `EP_Elig` | `144` | `1` | `145` | Yes | No | `lr=0.02`, `gamma_e=0.8`, `t_act=0.5` |
| `EP_SR` | `144` | `588` | `732` | Yes | No | `lr=0.02`, `gamma_e=0.8`, `t_act=0.5`, `gamma_sr=0.95`, `alpha_sr_m=0.22`, `alpha_sr_r=0.22` |
| `EP_TD_noSR` | `144` | `12` | `156` | Yes | No | `lr=0.02`, `gamma_e=0.8`, `t_act=0.5`, `gamma_sr=0.95`, `alpha_sr_m=0.22`, `alpha_sr_r=0.22` |
| `EP_SR_LaggedCritic` | `144` | `588` | `732` | Yes | No | `lr=0.02`, `gamma_e=0.8`, `t_act=0.5`, `gamma_sr=0.95`, `alpha_sr_m=0.22`, `alpha_sr_r=0.22` |
| `EP_NoElig` | `144` | `1` | `145` | Yes | No | `lr=0.02`, `gamma_e=0.8`, `t_act=0.5` |
| `EP_NoElig_a0` | `144` | `1` | `145` | Yes | No | `lr=0.02`, `gamma_e=0.8`, `t_act=0.5` |
| `EP_LaggedElig` | `144` | `1` | `145` | Yes | No | `lr=0.02`, `gamma_e=0.8`, `t_act=0.5` |
| `EP_Elig_TraceZero` | `144` | `1` | `145` | Yes | No | `lr=0.02`, `gamma_e=0.8`, `t_act=0.5` |
| `EP_Elig_Ungated` | `144` | `1` | `145` | Yes | No | `lr=0.02`, `gamma_e=0.8`, `t_act=0.5` |
| `BPTT_Ref` | `144` | `0` | `144` | No (Ref) | Yes | `lr=0.03`, `val_coef=0.25`, `grad_clip=5.0` |

**Programmatic Dev Grid-Edge Audit:** `EP_Elig.lr=0.02` sits on LOWER grid edge `[0.02, 0.03, 0.045]`; `EP_Elig.gamma_e=0.8` is INTERIOR to `[0.75, 0.8, 0.85]`; `EP_SR.lr=0.02` sits on LOWER grid edge `[0.02, 0.03, 0.045]`; `EP_SR.alpha_sr_m=0.22` sits on UPPER grid edge `[0.08, 0.14, 0.22]`; `BPTT_Ref.lr=0.03` is INTERIOR to `[0.015, 0.03, 0.05]`; `BPTT_Ref.val_coef=0.25` sits on LOWER grid edge `[0.25, 0.5, 1.0]`.

## 2. Rung `TEMPORAL-1` Exact $O(\beta^2)$ Scaling Gate (`beta in {0.004, 0.002, 0.001}`, All 4 Actions, `T_act = 0.50`) — Verdict: **`CONFIRMED`**

Motivation from v3: seed `627` passed cosine (`0.999995`) and exact `4.09x` quadratic scaling but tripped v3's brittle single-`beta=0.002` `rel <= 1e-3` bound due to a soft Hessian mode (`lambda_min = 0.066`). v4 tests the exact $O(\beta^2)$ identity directly across `beta in {0.004, 0.002, 0.001}` (`tol = 1e-12`, `max_steps = 35000`, central FD `eps = 1e-6`), requiring `cos(0.001) >= 0.9999` AND [if `rel(0.002) > 1e-4`: `rel(0.001) < rel(0.002) < rel(0.004)` and `rel(0.002)/rel(0.001) in [3.2, 5.0]`, else `rel(0.001) <= 1e-3`], plus `free/fd/nudged` convergence, `cos_prod >= 0.99` (`tol=1e-5, max_steps=5000`), and all 3 discriminating mutations `< 0.99`. Structural storage symmetry `W[i,j] = W[j,i]` holds by construction in `_apply_bond_update_nb` and is excluded from the empirical gate (`M5(c)`).

| Verification Check | Pre-Registered Criterion | Random-Init `W0` (`n=20`) | Trained `EP_Elig` `W` on Task A Cue (`n=20`) | Status (`W0` / `W_trained`) |
|---|---|---|---|---|
| **Overall `TEMPORAL-1` Gate** | All criteria met per seed | `20/20` (fail: `[]`) | `20/20` (fail: `[]`) | **PASS** / **PASS** |
| Solver Convergence (`free`, `fd`, `nudged`) | `||g||_inf <= 1e-12` | `20/20` | `20/20` | PASS / PASS |
| Direct Cost `C_a(theta*)` $O(\beta^2)$ (4 actions) | `cos(0.001)>=0.9999` + quad/floor | `min_cos=1.000000000`, `max_rel(0.004/0.002/0.001)=1.20e-04/2.99e-05/1.07e-05` (all below `1e-4` floor) | `min_cos=1.000000000`, `max_rel=9.04e-05/2.39e-05/1.02e-05` (all below `1e-4` floor) | PASS (20/20) / PASS (20/20) |
| Boltzmann Score `log P(a|theta*)` $O(\beta^2)$ (4 actions) | `cos(0.001)>=0.9999` + quad/floor | `min_cos=1.000000000`, `max_rel(0.004/0.002/0.001)=2.64e-04/6.79e-05/1.93e-05` (all below `1e-4` floor) | `min_cos=1.000000000`, `max_rel=3.42e-04/8.66e-05/2.31e-05` (all below `1e-4` floor) | PASS (20/20) / PASS (20/20) |
| Non-Stationary Perturbed → Prod Tol (`1e-5`, `5000` steps) | `cos_prod >= 0.99` | 10-step `cos=0.9471`, prod min `cos=0.999868` (zero-init min `0.999872`) | 10-step `cos=0.9479`, prod med `cos=0.999977` (min `0.994187`, zero-init min `0.994586`) | PASS (20/20) / PASS (20/20) |
| Mutation 1: Uncentered Contrast (drop `p_bar`) | `max_cos < 0.99` across all 20 | mean `0.7612`, **max `0.9857`** | mean `0.7098`, **max `0.9754`** | PASS (20/20) / PASS (20/20) |
| Mutation 2: Wrong Action (`(a+1) mod 4`) | `max_cos < 0.99` across all 20 | mean `-0.1062`, **max `+0.6797`** | mean `-0.0770`, **max `+0.9007`** | PASS (20/20) / PASS (20/20) |
| Mutation 3: Permuted Bonds | `max_cos < 0.99` across all 20 | mean `+0.0540`, **max `+0.2288`** | mean `-0.0047`, **max `+0.2354`** | PASS (20/20) / PASS (20/20) |
| `BPTT_Ref` Reverse-Mode Gradcheck (seed `641`) | `cos >= 0.999999`, `rel <= 1e-5` | `cos=1.000000000000`, `rel=6.62e-10` | — | PASS |

## 3. Fast-Phase Erasure on Actual Trained Oscillator Bodies (`Delta in {1, 2, 4, 6}`, `n = 20`)

`Delta = 1` has **zero distractors** (neutral blank outcome slot only), separating blank-attractor contraction from distractor overwriting (`Delta = 2, 4, 6`).

| Delay `Delta` (`n_dist`) | Trained `EP_Elig` `t=0` Probe | Trained `EP_Elig` `t=Delta` Probe | Trained `EP_Elig` `tdelta_phasor_std` | Trained `EP_NoElig` `t=0` Probe | Trained `EP_NoElig` `t=Delta` Probe | Trained `EP_NoElig` `tdelta_phasor_std` |
|---:|---:|---:|---:|---:|---:|---:|
| `1` (`0`) | `0.9982 ± 0.0029` | `0.4325 ± 0.1017` | `0.10059` | `0.9965 ± 0.0088` | `0.2675 ± 0.0545` | `0.00004` |
| `2` (`1`) | `0.9975 ± 0.0053` | `0.2562 ± 0.0195` | `0.10279` | `0.9955 ± 0.0147` | `0.2492 ± 0.0024` | `0.00004` |
| `4` (`3`) | `0.9967 ± 0.0067` | `0.2445 ± 0.0122` | `0.10259` | `0.9957 ± 0.0145` | `0.2490 ± 0.0045` | `0.00004` |
| `6` (`5`) | `0.9990 ± 0.0021` | `0.2572 ± 0.0238` | `0.10270` | `0.9970 ± 0.0080` | `0.2487 ± 0.0056` | `0.00004` |

## 4. Pre-Registered Global Primary Holm-Bonferroni Family (`TC1–TC5`, `m = 5`, `n = 20` Fresh Seeds `641–660`)

| ID | Rung | Contrast | Mean Diff | Student-t 95% CI | Boot 95% CI | Median [IQR] | `n_pos/n_nz` | Exact `2^{n_nz}` DP `p` | Holm `p` (`m=5`) | Sign `p` | Wilcoxon (`method`) | Verdict |
|---|---|---|---:|---|---|---|---:|---:|---:|---:|---|---|
| `TC1` | `TEMPORAL-2` | `ho_acc(EP_Elig, TaskA_d4) - ho_acc(EP_NoElig, TaskA_d4)` | `+0.5940` | `[+0.5087, +0.6793]` | `[+0.5140, +0.6705]` | `+0.6125 [+0.5000, +0.7087]` | `20/20` | `1.91e-06` (`2/1048576`) | `9.54e-06` | `1.91e-06` | `8.83e-05` (`approx`) | **PASS (+)** |
| `TC2` | `TEMPORAL-2` | `ho_acc(EP_Elig, TaskA_d4) - ho_acc(EP_LaggedElig, TaskA_d4)` | `+0.5915` | `[+0.5199, +0.6631]` | `[+0.5275, +0.6570]` | `+0.5950 [+0.5300, +0.6825]` | `20/20` | `1.91e-06` (`2/1048576`) | `9.54e-06` | `1.91e-06` | `8.82e-05` (`approx`) | **PASS (+)** |
| `TC3` | `TEMPORAL-3` | `joint_acc(EP_SR, TaskB) - joint_acc(EP_NoElig, TaskB)` | `+0.6798` | `[+0.5784, +0.7811]` | `[+0.5837, +0.7672]` | `+0.7400 [+0.5650, +0.8600]` | `20/20` | `1.91e-06` (`2/1048576`) | `9.54e-06` | `1.91e-06` | `8.83e-05` (`approx`) | **PASS (+)** |
| `TC4` | `TEMPORAL-2` | `mean_{d in {2,4,6}} [ho_acc(EP_Elig, TaskA_d) - ho_acc(EP_Elig_TraceZero, TaskA_d)]` | `+0.5494` | `[+0.4876, +0.6113]` | `[+0.4944, +0.6077]` | `+0.5508 [+0.4683, +0.5979]` | `20/20` | `1.91e-06` (`2/1048576`) | `9.54e-06` | `1.91e-06` | `8.84e-05` (`approx`) | **PASS (+)** |
| `TC5` | `TEMPORAL-3` | `policy_w_post_new_viable_acc(EP_SR) - policy_w_post_new_viable_acc(EP_MF_Q)` | `+0.8540` | `[+0.7476, +0.9604]` | `[+0.7510, +0.9420]` | `+0.9950 [+0.7438, +1.0000]` | `20/20` | `1.91e-06` (`2/1048576`) | `9.54e-06` | `1.91e-06` | `7.34e-05` (`approx`) | **PASS (+)** |

**Leave-One-Seed-Out (LOO) Robustness:** `20/20` LOO subsets simultaneously confirm all 5 primary contrasts (min LOO means: `TC1=+0.5797`, `TC2=+0.5721`, `TC3=+0.6645`, `TC4=+0.5348`, `TC5=+0.8463`). Note (`M1`): `TC4` compares `EP_Elig` against `EP_Elig_TraceZero` (`kappa=0`, whose effective bond update norm is identically `0.0`); magnitude-matched causal alignment is independently established by `TC2` (`EP_LaggedElig`), and graded causal dependence is established by `kappa in {0.25, 0.50}` (`S10`, `S11`).

## 5. Held-Out Performance Across All Primary, Control, & Isolating Arms (`n = 20`, Seeds `641–660`)

### 5.1 Task A (`TEMPORAL-2`, `Delta = 4`, chance = `0.250`) + Same-Body `Delta = 0` Ceiling, Delay-Equivalence, & `kappa` Dose-Response

| Arm | Role | Mean Held-Out Acc | SD | Student-t 95% CI | Median | Min / Max |
|---|---|---:|---:|---|---:|---|
| `EP_Elig (Delta=0)` | Same-body immediate-reward ceiling (shared `W0`) | `0.8635` | `0.0883` | `[0.8222, 0.9048]` | `0.8600` | `0.640 / 1.000` |
| `EP_Elig (Delta=0, lr*0.80^16)` | Opus R2 delay-equivalence probe (shared `W0`) | `0.7622` | `0.1372` | `[0.6980, 0.8265]` | `0.7875` | `0.470 / 0.990` |
| `EP_Elig` | Primary (`kappa=1.0`, commit-gated) | `0.8478` | `0.1102` | `[0.7962, 0.8993]` | `0.8625` | `0.625 / 1.000` |
| `EP_SR` | Commit-gated + linear SR critic | `0.8127` | `0.1472` | `[0.7439, 0.8816]` | `0.8150` | `0.340 / 1.000` |
| `EP_Elig_Ungated` | Ungated (writes trace on cue + every distractor, skips blank) | `0.7007` | `0.1428` | `[0.6339, 0.7676]` | `0.7175` | `0.490 / 1.000` |
| `EP_Elig_Kappa050` | Mid-delay dose-response (`kappa=0.50`) | `0.8220` | `0.1297` | `[0.7613, 0.8827]` | `0.8350` | `0.585 / 1.000` |
| `EP_Elig_Kappa025` | Mid-delay dose-response (`kappa=0.25`) | `0.8275` | `0.0858` | `[0.7874, 0.8676]` | `0.8650` | `0.635 / 0.995` |
| `EP_Elig_TraceZero` | Mid-delay trace zeroed (`kappa=0.00`, zero update norm) | `0.2968` | `0.0990` | `[0.2504, 0.3431]` | `0.3125` | `0.100 / 0.450` |
| `EP_NoElig` | Outcome-slot 1-step EP (passive argmax) | `0.2537` | `0.1280` | `[0.1939, 0.3136]` | `0.2500` | `0.085 / 0.490` |
| `EP_NoElig_a0` | Outcome-slot 1-step EP (committed `a_0`) | `0.3030` | `0.0976` | `[0.2573, 0.3487]` | `0.3275` | `0.100 / 0.460` |
| `EP_LaggedElig` | Magnitude-matched 5-episode lagged-outcome null | `0.2562` | `0.1339` | `[0.1936, 0.3189]` | `0.2500` | `0.005 / 0.615` |
| `BPTT_Ref` | Non-physical recurrent reference (144 params) | `0.9812` | `0.0458` | `[0.9598, 1.0027]` | `1.0000` | `0.875 / 1.000` |

### 5.2 Delay-Horizon Curve (`Delta = 2, 4, 6`) & Trace-Attenuation Boundary (`Delta = 16, 32`)

| Delay `Delta` | `0.80^Delta` | `EP_Elig (ge=0.80)` | `EP_Elig (ge=0.90)` | `EP_Elig (ge=1.00)` | `EP_Elig_TraceZero` | `EP_NoElig` | `BPTT_Ref` |
|---:|---:|---:|---:|---:|---:|---:|---:|
| `2` | `0.6400` | `0.8295 ± 0.1224` | `—` | `—` | `0.2930 ± 0.1007` | `0.3060 ± 0.1177` | `0.9688 ± 0.0555` |
| `4` | `0.4096` | `0.8478 ± 0.1102` | `—` | `—` | `0.2968 ± 0.0990` | `0.2537 ± 0.1280` | `0.9812 ± 0.0458` |
| `6` | `0.2621` | `0.8515 ± 0.1090` | `—` | `—` | `0.2907 ± 0.1036` | `0.2885 ± 0.1237` | `0.9812 ± 0.0458` |
| `16` | `0.02815` | `0.7632 ± 0.1128` | `—` | `—` | `—` | `0.3097 ± 0.1501` | `—` |
| `32` | `0.00079` | `0.3438 ± 0.1108` | `0.7913 ± 0.1330` | `0.8637 ± 0.1039` | `—` | `0.3153 ± 0.1065` | `—` |

### 5.3 Task B (`TEMPORAL-3`, Two-Hop `Delta_1=4, Delta_2=4`, outcome at `t=10`, chance = `0.125`, Hop-2-only ceiling = `0.500`)

| Arm | Joint Acc (Mean ± SD) | Student-t 95% CI | Hop-1 Viability (chance `0.500`) | Hop-2 Cond Acc (chance `0.250`; valid `n`) |
|---|---:|---|---:|---:|
| `EP_SR` | `0.7875 ± 0.2346` | `[0.6777, 0.8973]` | `0.9347 ± 0.0970` | `0.8325 ± 0.2091` |
| `EP_SR_matched_ge` | `0.7875 ± 0.2346` | `[0.6777, 0.8973]` | `0.9347 ± 0.0970` | `0.8325 ± 0.2091` |
| `EP_TD_noSR` | `0.7295 ± 0.2052` | `[0.6335, 0.8255]` | `0.9295 ± 0.1133` | `0.7831 ± 0.1911` |
| `EP_Elig` | `0.7950 ± 0.1643` | `[0.7181, 0.8719]` | `0.9177 ± 0.1030` | `0.8687 ± 0.1604` |
| `EP_Elig_g1` | `0.8073 ± 0.1834` | `[0.7214, 0.8931]` | `0.9677 ± 0.0754` | `0.8356 ± 0.1802` |
| `EP_SR_LaggedCritic` | `0.1782 ± 0.1905` | `[0.0891, 0.2674]` | `0.5280 ± 0.2041` | `0.3341 ± 0.2624 (n=19)` |
| `EP_NoElig` | `0.1078 ± 0.0984` | `[0.0617, 0.1538]` | `0.5548 ± 0.2255` | `0.1932 ± 0.1578` |
| `EP_LaggedElig` | `0.0825 ± 0.1030` | `[0.0343, 0.1307]` | `0.5165 ± 0.2001` | `0.1849 ± 0.2533` |
| `BPTT_Ref` | `0.9812 ± 0.0612` | `[0.9526, 1.0099]` | `1.0000 ± 0.0000` | `0.9812 ± 0.0612` |

### 5.4 Task B Long-Span Multi-Hop Dissociation (`Delta_1=8, Delta_2=8`, outcome at `t=18`)

| Arm | Long-Span Joint Acc (Mean ± SD) | Student-t 95% CI | Hop-1 Viability (Mean ± SD) |
|---|---:|---|---:|
| `EP_SR` | `0.7485 ± 0.2354` | `[0.6383, 0.8587]` | `0.9437 ± 0.0999` |
| `EP_SR_matched_ge` | `0.7485 ± 0.2354` | `[0.6383, 0.8587]` | `0.9437 ± 0.0999` |
| `EP_TD_noSR` | `0.7133 ± 0.1890` | `[0.6248, 0.8017]` | `0.9032 ± 0.1235` |
| `EP_Elig` | `0.6765 ± 0.2154` | `[0.5757, 0.7773]` | `0.7587 ± 0.1971` |
| `EP_Elig_g1` | `0.7758 ± 0.1546` | `[0.7034, 0.8481]` | `0.9625 ± 0.0657` |
| `EP_NoElig` | `0.0882 ± 0.0902` | `[0.0461, 0.1304]` | `0.4858 ± 0.2227` |
| `BPTT_Ref` | `0.9995 ± 0.0022` | `[0.9985, 1.0005]` | `0.9998 ± 0.0011` |

### 5.5 Dayan (1993) Policy-Level Revaluation in Physical Body `W` (`TC5`) vs Critic-Level Revaluation (`n = 20`)

**Strict Level Separation (Addressing Opus Round-2 N3/N4):** After freezing Task B's learned `M_SR[u]` and model-free critics (`w_MF`, `w_MF_Q`), Phase R1 retrains ONLY immediate reward readout `w_R -> w_R_reval` on 400 Hop-2-only observations with flipped reward signs (`m_1 in {0,1} -> -1`, `m_1 in {2,3} -> +1`, ZERO Hop-1->Hop-2 transitions, ZERO Hop-1 rewards). Phase R3 then performs 400 episodes of offline internal-critic-guided centered EP consolidation on fresh Hop-1 cues ONLY (ZERO environment transitions, ZERO external rewards) to rewire the physical 144-bond oscillator body `W`, and evaluates the rewired frozen body `W_reval` deterministically (`argmin_u C_u(theta*(W_reval))`) with the **SR critic turned completely OFF**.

| Level & Condition | Pre-Reval New-Viable (`m_1 in {2,3}`) | Post-Reval New-Viable (`m_1 in {2,3}`) | Switch Gain (`Post - Pre`) | Offline EP Bond Update Norm |
|---|---:|---:|---:|---:|
| **Policy-Level `W_reval` (`EP_SR`, critic OFF)** | `0.0653 ± 0.0970` | **`0.8998 ± 0.1677`** | `+0.8345 ± 0.1867` | `0.02625` |
| Policy-Level `W_reval` (`EP_MF_Q`, same `W_sr` start, critic OFF) | `0.0653 ± 0.0970` | `0.0457 ± 0.0930` | `-0.0195` | **`0.02424`** (non-zero!) |
| Policy-Level `W_reval` (`EP_TD_noSR`, `M = I`, critic OFF) | `0.0705 ± 0.1133` | `0.0788 ± 0.1141` | `+0.0082` | `1.64e-18` (action-blind) |
| Policy-Level `W_reval` (`EP_SR_PermutedM`, norm-matched null, critic OFF) | `0.0653 ± 0.0970` | `0.2940 ± 0.2046` | `+0.2287` | **`0.02228`** (matched norm!) |
| Latent Learning Observation (`EP_SR_LaggedCritic`, reward-free `M_SR`, critic OFF) | `0.4720 ± 0.2041` | `1.0000 ± 0.0000` | `+0.5280` | `0.03173` |
| Zero-Shot Critic-Gated Choice (`argmax_u Q_SR_reval` vs `Q_MF`, critic ON) | — | `Q_SR=1.0000` vs `Q_MF=0.0000` | — | — |

**Critic-Level Value Shift (Preserving v3 Metric; Note `Delta V_MF == 0` structurally):** `V_SR(z_1)`: `+0.4502` → `-0.6057` (shift `-1.0559 ± 0.5511`, flipped positive→negative on `17/20` seeds; `Delta V_MF = +0.0000`, `Delta V_noSR = +0.0227 ± 0.1647`; SR Bellman tail MSE `= 0.0158`, min `(x_0, u_1)` visit count median `= 5.5`, min `= 0`).

## 6. Pre-Registered Secondary Contrasts (BH & BY FDR Across 45 Contrasts)

| ID | Contrast | Mean Diff | Student-t 95% CI | `n_pos/n_nz` | Exact `2^{n_nz}` DP `p` | BH `q` | BY `q` |
|---|---|---:|---|---:|---:|---:|---:|
| `S1_A4_Elig_vs_NoElig_a0` | Task A (d=4): EP_Elig - EP_NoElig_a0 (committed a0 passive carry) | `+0.5447` | `[+0.4638, +0.6257]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.18e-06` | `1.40e-05` |
| `S2_A4_Elig_vs_Ungated` | Task A (d=4): EP_Elig - EP_Elig_Ungated (commit-gate isolation) | `+0.1470` | `[+0.0726, +0.2214]` | `16/19` | `0.001007` (`528/524288`) | `0.001416` | `0.006224` |
| `S3_A4_Ungated_vs_NoElig` | Task A (d=4): EP_Elig_Ungated - EP_NoElig | `+0.4470` | `[+0.3730, +0.5210]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.18e-06` | `1.40e-05` |
| `S4_A_Delta0_vs_d4_Elig` | Task A Same-Body Delay Cost (shared W0): EP_Elig(d=0) - EP_Elig(d=4) | `+0.0157` | `[-0.0347, +0.0662]` | `9/18` | `0.616966` (`161734/262144`) | `0.674470` | `1.000000` |
| `S5_A_DelayEquiv_d0Scaled_vs_d16` | Opus R2 Delay-Equivalence (shared W0): EP_Elig(d=0, lr*ge^16) - EP_Elig(d=16, lr) | `-0.0010` | `[-0.0343, +0.0323]` | `8/19` | `0.882450` (`462658/524288`) | `0.882450` | `1.000000` |
| `S6_A4_SR_vs_NoElig` | Task A (d=4): EP_SR - EP_NoElig | `+0.5590` | `[+0.4600, +0.6580]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.18e-06` | `1.40e-05` |
| `S7_A4_SR_vs_LaggedElig` | Task A (d=4): EP_SR - EP_LaggedElig | `+0.5565` | `[+0.4599, +0.6531]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.18e-06` | `1.40e-05` |
| `S8_A4_Elig_vs_SR` | Task A (d=4): EP_Elig - EP_SR | `+0.0350` | `[-0.0501, +0.1201]` | `12/19` | `0.629505` (`330042/524288`) | `0.674470` | `1.000000` |
| `S9_A4_BPTT_vs_Elig` | Task A (d=4): BPTT_Ref - EP_Elig (non-physical ref gap) | `+0.1335` | `[+0.0824, +0.1846]` | `17/18` | `2.29e-05` (`6/262144`) | `3.32e-05` | `0.000146` |
| `S10_A4_Kappa050_vs_000` | Task A (d=4) Dose-Response: kappa=0.50 - kappa=0.00 | `+0.5252` | `[+0.4446, +0.6059]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.18e-06` | `1.40e-05` |
| `S11_A4_Kappa100_vs_025` | Task A (d=4) Dose-Response: kappa=1.00 - kappa=0.25 | `+0.0202` | `[-0.0220, +0.0625]` | `11/20` | `0.353317` (`370480/1048576`) | `0.429710` | `1.000000` |
| `S12_B_SR_vs_LaggedElig` | Task B (4,4): EP_SR - EP_LaggedElig | `+0.7050` | `[+0.5921, +0.8179]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.18e-06` | `1.40e-05` |
| `S13_B_SR_vs_SRLaggedCritic` | Task B (4,4): EP_SR - EP_SR_LaggedCritic (732-param matched null) | `+0.6093` | `[+0.4841, +0.7344]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.18e-06` | `1.40e-05` |
| `S14_B_SR_vs_TDnoSR` | Task B (4,4): EP_SR - EP_TD_noSR (M_sr isolation on fixed reward) | `+0.0580` | `[-0.0748, +0.1908]` | `14/20` | `0.298552` (`313054/1048576`) | `0.373189` | `1.000000` |
| `S15_B_SR_vs_Elig` | Task B (4,4): EP_SR - EP_Elig | `-0.0075` | `[-0.1086, +0.0936]` | `12/19` | `0.561310` (`294288/524288`) | `0.631474` | `1.000000` |
| `S16_B_SRmge_vs_Elig` | Task B (4,4): EP_SR(matched ge) - EP_Elig | `-0.0075` | `[-0.1086, +0.0936]` | `12/19` | `0.561310` (`294288/524288`) | `0.631474` | `1.000000` |
| `S17_B_SR_vs_Elig_g1` | Task B (4,4): EP_SR - EP_Elig(gamma_e=1.0) | `-0.0197` | `[-0.1112, +0.0717]` | `11/19` | `0.760437` (`398688/524288`) | `0.777720` | `1.000000` |
| `S18_B_Elig_vs_NoElig` | Task B (4,4): EP_Elig - EP_NoElig | `+0.6873` | `[+0.6166, +0.7579]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.18e-06` | `1.40e-05` |
| `S19_B_BPTT_vs_SR` | Task B (4,4): BPTT_Ref - EP_SR (non-physical ref gap) | `+0.1937` | `[+0.0991, +0.2884]` | `19/19` | `3.81e-06` (`2/524288`) | `5.92e-06` | `2.60e-05` |
| `S20_B_H1_SR_vs_NoElig` | Task B (4,4) Hop-1 Viability: EP_SR - EP_NoElig | `+0.3800` | `[+0.2608, +0.4992]` | `19/20` | `1.91e-05` (`20/1048576`) | `2.86e-05` | `0.000126` |
| `S21_B_H2_SR_vs_NoElig` | Task B (4,4) Hop-2 Cond Acc: EP_SR - EP_NoElig | `+0.6393` | `[+0.5384, +0.7402]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.18e-06` | `1.40e-05` |
| `S22_BL_SR_vs_Elig` | Task B Long (8,8): EP_SR - EP_Elig | `+0.0720` | `[-0.0475, +0.1915]` | `14/20` | `0.095306` (`99936/1048576`) | `0.122537` | `0.538543` |
| `S23_BL_SRmge_vs_Elig` | Task B Long (8,8): EP_SR(matched ge) - EP_Elig | `+0.0720` | `[-0.0475, +0.1915]` | `14/20` | `0.095306` (`99936/1048576`) | `0.122537` | `0.538543` |
| `S24_BL_SR_vs_TDnoSR` | Task B Long (8,8): EP_SR - EP_TD_noSR | `+0.0352` | `[-0.0863, +0.1568]` | `11/20` | `0.503962` (`528442/1048576`) | `0.596797` | `1.000000` |
| `S25_BL_SR_vs_Elig_g1` | Task B Long (8,8): EP_SR - EP_Elig(gamma_e=1.0) | `-0.0273` | `[-0.1268, +0.0723]` | `7/20` | `0.728401` (`763784/1048576`) | `0.762280` | `1.000000` |
| `S26_BL_SR_vs_NoElig` | Task B Long (8,8): EP_SR - EP_NoElig | `+0.6602` | `[+0.5415, +0.7790]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.18e-06` | `1.40e-05` |
| `S27_PolicyW_SR_vs_TDnoSR` | Policy Reval in W (critic OFF): EP_SR - EP_TD_noSR (M=I) | `+0.8210` | `[+0.6996, +0.9424]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.18e-06` | `1.40e-05` |
| `S28_PolicyW_SR_vs_PermutedM` | Policy Reval in W (critic OFF): EP_SR - EP_SR_PermutedM (norm-matched null) | `+0.6058` | `[+0.5110, +0.7005]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.18e-06` | `1.40e-05` |
| `S29_PolicyW_SR_Post_vs_Pre` | Policy Reval in W (within-body switch): EP_SR_post - EP_SR_pre | `+0.8345` | `[+0.7471, +0.9219]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.18e-06` | `1.40e-05` |
| `S30_ZeroShot_QSR_vs_QMF` | Zero-Shot Critic-Gated Hop-1 Choice (critic ON): Q_SR_reval - Q_MF | `+1.0000` | `[+1.0000, +1.0000]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.18e-06` | `1.40e-05` |
| `S31_Critic_Reval_SR_vs_MF` | Critic-Level Reval Shift (one-sample vs MF=0): (-dV_SR) - (-dV_MF) | `+1.0559` | `[+0.7980, +1.3138]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.18e-06` | `1.40e-05` |
| `S32_Critic_Reval_SR_vs_noSR` | Critic-Level Reval Shift (M_sr vs M=I): (-dV_SR) - (-dV_noSR) | `+1.0786` | `[+0.8426, +1.3147]` | `19/20` | `3.81e-06` (`4/1048576`) | `5.92e-06` | `2.60e-05` |
| `S33_Hor_d2_Elig_vs_NoE` | Horizon d=2: EP_Elig - EP_NoElig | `+0.5235` | `[+0.4468, +0.6002]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.18e-06` | `1.40e-05` |
| `S34_Hor_d6_Elig_vs_NoE` | Horizon d=6: EP_Elig - EP_NoElig | `+0.5630` | `[+0.4883, +0.6377]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.18e-06` | `1.40e-05` |
| `S35_Hor_d2_Elig_vs_TZ` | Horizon d=2: EP_Elig - EP_Elig_TraceZero | `+0.5365` | `[+0.4710, +0.6020]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.18e-06` | `1.40e-05` |
| `S36_Hor_d4_Elig_vs_TZ` | Horizon d=4: EP_Elig - EP_Elig_TraceZero | `+0.5510` | `[+0.4803, +0.6217]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.18e-06` | `1.40e-05` |
| `S37_Hor_d6_Elig_vs_TZ` | Horizon d=6: EP_Elig - EP_Elig_TraceZero | `+0.5607` | `[+0.4899, +0.6316]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.18e-06` | `1.40e-05` |
| `S38_Bnd_d16_Elig_vs_NoE` | Attenuation Boundary d=16: EP_Elig - EP_NoElig | `+0.4535` | `[+0.3776, +0.5294]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.18e-06` | `1.40e-05` |
| `S39_Bnd_d32_Elig_vs_NoE` | Attenuation Boundary d=32: EP_Elig - EP_NoElig | `+0.0285` | `[-0.0037, +0.0607]` | `15/19` | `0.033165` (`17388/524288`) | `0.045225` | `0.198761` |
| `S40_Bnd_d32_g090_vs_base` | Boundary Shift d=32: EP_Elig(ge=0.90) - EP_Elig(frozen ge) | `+0.4475` | `[+0.3674, +0.5276]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.18e-06` | `1.40e-05` |
| `S41_Bnd_d32_g100_vs_base` | Boundary Recovery d=32: EP_Elig(ge=1.00) - EP_Elig(frozen ge) | `+0.5200` | `[+0.4390, +0.6010]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.18e-06` | `1.40e-05` |
| `S42_Passive_d1_t0_vs_td` | Trained-W Passive Probe d=1 (blank only): t=0 - t=1 | `+0.5658` | `[+0.5181, +0.6134]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.18e-06` | `1.40e-05` |
| `S43_Passive_d2_t0_vs_td` | Trained-W Passive Probe d=2: t=0 - t=2 | `+0.7412` | `[+0.7329, +0.7496]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.18e-06` | `1.40e-05` |
| `S44_Passive_d4_t0_vs_td` | Trained-W Passive Probe d=4: t=0 - t=4 | `+0.7522` | `[+0.7456, +0.7589]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.18e-06` | `1.40e-05` |
| `S45_Passive_d6_t0_vs_td` | Trained-W Passive Probe d=6: t=0 - t=6 | `+0.7418` | `[+0.7303, +0.7532]` | `20/20` | `1.91e-06` (`2/1048576`) | `3.18e-06` | `1.40e-05` |

## 7. Settling Convergence (`PROD_MAX_STEPS = 5000`), Branch-Guard, & `max_steps = 10000` Sensitivity

| Condition / Arm | Mean Non-Conv Rate | Max Non-Conv Rate | Mean Branch-Guard Skips | Max Branch-Guard Skips | Mean Bond Update Norm |
|---|---:|---:|---:|---:|---:|
| `TaskA_d4_EP_Elig` | `0.277%` | `0.688%` | `0.2` | `1` | `0.02183` |
| `TaskA_d4_EP_SR` | `0.318%` | `1.366%` | `0.2` | `1` | `0.01998` |
| `TaskA_d4_EP_Elig_Ungated` | `0.245%` | `0.923%` | `1.2` | `4` | `0.07199` |
| `TaskA_d4_EP_NoElig` | `0.329%` | `1.080%` | `12.9` | `55` | `0.00119` |
| `TaskA_d4_EP_NoElig_a0` | `0.276%` | `1.125%` | `5.0` | `26` | `0.00177` |
| `TaskA_d4_EP_LaggedElig` | `0.296%` | `0.911%` | `0.1` | `1` | `0.01842` |
| `TaskA_d4_EP_Elig_TraceZero` | `0.216%` | `0.723%` | `0.4` | `2` | `0.00000` |
| `TaskB_EP_SR` | `0.197%` | `0.629%` | `2.1` | `7` | `0.02262` |
| `TaskB_EP_TD_noSR` | `0.205%` | `0.689%` | `1.8` | `5` | `0.02412` |
| `TaskB_EP_Elig` | `0.138%` | `0.313%` | `1.7` | `5` | `0.02117` |
| `TaskB_EP_Elig_g1` | `0.237%` | `0.720%` | `1.6` | `4` | `0.04746` |
| `TaskB_EP_SR_LaggedCritic` | `0.134%` | `0.442%` | `0.8` | `3` | `0.02112` |
| `TaskB_EP_NoElig` | `0.151%` | `0.928%` | `14.2` | `73` | `0.00057` |
| `TaskB_EP_LaggedElig` | `0.080%` | `0.251%` | `1.2` | `3` | `0.01042` |

**Ultra-High-Precision Settling Sensitivity (`max_steps = 10000` vs production `5000`, seeds `641–643`):**

| Seed | Task A `EP_Elig` (`5000` vs `10000`) | Task A Non-Conv (`5000` vs `10000`) | Task B `EP_SR` (`5000` vs `10000`) | Task B Non-Conv (`5000` vs `10000`) |
|---:|---:|---:|---:|---:|
| `641` | `0.750` vs `0.875` | `0.527%` vs `0.080%` | `0.995` vs `0.995` | `0.071%` vs `0.011%` |
| `642` | `0.750` vs `0.690` | `0.250%` vs `0.027%` | `0.960` vs `1.000` | `0.289%` vs `0.033%` |
| `643` | `0.625` vs `0.625` | `0.009%` vs `0.000%` | `0.995` vs `0.990` | `0.204%` vs `0.027%` |

## 8. Scientific Interpretation & Rung-by-Rung Synthesis (Programmatically Driven)

1. **Rung `TEMPORAL-1` (`CONFIRMED`):** Across all 20 fresh random-init bodies (`641–660`) and all 4 actions at `T_act = 0.50`, `20/20` pass the exact $O(\beta^2)$ scaling gate (`min_cos(0.001) = 1.000000000`, `max_rel(0.004/0.002/0.001) = 2.64e-04/6.79e-05/1.93e-05`, quadratic-ratio actions: all below `1e-4` floor). On trained final `W` evaluated on real held-out Task A cues, `20/20` pass the full gate (`20/20` exact score $O(\beta^2)$, `20/20` non-stationary `cos_prod >= 0.99`, zero-init `min_cos_prod = 0.994586`). All three non-tautological mutations break parity on `20/20` random-init bodies (`max_cos`: uncentered `0.9857`, wrong-action `+0.6797`, permuted-bond `+0.2288`).
2. **Rung `TEMPORAL-2` (`CONFIRMED`):** Commit-gated forward bond-local eligibility solves delayed single-commit credit after fast-phase erasure (`TC1 = +0.5940`, Holm `p = 9.54e-06`; `TC2 = +0.5915`, Holm `p = 9.54e-06`; `TC4 = +0.5494`, Holm `p = 9.54e-06`). Trained-body passive-carry decodability collapses to chance (`~0.25`) by `Delta = 2` (`0.2562`). Commit-gating adds `+0.1470` (`S2`, BH `q = 0.001416`), while ungated traces still beat passive carry by `+0.4470` (`S3`). **Opus Round-2 Delay-Equivalence Mechanistic Check (`S5`):** On the exact same initial body `W0`, `EP_Elig(Delta=0, lr * 0.80^16)` achieves `0.7622` vs `EP_Elig(Delta=16, lr)` at `0.7632` (diff `-0.0010`, `p = 0.882450`, BH `q = 0.882450`), directly testing whether `Delta = 16` degradation tracks `gamma_e^Delta` attenuation alone.
3. **Rung `TEMPORAL-3` (`CONFIRMED`):** Forward two-hop credit strongly beats passive carry (`TC3 = +0.6798`, Holm `p = 9.54e-06`), lagged eligibility (`S12 = +0.7050`), and the 732-param lagged-critic null (`S13 = +0.6093`). **Honest Accounting of Fixed-Reward `M_SR` Isolation:** On fixed-reward Task B (`4+4` and `8+8`), contrasts `['S14', 'S15', 'S17', 'S24', 'S25']` are NOT significant at BH `q < 0.05` (`S14: SR-TDnoSR=+0.0580, q=0.373189`; `S15: SR-Elig=-0.0075, q=0.631474`; `S17: SR-Elig_g1=-0.0197, q=0.777720`; `S24: BL SR-TDnoSR=+0.0352, q=0.596797`; `S25: BL SR-Elig_g1=-0.0273, q=0.762280`) — read as **no detectable fixed-reward separation** (not equivalence). **Where `M_SR` IS Causally Necessary (`TC5`, Policy-Level Revaluation in `W`):** Under Hop-2-only reward-sign flip + offline Hop-1 consolidation (ZERO Hop-1->Hop-2 transitions, ZERO Hop-1 rewards, critic **OFF** at held-out eval), `EP_SR` rewires physical body `W` from `0.0653` to **`0.8998`** new-viable accuracy, crushing matched-body non-zero-update model-free `EP_MF_Q` (`0.0457`, `TC5 = +0.8540`, Holm `p = 9.54e-06`), `EP_TD_noSR` (`M = I`: `0.0788`, `S27 = +0.8210`, BH `q = 3.18e-06`), and the norm-matched action-permuted `M_SR` null (`0.2940`, `S28 = +0.6058`, BH `q = 3.18e-06`). Remarkably, `EP_SR_LaggedCritic` (which fails initial Task B because its rewards are lagged, `pre = 0.4720`) STILL acquires reward-free transition geometry in `M_SR[u]` and therefore achieves `1.0000` after receiving true flipped Hop-2 rewards — a clean demonstration of latent transition learning.

## 9. Complete Per-Seed Tables (`n = 20` Confirmatory Fresh Seeds `641–660`)

### 9.1 Per-Seed Behavioral, Revaluation, & Primary Contrasts (`TC1–TC5`)

| Seed | `T1` (`W0`/`W`) | A4 `Elig` | A4 `NoE` | A4 `Lag` | A4 `TZ` | B `SR` | B `TDnoSR` | B `Elig` | B `NoE` | `W_SR` post | `W_MFQ` post | `W_PermM` post | `TC1` | `TC2` | `TC3` | `TC4` | `TC5` |
|---:|:---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `641` | OK/OK | 0.750 | 0.285 | 0.210 | 0.280 | 0.995 | 0.745 | 0.890 | 0.125 | 0.750 | 0.010 | 0.000 | +0.465 | +0.540 | +0.870 | +0.532 | +0.740 |
| `642` | OK/OK | 0.750 | 0.120 | 0.125 | 0.180 | 0.960 | 0.855 | 0.960 | 0.305 | 0.750 | 0.000 | 0.250 | +0.630 | +0.625 | +0.655 | +0.543 | +0.750 |
| `643` | OK/OK | 0.625 | 0.405 | 0.250 | 0.360 | 0.995 | 0.950 | 0.860 | 0.135 | 0.995 | 0.000 | 0.580 | +0.220 | +0.375 | +0.860 | +0.345 | +0.995 |
| `644` | OK/OK | 0.965 | 0.100 | 0.005 | 0.330 | 1.000 | 0.860 | 0.695 | 0.115 | 1.000 | 0.000 | 0.505 | +0.865 | +0.960 | +0.885 | +0.612 | +1.000 |
| `645` | OK/OK | 0.790 | 0.240 | 0.180 | 0.245 | 0.540 | 0.505 | 0.490 | 0.065 | 1.000 | 0.255 | 0.000 | +0.550 | +0.610 | +0.475 | +0.558 | +0.745 |
| `646` | OK/OK | 0.885 | 0.250 | 0.245 | 0.255 | 0.585 | 0.455 | 0.500 | 0.020 | 1.000 | 0.000 | 0.500 | +0.635 | +0.640 | +0.565 | +0.655 | +1.000 |
| `647` | OK/OK | 0.705 | 0.135 | 0.145 | 0.295 | 0.980 | 0.825 | 0.900 | 0.085 | 0.995 | 0.000 | 0.750 | +0.570 | +0.560 | +0.895 | +0.398 | +0.995 |
| `648` | OK/OK | 0.960 | 0.095 | 0.280 | 0.100 | 0.990 | 0.915 | 0.975 | 0.175 | 1.000 | 0.000 | 0.075 | +0.865 | +0.680 | +0.815 | +0.827 | +1.000 |
| `649` | OK/OK | 0.855 | 0.285 | 0.340 | 0.350 | 0.995 | 0.420 | 1.000 | 0.325 | 1.000 | 0.000 | 0.250 | +0.570 | +0.515 | +0.670 | +0.558 | +1.000 |
| `650` | OK/OK | 0.940 | 0.300 | 0.250 | 0.360 | 0.795 | 0.380 | 0.655 | 0.000 | 0.500 | 0.015 | 0.000 | +0.640 | +0.690 | +0.795 | +0.568 | +0.485 |
| `651` | OK/OK | 0.870 | 0.245 | 0.290 | 0.350 | 0.770 | 0.995 | 0.880 | 0.065 | 0.750 | 0.165 | 0.290 | +0.625 | +0.580 | +0.705 | +0.473 | +0.585 |
| `652` | OK/OK | 0.780 | 0.490 | 0.380 | 0.450 | 0.905 | 0.535 | 0.595 | 0.100 | 0.515 | 0.275 | 0.260 | +0.290 | +0.400 | +0.805 | +0.375 | +0.240 |
| `653` | OK/OK | 0.910 | 0.400 | 0.250 | 0.400 | 0.380 | 0.795 | 0.785 | 0.160 | 1.000 | 0.000 | 0.495 | +0.510 | +0.660 | +0.220 | +0.453 | +1.000 |
| `654` | OK/OK | 1.000 | 0.305 | 0.250 | 0.390 | 0.580 | 1.000 | 0.965 | 0.000 | 0.750 | 0.195 | 0.175 | +0.695 | +0.750 | +0.580 | +0.565 | +0.555 |
| `655` | OK/OK | 1.000 | 0.250 | 0.250 | 0.250 | 0.310 | 0.695 | 0.840 | 0.035 | 0.995 | 0.000 | 0.250 | +0.750 | +0.750 | +0.275 | +0.750 | +0.995 |
| `656` | OK/OK | 0.960 | 0.170 | 0.615 | 0.170 | 0.840 | 0.685 | 0.850 | 0.275 | 0.995 | 0.000 | 0.255 | +0.790 | +0.345 | +0.565 | +0.790 | +0.995 |
| `657` | OK/OK | 0.685 | 0.085 | 0.125 | 0.135 | 0.980 | 0.985 | 0.895 | 0.010 | 1.000 | 0.000 | 0.500 | +0.600 | +0.560 | +0.970 | +0.593 | +1.000 |
| `658` | OK/OK | 0.825 | 0.355 | 0.115 | 0.355 | 0.885 | 0.830 | 0.865 | 0.025 | 1.000 | 0.000 | 0.250 | +0.470 | +0.710 | +0.860 | +0.488 | +1.000 |
| `659` | OK/OK | 0.790 | 0.475 | 0.445 | 0.440 | 0.395 | 0.685 | 0.510 | 0.040 | 1.000 | 0.000 | 0.250 | +0.315 | +0.345 | +0.355 | +0.397 | +1.000 |
| `660` | OK/OK | 0.910 | 0.085 | 0.375 | 0.240 | 0.870 | 0.475 | 0.790 | 0.095 | 1.000 | 0.000 | 0.245 | +0.825 | +0.535 | +0.775 | +0.507 | +1.000 |

### 9.2 Full Per-Seed `TEMPORAL-1` $O(\beta^2)$ Scaling Diagnostics (`W0` and Trained `W`, Closing N6)

| Seed | `W0` Pass | `W0` Steps | `W0` Score `min_cos(0.001)` | `W0` Score `max_rel(0.004/0.002/0.001)` | `W0` Quad Ratio(s) | `W0` `cos_prod` | `W_tr` Pass | `W_tr` Score `min_cos(0.001)` | `W_tr` `cos_prod` (nonstat / zero-init) |
|---:|:---:|---:|---:|---|---|---:|:---:|---:|---|
| `641` | PASS | `406` | `1.000000000` | `5.91e-05/1.67e-05/7.08e-06` | `floor` | `0.99999` | PASS | `1.000000000` | `0.99999` / `0.99999` |
| `642` | PASS | `699` | `1.000000000` | `5.04e-05/1.52e-05/7.45e-06` | `floor` | `0.99987` | PASS | `1.000000000` | `0.99998` / `0.99998` |
| `643` | PASS | `507` | `1.000000000` | `3.76e-05/8.46e-06/4.89e-06` | `floor` | `0.99996` | PASS | `1.000000000` | `0.99998` / `0.99998` |
| `644` | PASS | `564` | `1.000000000` | `1.00e-04/2.29e-05/6.13e-06` | `floor` | `0.99995` | PASS | `1.000000000` | `0.99998` / `0.99998` |
| `645` | PASS | `623` | `1.000000000` | `2.64e-04/6.79e-05/1.93e-05` | `floor` | `1.00000` | PASS | `1.000000000` | `1.00000` / `1.00000` |
| `646` | PASS | `539` | `1.000000000` | `1.08e-04/2.86e-05/9.65e-06` | `floor` | `0.99998` | PASS | `1.000000000` | `0.99993` / `0.99993` |
| `647` | PASS | `638` | `1.000000000` | `1.70e-04/4.25e-05/1.22e-05` | `floor` | `0.99994` | PASS | `1.000000000` | `1.00000` / `1.00000` |
| `648` | PASS | `398` | `1.000000000` | `8.06e-05/2.23e-05/8.23e-06` | `floor` | `0.99997` | PASS | `1.000000000` | `0.99996` / `0.99996` |
| `649` | PASS | `413` | `1.000000000` | `6.29e-05/1.55e-05/4.85e-06` | `floor` | `1.00000` | PASS | `1.000000000` | `0.99999` / `0.99999` |
| `650` | PASS | `586` | `1.000000000` | `6.11e-05/1.54e-05/3.99e-06` | `floor` | `0.99996` | PASS | `1.000000000` | `0.99419` / `0.99459` |
| `651` | PASS | `531` | `1.000000000` | `2.72e-05/6.62e-06/3.20e-06` | `floor` | `0.99997` | PASS | `1.000000000` | `1.00000` / `1.00000` |
| `652` | PASS | `514` | `1.000000000` | `3.67e-05/9.35e-06/2.66e-06` | `floor` | `0.99999` | PASS | `1.000000000` | `0.99999` / `0.99999` |
| `653` | PASS | `1212` | `1.000000000` | `2.59e-04/6.40e-05/1.62e-05` | `floor` | `0.99997` | PASS | `1.000000000` | `0.99749` / `0.99749` |
| `654` | PASS | `709` | `1.000000000` | `2.54e-04/6.17e-05/1.46e-05` | `floor` | `0.99993` | PASS | `1.000000000` | `0.99994` / `0.99994` |
| `655` | PASS | `753` | `1.000000000` | `9.36e-05/2.34e-05/5.92e-06` | `floor` | `0.99989` | PASS | `1.000000000` | `0.99997` / `0.99997` |
| `656` | PASS | `1086` | `1.000000000` | `1.87e-04/4.74e-05/1.27e-05` | `floor` | `0.99995` | PASS | `1.000000000` | `0.99999` / `0.99999` |
| `657` | PASS | `665` | `1.000000000` | `1.37e-04/3.46e-05/9.21e-06` | `floor` | `0.99999` | PASS | `1.000000000` | `0.99998` / `0.99998` |
| `658` | PASS | `439` | `1.000000000` | `7.29e-05/1.66e-05/5.94e-06` | `floor` | `0.99999` | PASS | `1.000000000` | `0.99988` / `0.99987` |
| `659` | PASS | `729` | `1.000000000` | `1.07e-04/2.44e-05/8.42e-06` | `floor` | `1.00000` | PASS | `1.000000000` | `0.99998` / `0.99998` |
| `660` | PASS | `529` | `1.000000000` | `5.92e-05/1.50e-05/5.38e-06` | `floor` | `0.99998` | PASS | `1.000000000` | `0.99998` / `0.99998` |

## 10. Explicit Scope Limitations, Determinism, & SHA-256 Provenance

1. **Harness-Provided Timing Ports:** Both commit-slot gating (`g_commit`) and Hop-2 TD update event timing are harness-provided timing signals; ungated performance under distractor overwriting is bounded by `EP_Elig_Ungated` (`S2`, `S3`).
2. **Digital Three-Factor Controller:** Per-bond traces `e_ij`, boundary latch `z`, and action-conditioned linear successor critic `(M_SR[u], w_R)` run as a forward-in-time digital controller around the physical reciprocal Kuramoto body (not yet analog hardware).
3. **Offline Consolidation Requirement for Policy-Level Revaluation in `W`:** Because the policy resides in the 144 reciprocal couplings `W`, zero-shot revaluation is immediately available via the SR critic (`Q_SR_reval`), while rewriting the physical body `W` itself without taking new environment transitions uses 400 episodes of offline internal-SR-guided centered EP consolidation on Hop-1 sensory cues (analogous to replay/consolidation).
4. **Generalization Scope:** Held-out evaluation tests fresh continuous Gaussian perturbations around the 8 (Task A) or 4 (Task B) prototypes with per-episode `theta_ev = 0` resets; Task A evaluates commit-slot readout without subsequent distractors, whereas Task B includes Gap-1 distractors between Hop 1 and Hop 2.
5. **Determinism (`seed 641`, `python3` vs `python3 -O` + lock SHA):** `opt0_vs_res=0.0`, `opt1_vs_res=0.0`, `opt0_vs_opt1=0.0`, `lock_sha_match=(True, True)`.

```text
eaf206cf7eba2ae10e68f69d2cf4960c235fc27d5b0c6085f0f874689c8009a2  temporal_credit_tasks.py
120bfcc34a28a9dfe1bf1ee94b33b0c7b20c286a0923c82c689c2ff9f1714fa2  oscillator_credit_engine.py
3530d96af46490eaf2d1556193d67767cefa073b4e948e54894aae7e31005fcf  dev_sweep_d411_v4.py
311a84270a8af575d2f90c2b47f0e88b0d7b91a63915666ce19e06381fce5d96  run_d411_temporal_credit_v4.py
96214fcc29eab9d08fe8e675d6d08eb155072838e3851915e10d3867369e529b  generate_report.py
f94160d9c5cdfd7426382915c145cf0b00d8e33ed5274b3c12909b6c19eda2fd  dev_sweep_d411_v4.json
60301fd3b13fc69da36b12c9049a2828dd50a5ae9f7046d0fb4e60654499deed  PREREG_LOCK.json
d45d3321084d8fb730cee4428647dca73203bfe119c2458b4cfc6a5a3568dc9d  results_d411_v4.json
e93e63ade0f851fd78cff54c37db0ff73740151d3ca9ab7bb219fd31ba13ec4e  results_d411_v4_progress.jsonl
```

