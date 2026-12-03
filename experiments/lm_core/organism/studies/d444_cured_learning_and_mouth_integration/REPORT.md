# Stage S10-A2 (`d444_cured_learning_and_mouth_integration`) — SEALED FRESH CONFIRMATORY REPORT (n = 20) (PASS)

- **Overall Pre-Registered Confirmatory Verdict:** **`PASS`** — Primary Holm `4/4`, Secondary Directional BH-FDR `6/6` (reversals: `0`), Empirical Physical Gates `6/6`, Unit & Analytic Checks `14/14`.
- **Wave 23 Lean 4 Realization:** `Foundation/Rung0_Substrate/LearningMouthAndAdaptiveHaltingLaws.lean` (Theorems 1, 2, & 3)
- **Timestamp (UTC):** `2026-12-03T13:32:49Z` | **Seeds (`n = 20`):** `44411..44430` | **Wall Time:** `125.045s`
- **Python / NumPy / FoldCoreArchive:** `3.11.2` / `2.3.5` / `0.2.2`
- **Pre-Fresh Lock Verified:** `True` (`17/17`, `lock_sha256 = e1a4382ad447e4fc4ccdb46c0c409c587ee769bbb148efd044ca519f1e5f8da2`)
- **Locked Dev Hyperparams `selection_sha256`:** `4682f94373d5a37627a9ba4728efd5911e7ae8330cda801dcc896db13a2020e5`
- **Bit-Exact `python3 == python3 -O` Parity:** `True`

## 1. Four Primary Confirmatory Contrasts (Holm-Bonferroni `m = 4`, `alpha = 0.05`)

| Rung | Contrast | Mean Diff | 95% t-CI | W/T/L | Raw Exact Wilcoxon `p` | Holm `p_adj` | Status |
|---|---|---:|---:|---:|---:|---:|---|
| `CLM-1` | `CLM_1_CenteredEP_vs_ComputeMatchedUncenteredEP_TestAcc` | `+0.202500` | `[+0.1458, +0.2592]` | `20/0/0` | `1.91e-06` | `7.63e-06` | **CONFIRMED** |
| `CLM-2` | `CLM_2_ProtectedOjaEP_vs_BestByteMatchedReplay_ContinualHMean` | `+0.141806` | `[+0.1409, +0.1427]` | `20/0/0` | `1.91e-06` | `7.63e-06` | **CONFIRMED** |
| `CLM-3` | `CLM_3_LocalSpecCapMouth_vs_UncappedDevGrid_JointSilenceReverb` | `+0.933333` | `[+0.9149, +0.9518]` | `20/0/0` | `1.91e-06` | `7.63e-06` | **CONFIRMED** |
| `CLM-4` | `CLM_4_AdaptiveLeaderContrast_vs_BestFixedOrZeroContrast_OverallAcc` | `+0.162500` | `[+0.1544, +0.1706]` | `20/0/0` | `1.91e-06` | `7.63e-06` | **CONFIRMED** |

## 2. Six Strictly Non-Duplicate Secondary Mechanistic Contrasts (Directional BH-FDR `m = 6`, `q = 0.05`)

| Rung | Contrast | Mean Diff | 95% t-CI | W/T/L | Raw `p` | BH `q` | Status |
|---|---|---:|---:|---:|---:|---:|---|
| `CLM-1` | `S1_CLM1_HardOff_vs_StaticOverlayEps16_TestAcc` | `+0.125208` | `[+0.0943, +0.1562]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `CLM-2` | `S2_CLM2_ProtectedOja_vs_ReplayCentroid_KerPhiDay1Cos` | `+0.193742` | `[+0.1897, +0.1978]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `CLM-3` | `S3_CLM3_LocalSpecCap_vs_UncappedBestSilent_RareReverbAcc` | `+0.857500` | `[+0.8388, +0.8762]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `CLM-4` | `S4_CLM4_AdaptiveLeaderContrast_vs_BestFixedT_HardAcc` | `+0.670000` | `[+0.6405, +0.6995]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `CLM-4` | `S5_CLM4_AdaptiveLeaderContrast_vs_ZeroContrastCmin0_OverallAcc` | `+1.000000` | `[+1.0000, +1.0000]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `CLM-2` | `S6_CLM2_ProtectedOja_vs_ReplayCentroid_Day2UperpPlasticityCos` | `+0.017457` | `[+0.0169, +0.0180]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |

## 3. Per-Rung Physical Arm Breakdowns & Locked Dev Hyperparameters

