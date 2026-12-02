# Superseding Read-Only Forensic Addendum (`d436_stage_s5_true_5organ_closed_loop_living_mind`)

> **EXPLORATORY / POST-HOC READ-ONLY DIAGNOSTICS — SUPERSEDING PROSE NOTICE:** This addendum is rendered **100% programmatically** from [neon_r2_diagnostics.json](reviews/neon_r2_diagnostics.json), [results_d436.json](results_d436.json), and [audit_extract.json](audit_extract.json) following the independent adversarial Round 1 live-probing audit ([neon_xhigh_r1_review.md](reviews/neon_xhigh_r1_review.md): **`0` Blocking / `4` Major (`[M1]`–`[M4]`) / `4` Minor (`[m1]`–`[m4]`)**, verdict **`MAJOR_ISSUES`**). All **`44/44`** cryptographically locked pre-fresh inputs (`PREREG_LOCK.json`, SHA-256 `b1ac694353429aff9443ffa4161b066721bff5874e5d5e64220fba0904375d07`) and all sealed confirmatory artifacts at commit `566ecda7b` remain **100% bit-for-bit unmodified** (`0` locked or sealed files touched). Every diagnostic sweep below (`D1`–`D5`) is strictly **EXPLORATORY / POST-HOC READ-ONLY** and **explicitly supersedes** every overclaimed closure or prose statement in `REPORT.md` (Section 6).

## 0. Executive Forensic Summary & Sealed-Alignment Integrity Receipts

| Audit Dimension | Full-`n = 20` / Full-`180`-Problem / Full-`20`-Chunk Receipt |
|---|---|
| **Round 1 Adversarial Verdict** | **`MAJOR_ISSUES`** (`0` Blocking / `4` Major `[M1]`–`[M4]` / `4` Minor `[m1]`–`[m4]`) |
| **Addendum Epistemic Status** | **EXPLORATORY / POST-HOC READ-ONLY DIAGNOSTICS** (strictly additive; `0` locked/sealed edits) |
| **Sealed Confirmatory Family (`n = 20`, `43611–43630`)** | **`6/6` Primary Holm (`m = 6`)**, **`14/15` Secondary BH-FDR** (`0` reversals), **`58/60` Gates** (`2` failed gates diagnosed in `D3` & `D5.1`) |
| **Pre-Fresh Cryptographic Lock (`PREREG_LOCK.json`)** | `verified = True` (**`44/44 ALL MATCH`**) |
| **Diagnostic Script AST Purity (`run_neon_r2_diagnostics.py`)** | `bare_asserts = 0`, `forbidden_imports = 0` (`0` scipy/ML/pickle), `workers <= 4`, single-threaded BLAS/OpenMP |
| **Sealed Recomputation & Alignment (`max |diff|`)** | Primary Holm-6: `0.000e+00` | Secondary BH-15: `0.000e+00` | `D1`: `0.000e+00` | `D2`: `0.000e+00` | `D3`: `0.000e+00` | `D4`: `0.000e+00` | `D5` (`D13`/`PTB`/`Probe A`): `0.000e+00` / `0.000e+00` / `0.000e+00` |

### Complete Round 1 Findings & Full-`n = 20` Forensic Disposition (`[M1]`–`[M4]`, `[m1]`–`[m4]`)

| Finding | Severity | Rung / Scope | Section | Full-`n = 20` / `180`-Problem / `20`-Chunk Forensic Receipt & Ruling |
|---|---|---|---|---|
| **`[M1]`** | **Major** | `S5-1` (`d435 M2`) | **D1, §6** | Across all `20` fresh seeds, Phase A Module 26 `Om_dot_a` RK4 contributes **`+0.000000`** (`0/20/0`, `p = 1.000000`) to `dual_joint`; `ZeroInit` matches `Full` (`+0.000000`, `p = 1.000000`) and converges faster in `op_fro`; `M26_ONLY` equals `LesionFrozenOm0` (`+0.000000`, `comp_acc = 0.000000`). Phase B (`dexp^-1` on pre-episode `body_adapt`) supplies `99.9999%` of curvature growth (`F_init=0.0071 -> F_mid=0.0099 -> F_final=3630.55`), while eval runs `enable_live_module26=False`. Mid-episode `wire.live_om_a` mutation confirms non-passive transport (`||Δz_work||_2 = 0.6734`). **`d435 M2` downgraded to PARTIAL.** |
| **`[M2]`** | **Major** | `S5-2` (`d435 M3`) | **D2, §6** | Across all `20` folds (`180` problems, live `C0`), `S5_SoftHybrid` (`tau_gate=0.33, p_soft=0.5`) matches sealed `D5` at `bias_prob=0.35` (`0.7167` vs `Equal=0.2167`), but collapses at `bias_prob=0.60` (`0.1778`, `SoftGated_P0=0.1389` vs `S4_PowerP4=0.5667`, `Δ=-0.3889`, `p=1.9073e-06`) and `bias_prob=0.70` (`0.1333` vs `S4_PowerP4=0.4500`). Raising `tau_gate` to `0.40` drops clean accuracy `0.7167 -> 0.6389` by zeroing `Qwen3-4B` on `d3_dihedral_d4` (`shrunk_alg=0.3841`). **`d435 M3` downgraded to PARTIAL.** |
| **`[M3]`** | **Major** | `S5-3`/`S5-6` (`d435 M1`) | **D3, §6** | `SmoothDamped_OldGap` fails its preregistered `>= 0.86` gate (`0.829167 ± 0.136107`, `8/20` seeds `< 0.86`, min `0.3750` on seed `43616`), regressing **`-0.071875`** (`2/6/12`, `p = 0.001343`) below `Uncond_OldGap` (`0.901042`) via Michaelis-Menten headroom trapping (`h_bar < 0.85`). `RestingGap` (not `SmoothDamped`) stabilizes `Probe E` (`+0.156771`, `20/0/0`, `p = 1.9073e-06`), while `SmoothDamped` cures `43428` (`7 -> 0` both gaps). **`REPORT.md` L22/L201/L203 formally retracted; `d435 M1` downgraded to PARTIAL.** |
| **`[M4]`** | **Major** | `S5-6` (`d435 m2`) | **D4, §6** | Across all `20` fresh seeds on WT-2, the guard achieves exact **`0` FP** on all 11 clean `n_ops=0` unimodal/uniform/isotropic regimes, but suffers catastrophic breakdown on bimodal `n_ops=0` bg (`20@0.00+20@0.35`: `FP=400/800`), heterogeneous spread ops `[0.25..1.25]` (`op_F1=0.0000`, `FN=120/120`), mixed `3@0.30+3@Haar` (`op_F1=0.6667`, `FN=60/120`), moderate filler drift `0.25+0.80` (`op_F1=0.0500`, `FN=114/120`), and `theta_op=0.20` (`FN=120/120`). **`d435 m2` scoped as SCOPED / PARTIAL.** |
| **`[m1]`** | Minor | `S5-5` (`D13` Gate) | **D5.1** | Exact `2^20` DP Wilcoxon confirms `ticks(0.45) - ticks(0.60) = -0.019530` (`6/1/13`, `p = 0.036190`) is a statistically significant artifact of dumping `0.36 - h2^2` into 30 positive background oscillators (`g_bg = 0.5957` vs `0.5782`). Pure 2-cue control (`zero_pos_bg_dump`) restores strict 6-point monotonicity (`strictly_monotonic_all_6 = True`, `Δ = +0.005070`), and `fixed_const_bg_h008` reduces the dip to statistical null (`-0.001565`, `p = 0.750732`). |
| **`[m2]`** | Minor | `S5-5` (`Probe D-PTB`) | **D5.2** | Full `20`-chunk PTB confirms `+0.001239` NLL (`20/0/0`) comes from the base oscillator body itself (`mean_query_hbar = 0.7879`), while S5 upgrades are null: `SmoothDamped vs BlindFixedBg` = `+0.000006` (`p = 0.808365`), `RestingGap vs OldGap` = `+0.000006` (`p = 0.919998`), `Top-1 Δ` = `+0.000000` (`p = 1.000000`). |
| **`[m3]`** | Minor | `S5-4` (`Probe B`) | **D5.3, §6** | Zero-lookahead prefix invariance re-verified exact **`0.0`** across `12` mutated-future cuts (`+50` tokens); docstring error (`d436_probes.py` L1846/L1850–1851 claiming twin collisions vs actual L1979 distinct entities + L1996 `z_swapped` decoy) logged in §6. |
| **`[m4]`** | Minor | `S5-2`/`S5-3` Errata | **D5.4, §6** | Full `n = 20` (`3422` queries) confirms `Oracle - Live = -0.001234` (`8/20` `Live > Oracle`, `44` vs `41` queries) arises from `birth_trace_norm = 0.05` + `sigma_noise = 0.008` + `RestingGap` thermal `sigma_gap = 0.01` tipping razor-thin near-ties (at `birth=1e-6, sigma_noise=0`, mean turns positive `+0.000658` with an exact symmetric `31` vs `31` split; zero leak/argmax). Also logs `tau_gate` `0.35 vs 0.33`, `Oracle - Live` `-0.01 vs -0.05`, and `D6` using `power=4.0` (not `SoftHybrid`). |

## D1. `[MAJOR M1]` Full-`n = 20` `S5-1` Causal Decomposition (Module 26 Phase A vs. Riemannian `dexp^-1` Phase B)

- **Exploratory Scope & Sealed Alignment (`n = 20`, `43611–43630`):** Re-evaluates all `20` fresh seeds across `L = 2, 4, 8` (`96` episodes/seed) across 6 causal ablations. Exact alignment to sealed `results_d436.json` (`Full`, `LesionFrozenOm0`, `F_init`, `F_mid`, `F_final`): **`max |diff| = 0.000e+00`**.
- **Exact `n = 20` Curvature Attribution (`F_init -> F_mid -> F_final`):** `F_init = 0.007121 ± 0.000498` -> `F_mid = 0.009898 ± 0.000728` (`Phase A Δ = +0.002778`, **`0.00010%`** of total) -> `F_final = 3630.5508 ± 1863.3833` (`Phase B Δ = +3630.5409`, **`99.99990%`** of total). Gate `s51_m26_curvature_growth_all_seeds` (`d436_probes.py` L1048) tests `F_final > F_init + 1.0`, attributing Phase B's sensory `dexp^-1` curvature to Module 26.
- **Fair Nuance (Non-Passive `wire.live_om_a` Transport vs. Pre-Episode Adaptation):** Mutating `wire.live_om_a[tok] *= 0.25` in-place mid-episode before operator #2 shifts `z_work` by **`||Δz_work||_2 = 0.673389 ± 0.059253`** (min `0.538174`, max `0.772493`, seed `43611` = `0.677792`), and sweeping `adapt_dt ∈ {0.0, 0.1, 0.3, 0.85}` moves `comp_acc` smoothly `0.0000 -> 0.2792 -> 1.0000 -> 1.0000` (`op_fro`: `7.6922 -> 3.9615 -> 1.1752 -> 0.9428`). Thus `wire.live_om_a` transport evaluation IS genuinely non-passive (`d435 m4` remains closed), **but** adaptation occurs once pre-episode on a discarded `body_adapt` (`d436_probes.py` L672–685) with `enable_live_module26=False` on all eval episodes (L741), and Module 26 Phase A (`Om_dot_a` RK4) itself is causally inert (`Δ = +0.000000`).

### D1.1 Full-`n = 20` `S5-1` Causal Decomposition Arms

| Causal Arm (`n = 20` Fresh Seeds `43611–43630`) | Clean `op_fro` Mean ± SD | `comp_acc` Mean ± SD | `qin_acc` Mean ± SD | `dual_joint` Mean ± SD |
|---|---:|---:|---:|---:|
| `Full (Cartan + M26=24 + dexp=12)` *(sealed `S5-1`)* | `0.942764 ± 0.020033` | `1.000000 ± 0.000000` | `0.769792 ± 0.053851` | `0.884896 ± 0.026926` |
| `NO_M26 (Cartan + M26=0 + dexp=12)` | `0.942671 ± 0.019972` | `1.000000 ± 0.000000` | `0.769792 ± 0.053851` | `0.884896 ± 0.026926` |
| `ZeroInit (Om=0 + M26=0 + dexp=12)` | `0.942522 ± 0.020013` | `1.000000 ± 0.000000` | `0.769792 ± 0.053851` | `0.884896 ± 0.026926` |
| `M26_ONLY (Cartan + M26=24 + dexp=0)` | `7.692246 ± 0.021991` | `0.000000 ± 0.000000` | `0.769792 ± 0.053851` | `0.384896 ± 0.026926` |
| `OfflinePolar_CleanSec` *(static polar)* | `0.820692 ± 0.018460` | `1.000000 ± 0.000000` | `0.769792 ± 0.053851` | `0.884896 ± 0.026926` |
| `LesionFrozenOm0 (Cartan + M26=0 + dexp=0)` *(sealed comp)* | `7.686439 ± 0.029078` | `0.000000 ± 0.000000` | `0.769792 ± 0.053851` | `0.384896 ± 0.026926` |

### D1.2 Exact `2^20` DP Wilcoxon Paired Contrasts (`S5-1` Decomposition)