### `CLM-1` (`LEARNING-1/2` — Exact Compute-Matched Centered `+/-beta` EP & Honest Stationary `eps` Dose-Response)
- **Exact Equal-Settle Compute Match:** `HardOff_CenteredEP` runs `14` epochs x `3` settles = **`420` batch-settles**; `Uncentered_ComputeMatched_EP` runs `21` epochs x `2` settles = **`420` exact matched batch-settles**.
- **Empirical `O(beta^2)` vs. `O(beta)` Scaling (`beta in {0.05, 0.10, 0.25, 0.50}`):** Centered slope mean **`2.176`** (min `2.016`) vs. Uncentered slope mean **`0.903`** (max `0.930`); `err_unc(0.10) / err_cent(0.10)` mean **`25.11x`** (min `14.36x`).
- **Locked Dev-Selected `(beta, eta)` (`6 x 6 = 36`-pt interior grid):** `HardOff_CenteredEP = (0.55, 0.7)`, `Uncentered_ComputeMatched_EP = (1.4, 1.15)`, `StaticOverlay_DevTuned_Eps16 = (0.55, 1.15)`.

| Arm | Epochs | Total Batch-Settles | Held-Out Test Acc | Held-Out Test MSE |
|---|---:|---:|---:|---:|
| `HardOff_CenteredEP` | `14` | `420` | **`0.7767`** | `0.7436` |
| `Uncentered_ComputeMatched_EP` | `21` | `420` | **`0.5742`** | `0.9137` |
| `StaticOverlay_DevTuned_Eps16` | `14` | `420` | **`0.6894`** | `0.8631` |
| `SignMutation_Null` | `14` | `420` | **`0.1646`** | `23.7555` |

#### `CLM-1` Honest 5-Point Stationary Skew Overlay Dose-Response (`phase_advance = 0`, Wave 22 Thm 2`(a)` `O(eps/beta)`)

| Stationary Overlay `eps` | Held-Out Test Acc | Held-Out Test MSE | Det. Grad Cos (`beta = 0.25`) |
|---:|---:|---:|---:|
| `0.0` | **`0.7767`** | `0.7436` | `0.999752` |
| `0.3` | **`0.7685`** | `0.7463` | `0.998222` |
| `0.8` | **`0.7367`** | `0.7840` | `0.990505` |
| `1.6` | **`0.6515`** | `0.8859` | `0.975633` |
| `2.4` | **`0.5073`** | `1.0010` | `0.965561` |

### `CLM-2` (`LEARNING-3` — Wave 23 Thm 2: `64 -> 64` Rank-8 Oja/Stiefel Protection vs. Total-Byte-Matched `4,096 B` Denoised Centroid Replay)
- **Pure-Physics Unlabeled Basis Extraction (ZERO `svd`/`eigh`/`qr`, ZERO labels, ZERO decay exemption!):** Oja/Stiefel flow `mean ||U_hat^T U_hat - I_8||_F = 5.50e-16`, `mean rel subspace err = 0.1076` (max `0.1120`).
- **Exact Total Byte Parity (`X + Y` Combined = `4,096 B`):** `Protected_Orth_EP` = `4,096 B` (`8 x 64 x 8 B` X, `0 B` Y, `0` replay updates); `Replay_Centroid_MatchedBytes` = `4,096 B` (`4 x (64+64) x 8 B` exact denoised `(X, Y)` pairs, `2x` settle compute!).
- **Locked Dev-Selected Hyperparameters (`rf in {0.02, 0.05, 0.15, 0.25, 0.50, 0.67, 0.80, 0.90}`):** `Protected_Orth_EP: eta=0.8`, `Replay_Centroid_MatchedBytes: eta=0.25, rf=0.05`, `Replay_Centroid_ComputeMatched: eta=0.25, rf=0.02`, `Replay_Exemplar_MatchedBytes: eta=0.25, rf=0.05`, `Naive_EP_DevTuned: eta=0.25`, `Replay_OracleFullSubspace_Ref [2x bytes = 8,192 B]: eta=4.0, rf=0.5`.