| Paired Contrast (`n = 20`) | Metric | Mean Δ ± SD | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` |
|---|---|---:|---|---:|---:|
| `Full − NO_M26` | `dual_joint` | `+0.000000 ± 0.000000` | `[+0.000000, +0.000000]` | `0/20/0` | `1.000000` |
| `Full − NO_M26` | `op_fro` | `+0.000093 ± 0.000372` | `[-0.000081, +0.000268]` | `12/0/8` | `0.277355` |
| `Full − ZeroInit` | `dual_joint` | `+0.000000 ± 0.000000` | `[+0.000000, +0.000000]` | `0/20/0` | `1.000000` |
| `Full − ZeroInit` | `op_fro` | `+0.000242 ± 0.000337` | `[+0.000084, +0.000400]` | `14/0/6` | `0.010689` |
| `Full − OfflinePolar_CleanSec` | `dual_joint` | `+0.000000 ± 0.000000` | `[+0.000000, +0.000000]` | `0/20/0` | `1.000000` |
| `Full − OfflinePolar_CleanSec` | `op_fro` | `+0.122072 ± 0.005080` | `[+0.119694, +0.124450]` | `20/0/0` | `1.9073e-06` |
| `M26_ONLY − LesionFrozenOm0` | `dual_joint` | `+0.000000 ± 0.000000` | `[+0.000000, +0.000000]` | `0/20/0` | `1.000000` |
| `M26_ONLY − LesionFrozenOm0` | `op_fro` | `+0.005808 ± 0.038709` | `[-0.012309, +0.023924]` | `12/0/8` | `0.368277` |
| `Full − LesionFrozenOm0` *(sealed Primary)* | `dual_joint` | `+0.500000 ± 0.000000` | `[+0.500000, +0.500000]` | `20/0/0` | `1.9073e-06` |
| `NO_M26 − LesionFrozenOm0` | `dual_joint` | `+0.500000 ± 0.000000` | `[+0.500000, +0.500000]` | `20/0/0` | `1.9073e-06` |

### D1.3 Phase B `adapt_steps` Convergence Curves (`Full` vs. `NO_M26` vs. `ZeroInit`, `n = 20`)

| `adapt_steps` | `Full (Cartan+M26=24)` `op_fro` | `NO_M26 (Cartan+M26=0)` `op_fro` | `ZeroInit (Om=0+M26=0)` `op_fro` | `Full − ZeroInit` Δ (`W/T/L`, `p`) |
|---:|---:|---:|---:|---|
| `1` | `4.920079 ± 0.026874` | `4.919078 ± 0.034444` | `4.372998 ± 0.019245` | `+0.547080` (`20/0/0`, `p = 1.9073e-06`) |
| `2` | `2.976006 ± 0.031810` | `2.976031 ± 0.035116` | `2.626403 ± 0.026381` | `+0.349602` (`20/0/0`, `p = 1.9073e-06`) |
| `4` | `1.309838 ± 0.027464` | `1.309069 ± 0.027027` | `1.210565 ± 0.024404` | `+0.099273` (`20/0/0`, `p = 1.9073e-06`) |
| `8` | `0.940694 ± 0.019917` | `0.940398 ± 0.019731` | `0.937347 ± 0.019701` | `+0.003347` (`20/0/0`, `p = 1.9073e-06`) |
| `12` | `0.942764 ± 0.020033` | `0.942671 ± 0.019972` | `0.942522 ± 0.020013` | `+0.000242` (`14/0/6`, `p = 0.010689`) |

> **Retraction & Closure Downgrade (`[M1]`):** `REPORT.md` L5, L26, L36, and L76–78 claiming Module 26 `Om_dot_a` runs live in-episode and drives `S5-1`'s `+0.500000` accuracy gain are **explicitly retracted**. `Full − ZeroInit` `op_fro` is strictly positive at every step (`adapt_steps = 1..12`, `14/0/6` worse than starting from `Om = 0` at `adapt_steps = 12`!), max `||R(Full) − R(NO_M26)||_F = 0.024431`, and `NO_M26 − LesionFrozenOm0` reproduces the identical `+0.500000` gain without running a single step of Module 26. **`d435 M2` is downgraded to PARTIAL** (transport non-passive; adaptation pre-episode Phase B `dexp^-1` only).

## D2. `[MAJOR M2]` Full-`180`-Problem / `20`-Fold `exp_next_15` Byzantine Correlated-Bias & `tau_gate` Frontier

- **Exploratory Scope & Sealed Alignment (`20` folds, `180` test problems, LIVE `C0`):** Every arm below is evaluated via actual live zero-`argmax` `LivingMindS5Body.query_multi_sector_equivariance_step` across all `20` folds (`seeds 43611–43630`). Exact alignment to sealed `results_d436.json` (`D5` at `bias_prob = 0.35`, clean `SoftHybrid`, and `D6` `m = 2, 4`): **`max |diff| = 0.000e+00`**.
- **Locked Parameter Note:** Locked `D436Config` uses `s52_soft_tau_gate = 0.33`, `s52_soft_gate_width = 0.08`, `s52_soft_p = 0.5` (`S5_SoftHybrid`). We report BOTH locked `S5_SoftHybrid (p_soft=0.50)` and exploratory `SoftGated_P0 (p_soft=0.0)` and `SoftGated_P2 (p_soft=2.0)` alongside `EqualPooled`, `S4_PowerP4 (tau^4)`, and `PowerP2 (tau^2)`.

### D2.1 Full `180`-Problem / `20`-Fold Byzantine Correlated-Bias Sweep (Live `C0`)

| `bias_prob` | Byz `shrunk_alg` | Byz `w_soft` (`zeroed`) | `EqualPooled` | **`S5_SoftHybrid` (`p=0.5`)** | `SoftGated_P0` *(expl.)* | **`S4_PowerP4` (`tau^4`)** | `PowerP2` (`tau^2`) | `SoftGated_P2` *(expl.)* | `S5_SoftHybrid − S4_P4` (`W/T/L`, `p`) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `0.00` | `0.1242` | `0.0000` (`20/20`) | `0.6556` | **`0.7167`** | `0.7167` | **`0.6833`** | `0.7111` | `0.6833` | `+0.0333` (`7/10/3`, `p = 0.185547`) |
| `0.20` | `0.1595` | `0.0000` (`20/20`) | `0.5389` | **`0.7167`** | `0.7167` | **`0.6833`** | `0.6778` | `0.6833` | `+0.0333` (`7/10/3`, `p = 0.185547`) |
| `0.35` *(sealed `D5`)* | `0.2316` | `0.0000` (`20/20`) | `0.2167` | **`0.7167`** | `0.7167` | **`0.7000`** | `0.6500` | `0.6833` | `+0.0167` (`7/8/5`, `p = 0.617188`) |
| `0.50` | `0.3431` | `0.1509` (`0/20`) | `0.1278` | **`0.6278`** | `0.5944` | **`0.6667`** | `0.5556` | `0.6389` | `-0.0389` (`5/8/7`, `p = 0.106934`) |
| `0.60` | `0.4377` | `0.6393` (`0/20`) | `0.1333` | **`0.1778`** | `0.1389` | **`0.5667`** | `0.4611` | `0.4556` | `-0.3889` (`0/0/20`, `p = 1.9073e-06`) |
| `0.70` | `0.5540` | `0.7440` (`0/20`) | `0.1278` | **`0.1333`** | `0.1278` | **`0.4500`** | `0.4000` | `0.4056` | `-0.3167` (`0/0/20`, `p = 1.9073e-06`) |
| `0.85` | `0.7573` | `0.8701` (`0/20`) | `0.1278` | **`0.1278`** | `0.1278` | **`0.1444`** | `0.1278` | `0.1278` | `-0.0167` (`0/17/3`, `p = 0.250000`) |
| `1.00` | `0.9990` | `0.9995` (`0/20`) | `0.1278` | **`0.1278`** | `0.1278` | **`0.1278`** | `0.1278` | `0.1278` | `+0.0000` (`0/20/0`, `p = 1.000000`) |

### D2.2 Clean `exp_next_15` `tau_gate` Cliff & Per-Domain Donor `shrunk_alg` (`180` Problems, Live `C0`)

| Domain (`exp_next_15` Train) | `Qwen3-4B` `shrunk_alg` | `Phi-4-mini` `shrunk_alg` | `Gemma-3-4B` `shrunk_alg` | `w_soft (tau=0.33)` | `w_soft (tau=0.40)` |
|---|---:|---:|---:|---|---|
| `d1_s3_slots` | `0.6282` | `0.4129` | `0.6548` | `[0.7926, 0.6426, 0.8092]` | `[0.7926, 0.0447, 0.8092]` |
| `d2_aff_mod13` | `0.9779` | `0.8799` | `0.7086` | `[0.9889, 0.938, 0.8418]` | `[0.9889, 0.938, 0.8418]` |
| `d3_dihedral_d4` | `0.3841` | `0.4346` | `0.6876` | `[0.4674, 0.6593, 0.8292]` | `[0.0, 0.2637, 0.8292]` |

| Clean `exp_next_15` Setting (`20` Folds, `180` Problems, Live `C0`) | Overall Acc ± Fold SD | `d1_s3_slots` | `d2_aff_mod13` | `d3_dihedral_d4` |
|---|---:|---:|---:|---:|
| `tau_gate = 0.00, p_soft = 0.50` | `0.7167 ± 0.1507` (`129/180`) | `0.4833` | `1.0000` | `0.6667` |
| `tau_gate = 0.25, p_soft = 0.50` | `0.7167 ± 0.1507` (`129/180`) | `0.4833` | `1.0000` | `0.6667` |
| **`tau_gate = 0.33, p_soft = 0.50` *(sealed `S5-2`)*** | `0.7167 ± 0.1507` (`129/180`) | `0.4833` | `1.0000` | `0.6667` |
| `tau_gate = 0.40, p_soft = 0.50` *(zeroes Qwen3-4B on `d3`!)* | `0.6389 ± 0.1242` (`115/180`) | `0.3500` | `1.0000` | `0.5667` |
| `tau_gate = 0.50, p_soft = 0.50` | `0.6444 ± 0.1329` (`116/180`) | `0.3667` | `1.0000` | `0.5667` |
| `tau_gate = 0.33, p_soft = 0.00` *(exploratory)* | `0.7167 ± 0.1507` (`129/180`) | `0.4833` | `1.0000` | `0.6667` |
| `tau_gate = 0.33, p_soft = 2.00` *(exploratory)* | `0.6833 ± 0.1210` (`123/180`) | `0.4833` | `1.0000` | `0.5667` |

- **Fundamental Pareto Boundary (`[M2]`):** At `bias_prob = 0.60` (`byz_shrunk_alg = 0.4377`), the smoothstep gate saturates (`w_soft = 0.6393`), crashing `S5_SoftHybrid` to **`0.1778`** (`SoftGated_P0 = 0.1389`, `Equal = 0.1333`) while legacy `S4_PowerP4` preserves **`0.5667`** (`Δ = -0.3889`, `p = 1.9073e-06`). Yet raising `tau_gate` to `0.40` immediately drops clean accuracy by **`-0.0778`** (`1/10/9`, `p = 0.011719`, `d3_dihedral_d4`: `0.6667 -> 0.5667`) by zeroing `Qwen3-4B` (`shrunk_alg = 0.3841`). Exploratory `SoftGated_P2 (p_soft=2.0)` partially mitigates `bias_prob = 0.60` (`0.4556`, `+0.2778` vs `S5_SoftHybrid`, `p = 1.9073e-06`) at the cost of clean accuracy (`0.6833` vs `0.7167`), confirming no single scalar `(tau_gate, p_soft)` solves self-consistent correlated-bias Byzantine donors (`byz_alg > 0.40`) without cross-sector consensus/grounding. **`d435 M3` is downgraded to PARTIAL.**

### D2.3 Full-`n = 20` `D6` Grounded Anchor Hardening Boundary & `P4` vs. `SoftHybrid` Check (`[m4]`)

| Anchor Regime (`n = 20` Fresh Seeds, Live `C0`) | Traj Top-1 Mean ± SD | Min | Max |
|---|---:|---:|---:|
| `m_anchor = 2 (1/2 Byz)`, `power = 4.0` *(sealed `D6` baseline)* | `0.103125 ± 0.055625` | `0.031250` | `0.218750` |
| `m_anchor = 3 (1/3 Byz)`, `power = 4.0` | `1.000000 ± 0.000000` | `1.000000` | `1.000000` |
| **`m_anchor = 4 (1/4 Byz)`, `power = 4.0` *(sealed `D6` arm — NOT SoftHybrid!)*** | `1.000000 ± 0.000000` | `1.000000` | `1.000000` |
| `m_anchor = 4 (1/4 Byz)`, `SoftHybrid (0.33, 0.50)` *(exploratory)* | `1.000000 ± 0.000000` | `1.000000` | `1.000000` |
| `m_anchor = 4 (2/4 Byz, 50% tie)`, `power = 4.0` | `0.121875 ± 0.058155` | `0.000000` | `0.218750` |

## D3. `[MAJOR M3]` Full-`n = 20` `OldGap` vs. `RestingGap` `Probe E` Causal Comparison & Retraction of `REPORT.md` L22/L201/L203

- **Exploratory Scope & Sealed Alignment (`n = 20`, `43611–43630`):** Evaluates 6 `GapMode × Homeostasis` arms on identical detached `Probe E` streams (`64` clustered concepts, `cluster_spread = 0.45`, `M = 128`). Exact alignment to sealed `results_d436.json` (`SmoothDamped_OldGap`, `SmoothDamped_RestingGap`, `n_act`): **`max |diff| = 0.000e+00`**.

### D3.1 Full-`n = 20` `Probe E` Dual-Gap Homeostasis Comparison

| `Probe E` Arm (`n = 20` Fresh Seeds) | Top-1 Mean ± SD | Min / Max Top-1 | Seeds `< 0.86` | `n_act` Mean ± SD | `min h_bar` Mean | `max h_bar` Mean |
|---|---:|---|---:|---:|---:|---:|
| `Uncond_OldGap` (`S5Body`, `h_bar_smooth_damped=False`) | `0.901042 ± 0.035446` | `0.8438` / `0.9583` | **`3/20`** | `63.15 ± 1.31` | `0.7924` | `0.8631` |
| `d434_S3_OldGap` (`LivingMindS3Body`, historical ref) | `0.901302 ± 0.032172` | `0.8021` / `0.9427` | **`1/20`** | `63.05 ± 1.54` | `0.7926` | `0.8634` |
| `DampedSafe_OldGap` *(exact `d435` rule under `OldGap`)* | `0.813281 ± 0.215901` | `0.2500` / `0.9583` | **`7/20`** | `57.05 ± 14.73` | `0.7921` | `0.8577` |
| **`SmoothDamped_OldGap` *(sealed `d436` — GATE FAIL!)*** | `0.829167 ± 0.136107` | `0.3750` / `0.9583` | **`8/20`** | `58.35 ± 9.21` | `0.7917` | `0.8572` |
| **`SmoothDamped_RestingGap` *(sealed `d436` Primary)*** | `0.985938 ± 0.023176` | `0.9375` / `1.0000` | **`0/20`** | `63.35 ± 1.69` | `0.7926` | `0.8597` |
| `Uncond_RestingGap` (`S5Body`, `h_bar_smooth_damped=False`) | `0.995313 ± 0.010265` | `0.9688` / `1.0000` | **`0/20`** | `64.05 ± 0.94` | `0.7929` | `0.8637` |

### D3.2 Exact `2^20` DP Wilcoxon Paired Contrasts on `Probe E`

| Paired Contrast (`n = 20`) | Mean Δ ± SD | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` |
|---|---:|---|---:|---:|
| **`SmoothDamped_OldGap − Uncond_OldGap`** | `-0.071875 ± 0.126765` | `[-0.131203, -0.012547]` | `2/6/12` | `0.001343` |
| `SmoothDamped_OldGap − d434_S3_OldGap` | `-0.072135 ± 0.131341` | `[-0.133605, -0.010666]` | `6/0/14` | `0.019703` |
| `DampedSafe_OldGap − Uncond_OldGap` | `-0.087760 ± 0.197420` | `[-0.180156, +0.004635]` | `2/11/7` | `0.054688` |
| `SmoothDamped_OldGap − DampedSafe_OldGap` | `+0.015885 ± 0.186327` | `[-0.071319, +0.103089]` | `5/7/8` | `0.722656` |
| **`SmoothDamped_RestingGap − SmoothDamped_OldGap` *(sealed)*** | `+0.156771 ± 0.128135` | `[+0.096802, +0.216740]` | `20/0/0` | `1.9073e-06` |
| `SmoothDamped_RestingGap − Uncond_RestingGap` | `-0.009375 ± 0.019894` | `[-0.018686, -0.000064]` | `0/15/5` | `0.062500` |

### D3.3 All `8/20` Failing Seeds (`SmoothDamped_OldGap < 0.86`) & Seed `43616` Michaelis-Menten Headroom Trap

| Seed | `SmoothDamped_OldGap` Top-1 (`n_act`) | `min / max / final h_bar` | `Uncond_OldGap` Top-1 (`n_act`, `max h_bar`) | `DampedSafe_OldGap` Top-1 (`n_act`) | `RestingGap` Top-1 |
|---:|---:|---|---:|---:|---:|
| `43614` | **`0.687500`** (`51`) | `0.7856` / `0.8555` / `0.8525` | `0.859375` (`61`, `0.8665`) | `0.250000` (`18`) | `1.000000` |
| `43616` | **`0.375000`** (`26`) | `0.7879` / `0.8340` / `0.8267` | `0.921875` (`63`, `0.8650`) | `0.791667` (`58`) | `0.937500` |
| `43619` | **`0.687500`** (`47`) | `0.7879` / `0.8558` / `0.8436` | `0.854167` (`60`, `0.8635`) | `0.458333` (`33`) | `1.000000` |
| `43620` | **`0.718750`** (`53`) | `0.7947` / `0.8604` / `0.8438` | `0.843750` (`63`, `0.8618`) | `0.843750` (`63`) | `1.000000` |
| `43621` | **`0.812500`** (`58`) | `0.7913` / `0.8568` / `0.8514` | `0.885417` (`64`, `0.8615`) | `0.911458` (`63`) | `1.000000` |
| `43622` | **`0.833333`** (`60`) | `0.7906` / `0.8585` / `0.8567` | `0.880208` (`63`, `0.8619`) | `0.838542` (`61`) | `0.984375` |
| `43625` | **`0.739583`** (`53`) | `0.7858` / `0.8579` / `0.8504` | `0.869792` (`61`, `0.8653`) | `0.281250` (`20`) | `0.968750` |
| `43626` | **`0.843750`** (`60`) | `0.7952` / `0.8584` / `0.8510` | `0.901042` (`63`, `0.8624`) | `0.901042` (`63`) | `0.937500` |