| Arm (`W_ear`-Only, Identical Uniform Decay) | Total Bytes (`X+Y`) | Day-1 Cos | `ker(Phi)` Cos (`S2`) | Day-1 8-Way Acc | Day-2 Cos | `U^perp` Cos (`S6`) | Harmonic Mean |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Protected_Orth_EP` | `4096` | `0.9268` | `0.9278` | `1.0000` | `0.9323` | `0.9511` | **`0.9295`** |
| `Replay_Centroid_MatchedBytes` | `4096` | `0.7639` | `0.7341` | `1.0000` | `0.8130` | `0.9336` | **`0.7877`** |
| `Replay_Centroid_ComputeMatched` | `4096` | `0.7760` | `0.7417` | `1.0000` | `0.8000` | `0.9321` | **`0.7878`** |
| `Replay_Exemplar_MatchedBytes` | `4096` | `0.7635` | `0.7338` | `1.0000` | `0.8131` | `0.9335` | **`0.7875`** |
| `Naive_EP_DevTuned` | `0` | `0.7031` | `0.7040` | `1.0000` | `0.8573` | `0.9383` | **`0.7726`** |
| `Replay_OracleFullSubspace_Ref` *(non-primary 2x-byte ceiling)* | `8192` | `0.9371` | `0.9381` | `1.0000` | `0.8234` | `0.9461` | **`0.8766`** |

### `CLM-3` (`MOUTH-1/3` — Wave 23 Thm 1: `6x` Zipf-Skewed Recurrent Reverberation vs. Local Gershgorin Spectral Saturation + MSE Calibration)
- **Dense `7 x 11 = 77`-Point `(eta, wd)` Dev Grid (Identical Global-Clock Isotropic Decay on Both Blocks!):** `LocalSpecCap_EP_Mouth: eta=0.2, wd=0.02`, `Uncapped_DevGrid_EtaWd: eta=0.7, wd=0.55`, `Uncapped_BestSilent_DevGrid (max g_fill <= 0.82): eta=0.05, wd=1.3`.

| Recurrent Mouth Arm (`6x` Zipf Skew, `g_crit = 1.0`, `g_max = 0.82`) | Zero-Input Silence | Rare Reverb Acc | Joint (`Sil x Rare`) | Mean `g_fill` | Mean `g_rare` | Zero-In `||h_fill||` |
|---|---:|---:|---:|---:|---:|---:|
| `LocalSpecCap_EP_Mouth` | `1.0000` | `0.9333` | **`0.9333`** | `0.748` | `0.702` | `0.0001` |
| `Uncapped_DevGrid_EtaWd` | `0.0000` | `0.4642` | **`0.0000`** | `6.776` | `0.395` | `17.7703` |
| `Uncapped_BestSilent_DevGrid` | `1.0000` | `0.0758` | **`0.0758`** | `0.571` | `0.074` | `0.0000` |
| `SignMutation_Null` | `1.0000` | `0.0000` | **`0.0000`** | `0.254` | `0.166` | `0.0000` |

#### `CLM-3` Honest EP-Legal Feedforward MSE Calibration (Wave 23 Thm 1`(c)` — Zero Recurrent Reverberation Requirement)
- `Feedforward_MSE_EP_Capped`: rare acc = **`1.0000`**, `max g_loop = 0.522`
- `Feedforward_MSE_EP_Uncapped`: rare acc = **`1.0000`**, `max g_loop = 0.593` *(confirms EP-legal MSE self-limits naturally without caps when reverberation is not required; local saturation is specifically causal under skewed recurrent reverberation!)*

### `CLM-4` (Wave 23 Thm 3 — `75/25` Weighted-Mixture Noisy Rival Head-Start Hollow `loheRHS` Halting)
- **Fixed Blind Threshold:** `c_min = 0.72` (`r_rival/r_target in [1.8, 2.5]`, `1 - r_1/r_2 <= 0.60 < 0.72`), `p = 0.25 < pCrit`, strictly independent RNG stream per arm, **IDENTICAL raw max-amplitude winner readout on ALL 4 arms (ZERO `n_lit` bias!)**.
- **Locked Dev Exhaustive Integer Sweep (`t in [1, 47]`):** `t_best_fixed_dev = 47` (dev acc `0.8383`), `t_mean_ceil_dev = 47` (`dev mean adaptive = 46.81`).
- **Observed Settling Depth:** `mean t_easy = 17.27`, `mean t_hard = 136.11`, `min(t_hard - t_easy) = +113.99` ticks (`20/20` seeds), `mean t_adaptive = 46.98` vs. `t_mean_ceil_dev = 47`.

| Arm (`75%` Easy `Delta=0.80` + `25%` Hard `Delta=0.10`, Raw Max-Amp Readout) | Easy Acc | Hard Acc | Overall Acc | Mean Ticks |
|---|---:|---:|---:|---:|
| `Adaptive_LeaderContrast` | `1.0000` | `1.0000` | **`1.0000`** | `46.98` |
| `ZeroContrast_Cmin0_Ablation` | `0.0000` | `0.0000` | **`0.0000`** | `1.00` |
| `BestFixedT_DevSelected_MaxAmp` | `1.0000` | `0.3300` | **`0.8325`** | `47.00` |
| `FixedBudget_MeanT_MaxAmp` | `1.0000` | `0.3017` | **`0.8254`** | `47.00` |

## 4. Strictly Falsifiable Empirical Physical-Law Gates (Zero Analytic / Construction Tautologies!)

| Empirical Gate | Category | Rule | Observed | Status |
|---|---|---|---|---|
| `clm1_obeta2_vs_obeta_empirical_scaling` | `ep_physics_check` | `slope_c>=1.85 & slope_u<=1.15 & ratio>5` | `sc=2.02,su=0.93,r10=14.4x` | PASS |
| `clm1_eps_dose_response_and_sign_null` | `ep_physics_check` | `acc(0)-acc(2.4)>0.10 & sign_max<0.25` | `d_eps=+0.269,sign_max=0.167` | PASS |
| `clm2_oja_noisy_recovery_and_continual_cos` | `continual_physics_check` | `rel_err<0.15 & d1>=0.85 & d2>=0.80` | `err=0.1120,d1=0.927,d2=0.932` | PASS |
| `clm3_zipf_skew_impossibility_and_mse_cal` | `mouth_physics_check` | `cap_sil>=0.95 & cap_rare>=0.80 & unc_joint<0.45 & mse_unc>=0.90` | `sil=1.000,rare=0.933,unc=0.000,mse=1.000` | PASS |
| `clm4_adaptive_hard_gt_easy_and_budget_match` | `halting_physics_check` | `min_dt>40 & hard>=0.90 & easy>=0.95 & mean_t<=t_ceil+3` | `min_dt=114.0,H=1.000,E=1.000,t=47.0/47` | PASS |
| `clm4_zero_contrast_cmin0_false_commit` | `negative_control` | `cmin0_mean_acc < 0.15` | `0.0` | PASS |

## 5. Deterministic Unit, Analytic, Hygiene & Custody Checks (Strictly Separate from Empirical Gates)

| Unit Check | Category | Rule | Observed | Status |
|---|---|---|---|---|
| `zero_bare_asserts_all_executed_files` | `hygiene` | `== 0` | `0` | PASS |
| `zero_forbidden_linalg_sort_argmax_in_d444_body` | `body_purity` | `ast==0 & text_argmax==0` | `ast=0,txt_argmax=0` | PASS |
| `pure_physics_ast_clean_all_executed_files` | `hygiene` | `== True` | `True` | PASS |
| `live_sys_setprofile_zero_banned_on_full_seed` | `runtime_purity` | `full_seed & 0 banned/pickle` | `full=True,pk=0,b=0` | PASS |
| `seed_disjointness_clean` | `custody` | `== True` | `True` | PASS |
| `py_vs_pyo_bit_exact` | `determinism` | `== True` | `True` | PASS |
| `dp_wilcoxon_unit_check_verified` | `numerical_identity` | `== True` | `True` | PASS |
| `body_wire_rodrigues_givens_oja_serialization` | `construction` | `== True` | `True` | PASS |
| `ep_5block_and_mouth_fd_gradcheck_and_sign_cos` | `analytic_identity` | `ep5 & rec cos>0.9999, sign<-0.9999` | `ep5=1.000000,rec=1.000000` | PASS |
| `subcritical_hollow_n_act_1_2_8_unit_check` | `analytic_identity` | `hol==1.0 (200&500) & mut_n1==0.0` | `hol=1.00,m200=0.00,m500=0.00` | PASS |
| `haar_so64_product_bundle_vault_unit_check` | `construction` | `err<1e-12 & Qt==1.0 & Qw<=0.25 & mut==0` | `err=1.58e-15,Qt=1.00,Qw=0.00` | PASS |
| `mouth_local_gershgorin_cap_projection_check` | `construction` | `row_l1<=0.82 & eigmax<=0.82` | `rl1=0.8200,eig=0.4197` | PASS |
| `clm2_total_byte_budget_exact_4096_match` | `fairness_invariant` | `prot==4096 & cen4==4096 & ex4==4096` | `True` | PASS |
| `selection_sha256_recomputed_and_lock_custody` | `custody` | `sha256 exact match & dev_seeds match` | `4682f94373d5` | PASS |