| Seed `43616` Epoch | `SmoothDamped_OldGap` `n_act` | `h_bar` | `h_cap` | `headroom = h_cap − h_bar` | `Uncond_OldGap` `n_act` (`h_bar`) | `RestingGap` `n_act` (`h_bar`) |
|---|---:|---:|---:|---:|---:|---:|
| `SetA_ep1` | `15` | **`0.8062`** | `0.8500` | `0.0438` | `29` (`0.8475`) | `24` (`0.8252`) |
| `SetA_ep2` | `15` | **`0.8193`** | `0.8760` | `0.0567` | `31` (`0.8479`) | `28` (`0.8442`) |
| `SetA_ep3` | `15` | **`0.8151`** | `0.8500` | `0.0349` | `31` (`0.8487`) | `28` (`0.8426`) |
| `SetB_ep1` | `20` | **`0.8226`** | `0.8500` | `0.0274` | `63` (`0.8542`) | `60` (`0.8515`) |
| `SetB_ep2` | `21` | **`0.8179`** | `0.8500` | `0.0321` | `63` (`0.8552`) | `60` (`0.8546`) |
| `SetB_ep3` | `26` | **`0.8267`** | `0.8500` | `0.0233` | `63` (`0.8546`) | `60` (`0.8549`) |

> **Explicit Retraction of `REPORT.md` L22, L201, L203 (`generate_report.py` L162, L494, L499) (`[M3]`):** `SmoothDampedBgHbar` did **NOT** eliminate `d435`'s `OldGap Probe E` cluster collapse. It failed its preregistered gate (`s53_old_gap_probe_e_no_collapse_ge = 0.829167 < 0.86`, `8/20` failing seeds, seed `43616` collapsing to `0.3750` with `26/64` registers) and is statistically significantly **worse** than `Uncond_OldGap` by **`-0.071875`** (`2/6/12`, `p = 0.001343`) because Michaelis-Menten headroom damping throttles `h_bar` below `0.85` (`0.8062 -> 0.8151 -> 0.8267` on seed `43616`), allowing within-cluster neighbors to merge. **Honest causal split:** **`RestingGap`** (not `SmoothDamped`) stabilizes `Probe E` (`0.985938` vs `0.829167`, `+0.156771`, `20/0/0`), while **`SmoothDamped`** genuinely cures historical Tight `M = 64` seed `43428` (`7 -> 0` under `OldGap` [`Top-1 = 0.9961`] and `0` under `RestingGap` [`Top-1 = 1.0000`]). **`d435 M1` is downgraded to PARTIAL.**

## D4. `[MAJOR M4]` Full-`n = 20` WT-2 Unimodal Discovery Guard Adversarial Boundary Matrix

- **Exploratory Scope & Sealed Alignment (`n = 20`, `43611–43630`, WT-2 `D = 64`):** Tests `discover_gauge_operators_from_stream_s5` across `24` regimes (`11` clean `n_ops = 0`, `3` adversarial bimodal `n_ops = 0`, `10` active `n_ops = 6`). Sealed alignment check (`wt2_n0_iso_014`): **`max |diff| = 0.000e+00`**. Total FPs across ALL 11 clean unimodal/uniform/isotropic `n_ops = 0` regimes × `20` seeds (`8800` filler tokens): **`0`**.

| Regime (WT-2 `D = 64`, `n = 20` Fresh Seeds) | `op_F1` Mean ± SD | `fill_F1` Mean ± SD | Total `FP` | Total `FN` | `unim_rej` | Mean `n_coh` | Mean `gap` / `sdr` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `n_ops=0 single-mode drift theta=0.05` | `1.0000 ± 0.0000` | `1.0000 ± 0.0000` | `0/800` | `0/0` | `0/20` | `0.0` | `0.0000` / `0.00` |
| `n_ops=0 single-mode drift theta=0.25` | `1.0000 ± 0.0000` | `1.0000 ± 0.0000` | `0/800` | `0/0` | `20/20` | `14.6` | `0.0005` / `0.11` |
| `n_ops=0 single-mode drift theta=0.50` | `1.0000 ± 0.0000` | `1.0000 ± 0.0000` | `0/800` | `0/0` | `20/20` | `40.0` | `0.0090` / `0.74` |
| `n_ops=0 single-mode drift theta=1.00` | `1.0000 ± 0.0000` | `1.0000 ± 0.0000` | `0/800` | `0/0` | `20/20` | `40.0` | `0.0096` / `0.87` |
| `n_ops=0 single-mode drift theta=1.80` | `1.0000 ± 0.0000` | `1.0000 ± 0.0000` | `0/800` | `0/0` | `20/20` | `40.0` | `0.0191` / `1.01` |
| `n_ops=0 uniform drift U[0.05, 0.55]` | `1.0000 ± 0.0000` | `1.0000 ± 0.0000` | `0/800` | `0/0` | `20/20` | `23.4` | `0.0054` / `0.14` |
| `n_ops=0 isotropic noise sigma=0.00` | `1.0000 ± 0.0000` | `1.0000 ± 0.0000` | `0/800` | `0/0` | `0/20` | `0.0` | `0.0000` / `0.00` |
| `n_ops=0 isotropic noise sigma=0.14` | `1.0000 ± 0.0000` | `1.0000 ± 0.0000` | `0/800` | `0/0` | `0/20` | `0.0` | `0.0000` / `0.00` |
| `n_ops=0 isotropic noise sigma=0.30` | `1.0000 ± 0.0000` | `1.0000 ± 0.0000` | `0/800` | `0/0` | `0/20` | `0.0` | `0.0000` / `0.00` |
| `n_ops=0 isotropic noise sigma=1.00` | `1.0000 ± 0.0000` | `1.0000 ± 0.0000` | `0/800` | `0/0` | `0/20` | `0.0` | `0.0000` / `0.00` |
| `n_ops=0 isotropic noise sigma=2.00` | `1.0000 ± 0.0000` | `1.0000 ± 0.0000` | `0/800` | `0/0` | `0/20` | `0.0` | `0.0000` / `0.00` |
| `n_ops=0 bimodal bg: 20@0.00 + 20@0.35` | `0.0000 ± 0.0000` | `0.6667 ± 0.0000` | `400/800` | `0/0` | `0/20` | `20.0` | `0.0404` / `5.26` |
| `n_ops=0 bimodal bg: 20@0.15 + 20@0.50` | `0.0000 ± 0.0000` | `0.6667 ± 0.0000` | `400/800` | `0/0` | `0/20` | `20.0` | `0.0796` / `6.99` |
| `n_ops=0 bimodal bg: 30@0.10 + 10@0.60` | `0.0000 ± 0.0000` | `0.8571 ± 0.0000` | `200/800` | `0/0` | `0/20` | `10.0` | `0.1288` / `9.08` |
| `Active 6 ops theta_op=0.15 + iso fillers` | `0.0000 ± 0.0000` | `0.9302 ± 0.0000` | `0/800` | `120/120` | `0/20` | `0.0` | `0.0000` / `0.00` |
| `Active 6 ops theta_op=0.20 + iso fillers` | `0.0000 ± 0.0000` | `0.9302 ± 0.0000` | `0/800` | `120/120` | `18/20` | `1.4` | `0.0016` / `0.18` |
| `Active 6 ops theta_op=0.25 + iso fillers` | `1.0000 ± 0.0000` | `1.0000 ± 0.0000` | `0/800` | `0/120` | `0/20` | `6.0` | `0.0328` / `7.51` |
| `Active SPREAD ops [0.25,0.45,0.65,0.85,1.05,1.25] + iso` | `0.0000 ± 0.0000` | `0.9302 ± 0.0000` | `0/800` | `120/120` | `20/20` | `6.0` | `0.0355` / `0.18` |
| `Active MIXED ops 3@0.30 + 3@Haar + iso` | `0.6667 ± 0.0000` | `0.9639 ± 0.0000` | `0/800` | `60/120` | `0/20` | `6.0` | `0.9162` / `79.21` |
| `Active MIXED ops 3@0.25 + 3@1.20 + iso` | `0.6667 ± 0.0000` | `0.9639 ± 0.0000` | `0/800` | `60/120` | `0/20` | `6.0` | `0.6138` / `68.08` |
| `Active MIXED ops 1@0.50 + 5@Haar + iso` | `0.9091 ± 0.0000` | `0.9877 ± 0.0000` | `0/800` | `20/120` | `0/20` | `6.0` | `0.7702` / `43.91` |
| `Active fill_drift=0.25 + 6 ops=0.50` | `0.0000 ± 0.0000` | `0.9302 ± 0.0000` | `0/800` | `120/120` | `20/20` | `21.5` | `0.0004` / `0.01` |
| `Active fill_drift=0.25 + 6 ops=0.80` | `0.0500 ± 0.2236` | `0.9337 ± 0.0156` | `0/800` | `114/120` | `19/20` | `21.5` | `0.0132` / `0.59` |
| `Active fill_drift=0.50 + 6 ops=Haar (control)` | `1.0000 ± 0.0000` | `1.0000 ± 0.0000` | `0/800` | `0/120` | `0/20` | `46.0` | `0.7095` / `21.75` |

> **Operating Envelope & Scope Downgrade (`[M4]`):** `d436_discovery.py`'s unimodal guard is **SCOPED / PARTIAL** (`d435 m2` NOT generally closed). It achieves exact **`0` FPs** on single-mode coherent drift (`0.05..1.80 rad`), uniform drift `U[0.05, 0.55]`, and isotropic noise (`0.00..2.00`), and `op_F1 = 1.0000` / `1.0000` on uniform active ops `>= 0.25 rad` or `fill=0.50 + Haar`. However, it breaks catastrophically whenever: (1) non-operator background drift is bimodal (`20@0.00+20@0.35`: `FP = 400/800`), (2) active operators span heterogeneous angles (`[0.25..1.25]`: `op_F1 = 0.0000`, `FN = 120/120` due to inflated `sd_coh` crushing `bnd_sdr = 0.18 < 2.0`), (3) active operators are bimodal (`3@0.30 + 3@Haar`: L271 internal split drops the 3 small real ops, `FN = 60/120`), (4) moderate filler drift `0.25 rad` straddles `g_oob = 0.010` (`fill=0.25 + op=0.80`: `FN = 114/120` because `bnd_gap = 0.0132` compares filler vs filler!), or (5) operator angle falls to `theta_op <= 0.20 rad` (`0.20 rad`: `FN = 120/120`).

## D5. `[MINOR m1–m4]` Full-`n = 20` / `20`-Chunk Minor Quantifications & Forensics

### D5.1 `[m1]` `D13` Exact-Constant-`g1_eff` Non-Monotonicity Diagnosis & Constant-`g_bg` Controls (`n = 20`)

- **Sealed `D13` Non-Monotonicity (`max |diff| = 0.000e+00`):** `ticks(Δ=0.45) − ticks(Δ=0.60) = -0.019530 ± 0.039123` (`95% CI [-0.037840, -0.001220]`, **`W/T/L = 6/1/13`**, **exact Wilcoxon `p = 0.036190`**). This is NOT sampling noise: to hold `mean(h_+^2)` invariant (`|Δg1_eff| = 1.776e-15`), `d436_probes.py` L2603–2605 dumps `pos_rem2 = 0.36 - h2^2` uniformly into 30 positive background oscillators, elevating all 30 from `g_bg = 0.5782` (`Δ=0.45`) to `g_bg = 0.5957` (`Δ=0.60`, exceeding the single rival `g2 = 0.4638`!). Removing all positive background dump (`zero_pos_bg_dump`, pure 2-cue rivalry) restores **strict 6-point monotonicity** (`strictly_monotonic_all_6 = True`, `ticks(0.45) - ticks(0.60) = +0.005070`, `p = 0.858864`). Holding the 30 positive background coordinates fixed (`fixed_const_bg_h008`) cuts the dip by `12.5×` to statistical null (`-0.001565`, `p = 0.750732`, `strictly_monotonic_all_6 = False` due to the residual `g_bg` shift `0.5546 -> 0.5464` via `-14 * mean(h_+^2)`).

| `Δ = h1 − h2` (`h1 = 0.65`) | `h2` | Sealed `g2_eff` | Sealed `g_bg (×30)` | **Sealed `30`-Pos Dump Ticks** | Control A (`zero_pos_bg`) Ticks (`g_bg`) | Control B (`const_bg_0.08`) Ticks (`g_bg`) |
|---:|---:|---:|---:|---:|---:|---:|
| `0.60` | `0.05` | `0.4638` | `0.5957` | `16.4176 ± 0.0381` | `16.2438` (`0.5070`) | `16.3375` (`0.5546`) |
| `0.45` | `0.20` | `0.9888` | `0.5782` | `16.3980 ± 0.0462` | `16.2488` (`0.4988`) | `16.3359` (`0.5464`) |
| `0.30` | `0.35` | `2.1438` | `0.5397` | `16.5137 ± 0.0585` | `16.3828` (`0.4808`) | `16.4953` (`0.5284`) |
| `0.20` | `0.45` | `3.2638` | `0.5023` | `16.8808 ± 0.0495` | `16.8148` (`0.4633`) | `16.8980` (`0.5109`) |
| `0.10` | `0.55` | `4.6638` | `0.4557` | `18.0191 ± 0.0597` | `18.0012` (`0.4414`) | `18.0648` (`0.4890`) |
| `0.05` | `0.60` | `5.4688` | `0.4288` | `19.4949 ± 0.0593` | `19.4961` (`0.4288`) | `19.5938` (`0.4764`) |

### D5.2 `[m2]` Full-`20`-Chunk PTB Attribution (`78,574` Tokens, 2nd Sequential Look)

- **Exact Sealed Alignment (`max |diff| = 0.000e+00`):** `78574` tokens, `36371` queries, `5630` lit hits (`7.17%` all / `15.48%` queried), `mean_query_hbar = 0.7879` (vs `S0_NoCC_Sym`: `13.60%` queried, `mean_query_hbar = 0.8205`). De-bundled shares: frozen `zero_nn` supplies `94.9%`–`96.4%` while live oscillator supplies `3.6%`–`5.1%`.

| PTB Paired Contrast (`20` Chunks, Exact `2^20` DP Wilcoxon) | Mean Δ ± SD | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` | Attribution |
|---|---:|---|---:|---:|---|
| `S5 vs NoOsc` (All NLL, Primary `S5-5`) | `+0.001239 ± 0.000470` | `[+0.001019, +0.001459]` | `20/0/0` | `1.9073e-06` | Base oscillator body gain (`0.12%` PPL: `151.21 -> 151.02`) |
| `S5 vs Matched_RestingGap_S0_NoCC_Sym` (`D12`) | `+0.000112 ± 0.000227` | `[+0.000006, +0.000218]` | `14/0/6` | `0.040947` | Lower `h_bar` (`0.7879` vs `0.8205`) -> higher firing |
| `S5 vs Matched_RestingGap_S0_Asym_CC` | `+0.000166 ± 0.000271` | `[+0.000040, +0.000293]` | `14/0/6` | `0.012079` | Symmetric pullback + lower `h_bar` |
| **`S5 SmoothDamped vs BlindFixedBg`** | `+0.000006 ± 0.000040` | `[-0.000013, +0.000025]` | `8/3/9` | `0.808365` | **NULL on PTB** (`S5` homeostasis adds zero NLL) |
| **`S5 RestingGap vs OldGap`** | `+0.000006 ± 0.000155` | `[-0.000067, +0.000078]` | `10/0/10` | `0.919998` | **NULL on PTB** (`RestingGap` adds zero NLL) |
| **`S5 vs NoOsc` (All Top-1 Δ)** | `+0.000000 ± 0.000116` | `[-0.000054, +0.000055]` | `2/16/2` | `1.000000` | **NULL on PTB** (probabilistic NLL/MRR calibration only) |

### D5.3–D5.4 `[m3]`–`[m4]` Strict Causality Confirmation & Full-`n = 20` `Probe A` `Oracle − Live` Forensics

- **`[m3]` `Probe B` Strictly Causal Streaming Verified Clean:** Re-testing `step_causal_token` across `12` prefix cuts with `+50` randomly mutated future tokens confirms exact **`max_abs_state_diff = 0.0`** (matching sealed `20`-seed `s54_strict_causal_prefix_diff = 0.0`). Only the docstring (`d436_probes.py` L1846, L1850–1851) is inaccurate: actual code (L1979, L2015–2021) samples 4 *distinct* entities (`replace=False`) in `store_mode='entity_to_transported'` and tests non-Abelian order sensitivity via `z_swapped` in the 48-way candidate matrix (L1996).
- **`[m4]` Full-`n = 20` `Probe A` `Oracle − Live` Forensics (`3422` queries, `max |diff| = 0.000e+00`):** Under sealed `birth_trace_norm = 0.05` & `sigma_noise = 0.008`, `Oracle − Live = -0.001234 ± 0.011677` (`W/T/L = 7/5/8`, `p = 0.719727`), with `Live > Oracle` on **`8/20`** seeds (`44` queries `Live > Oracle` vs `41` `Oracle > Live`). Those `44` flipped queries are exclusively razor-thin cosine near-ties (oracle top-2 cosine margin median `0.006360`, mean `0.010417`, max `0.042367`). Reducing `birth_trace_norm -> 1e-6` and `sigma_noise -> 0.0` (leaving only `RestingGap` thermal `sigma_gap = 0.01` initial-radius jitter) cuts `Live > Oracle` queries from `44` to `31` vs an exact symmetric `31` `Oracle > Live`, shifting mean `Oracle − Live` back positive to **`+0.000658`** (`8/20` seeds slightly negative by finite-sample `sigma_gap` symmetry), proving **zero label leak and zero argmax**.

## 6. Superseding Prose Retractions, Code/Docstring Errata & Honest `d435` Closure Ledger

### 6.1 Explicit Superseding Retractions of Overclaimed Prose in `REPORT.md` & Locked Docstrings

| File & Exact Line(s) | Original Locked Text / Claim | Superseding Read-Only Correction (Authoritative) |
|---|---|---|
| `REPORT.md` L5, L26, L36, L76–78 (`generate_report.py` L177–180, L207–210) | Claims Module 26 `Om_dot_a` is `ACTIVE IN-EPISODE`, `YES — ALL 5 OF 5 ORGANS!`, `d435 M2` closed, and cites `F: 0.0071 -> 3630.5508` without `F_mid` | **RETRACTED (`[M1]`):** Module 26 Phase A RK4 is causally inert (`Full − NO_M26 = +0.000000` across `n=20`), runs once pre-episode on a discarded `body_adapt` (`enable_live_module26=False` on eval episodes), and contributes only `0.00010%` of curvature (`F_init=0.0071 -> F_mid=0.0099 -> F_final=3630.55`). Only `wire.live_om_a` transport evaluation (`expm` driven by pre-episode Phase B `dexp^-1`) is genuinely non-passive (`||Δz_work||_2 = 0.6734`). |
| `REPORT.md` L22, L201, L203 (`generate_report.py` L162, L494, L499) | Claims `SmoothDampedBgHbar` `eliminates d435's OldGap Probe E collapse`, `OldGap Collapse Cured!`, `permanently curing d435's 0.7732 OldGap collapse!` | **RETRACTED (`[M3]`):** Directly contradicted by failed gate `s53_old_gap_probe_e_no_collapse_ge` (`0.829167 < 0.86`, `8/20` seeds `< 0.86`, seed `43616 = 0.3750`). `SmoothDamped_OldGap` regresses `-0.071875` (`p = 0.001343`) below `Uncond_OldGap`. **`RestingGap`** stabilizes `Probe E` (`0.985938`); `SmoothDamped` cures `43428` (`7 -> 0` both gaps). |
| `REPORT.md` L29, L87 (`generate_report.py` L190–194) | Claims `d435 M3 Closed` across clean + Byzantine multi-donor attacks | **SCOPED (`[M2]`):** `SoftHybrid` (`tau_gate=0.33, p_soft=0.5`) solves noisy/incoherent Byzantine donors (`byz_alg <= 0.33`, e.g., `bias_prob = 0.35`), but collapses to `0.1778` at `bias_prob = 0.60` (`byz_alg = 0.4377`) where `S4_PowerP4` retains `0.5667`, while clean `exp_next_15` sits on a `tau_gate = 0.40` cliff (`Qwen3-4B = 0.3841`). |
| `REPORT.md` L28, L201, L204 (`generate_report.py` L186–188, L503) | Claims `d435 m2 Closed` generally for unimodal coherent-drift discovery guard | **SCOPED (`[M4]`):** Exact `0` FP on unimodal `n_ops = 0` drift/noise and uniform active ops `>= 0.25 rad`, but collapses to `op_F1 = 0.0000` on spread ops `[0.25..1.25]`, `0.0500` on `fill=0.25 + op=0.80`, `0.0000` at `theta_op = 0.20`, and `FP = 400/800` on bimodal `n_ops = 0` background drift. |
| `REPORT.md` L37 (`S5-2` Coupling Matrix) vs `d436_probes.py` L1328–1335 | Lists `S5-2` Part C (`m_anchor = 4`, `D6`) under `SoftHybrid` | **ERRATUM (`[m4]`):** Locked code (`d436_probes.py` L1328–1335) calls `estimate_grounded_equivariance_precision(..., power = 4.0)`, NOT `SoftHybrid` (both achieve `1.0000` / `1.0000` on `1/4` Byz; `2/4` Byz collapses to `0.1219`). |
| `d436_probes.py` L1846, L1850–1851 vs L1979, L1996, L2015–2021 | Docstring claims `Probe B` stream embeds order-swapped twins sharing `e_0` (`[e_0, op_a, op_b, v_0, e_0, op_b, op_a, v_1, ...]`) | **ERRATUM (`[m3]`):** Code constructs `[e_0, o_{0,1}, o_{0,2}, ..., e_3, o_{3,1}, o_{3,2}]` on 4 *distinct* entities (`replace=False`, `store_mode='entity_to_transported'`) and tests order sensitivity via `z_swapped` in the 48-way candidate matrix (L1996). Prefix-invariance causality is verified exact `0.0`. |
| `d436_discovery.py` L27 & `d436_probes.py` L17, L1076 | Docstrings cite `tau_gate = 0.35` | **ERRATUM (`[m4]`):** Locked `D436Config.s52_soft_tau_gate = 0.33` (material because `[0.33, 0.40]` brackets `Qwen3-4B`'s `0.3841` cliff on `d3_dihedral_d4`). |
| `d436_probes.py` L26 vs `run_d436.py` L145 / `PREREG_LOCK.json` | Docstring cites `Oracle - Live >= -0.01` | **ERRATUM (`[m4]`):** Locked gate `s53_probe_a_live_within_oracle_ceiling` uses threshold `>= -0.05` (actual sealed mean = `-0.001234`; zero leak/argmax verified in `D5.4`). |

### 6.2 Honest Superseding 5-of-5 Organ-Coupling Matrix (`S5-1..S5-6` — Supersedes `REPORT.md` §2.1)

| Rung / Probe | Organ 1: Module 26 `Om_dot_a` | Organ 2: `d436_discovery` | Organ 3: Multi-Sector `tau_s` | Organ 4: Live `wire.transport_step` | Organ 5: `I_outer (+) Q_in` `C0/C1` | Honest Coupling Status |
|---|---|---|---|---|---|---|
| **`S5-1`** | **Pre-episode Phase A inert (`Δ=+0.000000`); Phase B `dexp^-1` pre-episode on discarded `body_adapt`** (`enable_live_module26=False` in eval) | **Active** (90% WT-2 fillers) | **Active** (`K=3` soft-gated) | **Active & non-passive** (`expm(live_om_a)`, `||Δz||_2 = 0.6734`) | **Active** (`12+12`, `0.0` drift) | **Organs 2–5 YES + Active `live_om_a` transport; Organ 1 live in-episode M26 NO (`[M1]`)** |
| **`S5-2`** | Inactive | Inactive (per-sector Procrustes) | **Active** (`SoftHybrid` clean + Byz6; **`power=4.0`** on `D6` `m=4`) | Inactive (sector mats routed to `C0`) | **Active** (`32+0` / `48+0`, live `C0`) | Modular (`tau_s -> C0`; correlated-bias boundary `[M2]`) |
| **`S5-3`** | Inactive | Inactive | Inactive | Inactive (`wire = None`) | **Active** (`128+0` / `64+0`, gap-matched) | Core Memory Spine (`43428` cured; `OldGap Probe E` fails `[M3]`) |
| **`S5-4`** | Inactive | **Active** (binding-op discovery) | Inactive (single clean sector) | **Active** (`8.0` causal steps/ep) | **Active** (`12+12`, `0.0` prefix diff) | Organs 2, 4, 5 YES (Zero-Lookahead Verified) |
| **`S5-5`** | Inactive | Inactive | Inactive | Inactive (`wire = None`) | **Active** (`80+0` PTB / `64+0` `D13`) | Core Language Fast Bank (S5 upgrades null on PTB `[m2]`; `D13` `[m1]`) |
| **`S5-6`** | Inactive | **Active** (unimodal guard — scoped `[M4]`) | Inactive | Inactive (`wire = None`) | **Active** (`128+0` / `192+0`, dual-gap) | Core Detached Spine (`RestingGap` stabilizes `Probe E` `[M3]`) |

### 6.3 Authoritative Closure Status of `d435` Findings (`M1`–`M4`, `m1`–`m5`)

| `d435` Item | Claimed in `REPORT.md` | Authoritative Post-Addendum Status |
|---|---|---|
| `d435 M1` (`RestingGap` attribution & `OldGap Probe E` cure) | Closed | **PARTIAL (`[M3]`)**: `RestingGap` attribution, gap-matching on `Probe A`/`PTB`, and dual-gap `43428` cure (`7 -> 0`) are **CLOSED**; `OldGap Probe E` collapse is **NOT CLOSED** (`0.8292 < 0.86`, `-0.0719` vs `Uncond`, `p = 0.001343`). |
| `d435 M2` (True 5-of-5 live Module 26 `Om_dot_a` closed loop) | Closed | **PARTIAL (`[M1]`)**: Passive `crystallized_om4` is replaced by active `wire.live_om_a` (`expm` transport verified non-passive), **but** Module 26 Phase A is causally inert (`Δ = +0.000000` across `n = 20`) and Phase B `dexp^-1` runs pre-episode on discarded `body_adapt` (`enable_live_module26=False` in eval). |
| `d435 M3` (Wave 19 `SoftHybrid` pooling on real + Byzantine) | Closed | **PARTIAL (`[M2]`)**: Clean `exp_next_15` + noisy Byzantine (`bias_prob = 0.35`) pass, **but** correlated-bias Byzantine (`bias_prob >= 0.60`, `byz_alg > tau_gate`) collapses `SoftHybrid` (`0.1778` vs `S4_P4 = 0.5667`) across the razor-thin `[0.23, 0.38]` `tau_gate` cliff. |
| `d435 M4` (`Probe D-PTB` sequential look & gap-matching) | Closed | **CLOSED** (2nd look disclosed, comparators gap-matched, de-bundled shares & all strata reported; note `[m2]` null S5 upgrade deltas on PTB). |
| `d435 m1` (Programmatic hyperparameters in `REPORT.md`) | Closed | **CLOSED** for numeric interpolation (note remaining hardcoded prose `[M3]` and docstring drifts `[m4]` logged above). |
| `d435 m2` (Unimodal coherent-drift discovery guard) | Closed | **SCOPED / PARTIAL (`[M4]`)**: Exact `0` FP on unimodal `n_ops = 0` drift/noise and uniform active ops `>= 0.25 rad`; breaks under bimodal `n_ops = 0` drift, heterogeneous/mixed active op spectra, moderate filler drift `0.25 + op=0.80`, and `theta_op <= 0.20 rad`. |
| `d435 m3` (Strictly causal single-token `Probe B`) | Closed | **CLOSED** (`0.0` bit-exact prefix invariance verified under mutated future tails; docstring erratum `[m3]` logged). |
| `d435 m4` (Anti-passive-metadata live `wire.live_om_a`) | Closed | **CLOSED** for `wire.live_om_a` transport evaluation (`||Δz_work||_2 = 0.6734` mean across `n = 20` on mid-episode mutation), though Module 26 Phase A remains decoupled (`[M1]`). |
| `d435 m5` (Explicit stability clamps & `RestingGap` disclosure) | Closed | **CLOSED**. |

## 7. Stage `S6` Architectural & Verification Backlog (Derived Directly From `D1`–`D5`)

1. **True In-Episode Sensory-Coupled Module 26 (`[M1]` / `d435 M2`):** Remove the pre-episode discarded `body_adapt` and `enable_live_module26=False` split. Couple `Om_dot_a` directly to streaming sensory transition residuals inside ONE persistent `LivingMindS6Body` episode so Phase A + `dexp^-1` is a single unified metriplectic flow, and verify a non-zero causal contrast `Full − NO_M26` (plus curvature gate checking `F_mid` separately from `F_final`) rather than comparing solely against an unlearned random Cartan strawman.
2. **Cross-Sector Consensus / Grounded Defense Against Correlated-Bias Byzantine Donors (`[M2]` / `d435 M3`):** Replace purely single-sector scalar `(tau_gate, p_soft)` weighting with combined single-sector algebraic consistency AND cross-sector pairwise manifold agreement (`estimate_cross_sector_consensus_precision`, Wave 18 Thm 1(c)) or adaptive consensus-gated tempering so self-consistent correlated-bias adversaries (`bias_prob >= 0.60`, `byz_alg > 0.40`) are rejected without zeroing clean `Qwen3-4B` (`0.3841`) on `d3_dihedral_d4`.
3. **Headroom-Free `OldGap` Anti-Starvation Homeostasis (`[M3]` / `d435 M1`):** Eliminate the `OldGap Probe E` vs `43428` tradeoff caused by Michaelis-Menten velocity throttling near `h_cap = 0.85` (e.g., gate crowding damping strictly on active-register saturation / spare exhaustion `n_act / M` rather than throttling early recruitment on an uncrowded `M = 128` bank!) and make report prose conditional on gate pass/fail status.
4. **Distribution-Free Multi-Scale Discovery Guard (`[M4]` / `d435 m2`):** Replace global `sd_coh` in `bnd_sdr = (min(g_coh) - max(g_non)) / (sd_coh + sd_non)` with lower-tail separation against the non-coherent null distribution (`(min(g_coh) - max(g_non)) / max(sd_non, 1e-4)` or per-token robust upper-tail z-score relative to non-coherent tokens), and restrict internal bimodal splitting strictly to regimes where background fillers cross `g_oob_floor` rather than splitting heterogeneous real operator spectra (`[0.25..1.25]`, `3@0.30 + 3@Haar`).
5. **Clean `D13` Benchmark Vector Construction & Docstring CI Hygiene (`[m1]`, `[m3]`, `[m4]`):** Remove the `0.36 - h2^2` positive-background oscillator dump in `D13` (use fixed constant background energy or pure 2-cue construction with exact constant `g1_eff`) so the settling benchmark has zero background-multiplicity confound, and assert docstring/code hyperparameter parity in pre-lock CI.

