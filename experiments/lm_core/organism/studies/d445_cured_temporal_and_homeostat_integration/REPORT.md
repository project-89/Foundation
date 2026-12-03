# Stage S10-B2 (`d445_cured_temporal_and_homeostat_integration`) — SEALED FRESH Report (PASS)

- **Overall Pre-Registered Confirmatory Verdict:** **`PASS`** — Primary Holm `4/4` (`alpha = 0.05`), Secondary Directional BH-FDR `6/6` (`q = 0.05`, reversals: `0`), Empirical Physical Gates `8/8`, Unit & Construction Checks `15/15`.
- **Timestamp (UTC):** `2026-12-03T13:25:09Z` | **Seeds (`n = 20`):** `44511..44530` | **Wall Time:** `66.567s`
- **Python / NumPy:** `3.11.2` / `2.3.5`
- **Pre-Fresh Lock Verified:** `True` (`11/11`, `lock_sha256 = 48b249ed37edf1070c2b0ec31c04f6c148c1bcc1ea286eb8a967a7d6d4588f7a`)
- **Locked Dev Grid `selection_sha256`:** `c3cc159a9290a0af3b4cea8dc61d52b0bd013af57930cada572c4188f73a2626` (grid wall time: `85.82s`)
- **Bit-Exact `python3 == python3 -O` Parity:** `True`

## 1. Four Primary Confirmatory Contrasts (Holm-Bonferroni `m = 4`, `alpha = 0.05`)

| Rung | Contrast | Mean Diff | 95% t-CI | W/T/L | Raw Exact Wilcoxon `p` | Holm `p_adj` | Verdict |
|---|---|---:|---:|---:|---:|---:|---|
| `CTH-1` | `CTH_1_ResonanceCommitSlot_vs_BestBaseline_EqualNormCreditAcc` | `+0.202917` | `[+0.1799, +0.2259]` | `20/0/0` | `1.91e-06` | `7.63e-06` | **CONFIRMED** |
| `CTH-2` | `CTH_2_GatedWireGatedCredit_vs_Best2x2Baseline_NonAbelianAcc` | `+0.376563` | `[+0.3254, +0.4277]` | `20/0/0` | `1.91e-06` | `7.63e-06` | **CONFIRMED** |
| `CTH-3` | `CTH_3_EndogenousC4_vs_81ptBestStatic_UniformInitScaleTransfer` | `+0.464375` | `[+0.4546, +0.4741]` | `20/0/0` | `1.91e-06` | `7.63e-06` | **CONFIRMED** |
| `CTH-4` | `CTH_4_EndogenousMultiphase_vs_BestComparator_JointLifeScore` | `+0.539583` | `[+0.5246, +0.5546]` | `20/0/0` | `1.91e-06` | `7.63e-06` | **CONFIRMED** |

## 2. Six Strictly Non-Duplicate Secondary Mechanistic Contrasts (Directional BH-FDR `m = 6`, `q = 0.05`)

| Rung | Contrast | Mean Diff | 95% t-CI | W/T/L | Raw `p` | BH `q` | Status |
|---|---|---:|---:|---:|---:|---:|---|
| `CTH-1` | `S1_CTH1_NoisyResonanceOverlap_vs_TrueEMA_Lag32Acc` | `+0.375000` | `[+0.3140, +0.4360]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `CTH-2` | `S2_CTH2_GatedWireGatedCredit_vs_GatedWireEMACredit_MatchedWM` | `+0.416563` | `[+0.3454, +0.4877]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `CTH-2` | `S3_CTH2_GatedWireGatedCredit_vs_CommutingWireI_WireCausality` | `+0.724375` | `[+0.7129, +0.7359]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `CTH-3` | `S4_CTH3_PhaseSwapRobustness_Endogenous_vs_BestStatic` | `+0.476042` | `[+0.4551, +0.4970]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `CTH-3` | `S5_CTH3_WorstCellMinRegime_M256_ZeroRetuneTransfer` | `+0.967500` | `[+0.9485, +0.9865]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `CTH-4` | `S6_CTH4_PhysicalThermalErosionProtection_Day1Ret_vs_AlwaysHot` | `+0.872917` | `[+0.8534, +0.8924]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |

## 3. Five Mandatory Physical-Causality Kill-Test Receipts (Curing All `d443` Blockers & Majors)

| Law | Kill-Test | Observed Receipt | Requirement |
|---|---|---|---|
| **Law 1** | Zero scripted arm/regime/drift branches (`CTH-4` uniform Langevin-Hebbian law) | `Endo D1_ret - AlwaysHot D1_ret = +0.8729` (`raw_norm=1.107 -> cap=1.050`) | `>= +0.25` pure ODE thermal erosion |
| **Law 2a** | Causal `SO(64)` wire kill-test (`CTH-2` `CommutingWire_I_Ablation`) | `GatedWire_GatedCredit - CommutingWire_I = +0.7244` (`AbelianNonId (AB/BA) = 0.4881`) | `>= +0.25` drop when `Q = I` |
| **Law 2b** | Causal `SO(64)` wire kill-test (`CTH-4` `WireFrozen_Identity_Ablation`) | `Endogenous_joint - WireFrozen_joint = +0.5910` (`wire steps = 8.0`, `I_outer drift = 0.0e+00`) | `>= +0.25` drop when `Q_in = I` |
| **Law 3** | Identical uniform `[-pi, pi]` initial phases + Phase-Swap Robustness (`CTH-3`) | `max R_init (M64/M256) = 0.115/0.057`; `PhaseSwap Endo = 0.9885` (`Crit = 1.0000`, `diff = +0.4760`) | Uniform init & PhaseSwap survival |
| **Law 4** | Equal-norm (`||x_t|| == 1.0`) endogenous `C0` resonance gating (`CTH-1`) | `max|||x||-1| = 2.2e-16`; `CommitSlot = 0.9610` vs `TrueEMA = 0.7342` vs `NormPow8 = 0.7282` | Exact `||x||=1.0`, zero `NormPow8` shortcut |
| **Law 5** | True `2x2` (`WM x Credit`) factorial (`CTH-2` matched gated WM credit gap) | `Pure Credit (GatedWire_Gated - GatedWire_EMA) = +0.4166` | `Pure WM (GatedWire_Gated - EMAWM_Gated) = +0.4756` | `>= +0.20` on BOTH orthogonal axes |

## 4. Per-Rung Physical Arm Breakdowns & Locked Dev Hyperparameters

### `CTH-1` (`TEMPORAL-1/2` — Equal-Norm `||x_t|| == 1.0` Endogenous `C0` Resonance-Gated Delayed Credit)
- Locked Dev Hyperparameters (`117`-pt dev grid incl. `rho = 1.0` un-decayed sum & reward baseline; unsupervised 1D 2-means `theta_res=0.715607`): `CommitSlot: eta=220.0`, `TrueEMA_WithBaseline: rho=1.0, eta=128.0, base=True`, `NormPow8: rho=1.0, eta=128.0, base=True`, `BPTT_Oracle_Ref [full-episode reverse-mode]: eta=220.0`.
- Endogenous `C0` Resonance Gate: Standard `prec=0.9995, rec=1.0000, F1=0.9998` | Noisy Resonance-Overlap (`S1`, `L=32`, equal norm): `prec=0.9471, rec=0.7510, F1=0.8372`.

| Arm (`CTH-1` Equal-Norm Shared 64-D Ear) | `L = 8` | `L = 16` | `L = 32` | Mean (`L in {8,16,32}`) |
|---|---:|---:|---:|---:|
| `CommitSlot_ResonanceGated_EP` | `0.9604` | `0.9617` | `0.9608` | **`0.9610`** |
| `TrueEMA_WithBaseline_DevGridWinner` | `0.7821` | `0.7283` | `0.6921` | **`0.7342`** |
| `NormPow8_EqualNorm_Null` | `0.7950` | `0.6863` | `0.7033` | **`0.7282`** |
| `OneStep_Elig_Null` | `0.2596` | `0.2317` | `0.2404` | **`0.2439`** |
| `NullBroadcast_GlobalScalar` | `0.2850` | `0.2729` | `0.2687` | **`0.2756`** |
| `ShuffledOutcome_Null` | `0.2821` | `0.3342` | `0.3071` | **`0.3078`** |
| `BPTT_Oracle_Ref` *(full-episode reverse-mode ceiling)* | `0.9600` | `0.9575` | `0.9575` | **`0.9583`** |
| `CommitSlot_NoisyOverlap_L32` *(S1 equal-norm noisy overlap, F1=0.837)* | — | — | **`0.9213`** | — |
| `TrueEMA_NoisyOverlap_L32` *(S1 matched stream)* | — | — | `0.5463` | — |

### `CTH-2` (`TEMPORAL-3` — Equal-Norm `2x2` Factorial & Non-Abelian `S_3` 2-Hop Delayed Credit)
- Episode: `pre=4 -> Cue_1 in {A,B} -> mid=6 -> Cue_2 in {A,B} -> post=12 -> r_23` (`||x_t|| == 1.0` on ALL 24 ticks). Target: `(A,B)->0, (B,A)->1, (A,A)->2, (B,B)->3`.
- Locked Dev Hyperparameters (`116`-pt dev grid): `GatedWire_GatedCredit: eta=64.0`, `GatedWire_EMACredit: rho_e=1.0, eta=16.0, base=True`, `EMAWM_GatedCredit: rho_s=0.86, eta=16.0`, `CommutingWire_I: eta=4.0`, `BPTT_2Hop_Oracle_Ref: eta=64.0`.

| Arm (`CTH-2` 2x2 Factorial + Non-Abelian `SO(64)` Wire) | All-4 Order Acc | Order-Pair `(AB/BA)` Acc |
|---|---:|---:|
| `GatedWire_GatedCredit` | **`0.9744`** | `0.9625` |
| `GatedWire_EMACredit` | **`0.5578`** | `0.5925` |
| `EMAWM_GatedCredit` | **`0.4988`** | `0.2863` |
| `CommutingWire_I_Ablation` | **`0.2500`** | `0.2250` |
| `OneStep_Elig_Null` | **`0.2269`** | `0.2056` |
| `AbelianNonIdWire_Diag` *(non-identity commuting diagnostic)* | **`0.7128`** | `0.4881` |
| `BPTT_2Hop_Oracle_Ref` *(full-episode reverse-mode ceiling)* | **`0.9778`** | `0.9688` |

### `CTH-3` (`HOMEOSTAT-2` — `2x3` Factorial With IDENTICAL Uniform `[-pi, pi]` Initial Phases, `M = 64 -> 256` Transfer & Phase-Swap)
- Threshold calibration: **`unsupervised_1d_2means_pooled_unlabeled`** (ZERO regime labels!): `R_thresh=0.5021`, `nov_thresh=0.2353`.
- Locked `9x9 = 81`-pt `BestStatic_DevGridWinner`: `(T=0.26, h_bar=0.84)` (dev 6-cell mean `0.5389`).
- Operating points: `Cold=(0.02, 0.28)`, `Crit=(0.0, 0.74)`, `Hot=(0.56, 0.94)`.
- Endogenous Regime Accuracy: `M=64: 1.0000` | `M=256 (0-retune): 1.0000` | `PhaseSwap M=64: 1.0000` | Oracle Capture Ratio (CRN-paired): **`1.0000`**.

| Arm (`CTH-3` 2x3 Factorial) | `M = 64` | `M = 256` (0-retune) | Joint Mean | `occ = 0.25` | `occ = 0.75` | Min 6-Cell `M = 256` | PhaseSwap `M = 64` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Endogenous_C4_Selector` | `0.9912` | `0.9942` | **`0.9927`** | `0.9946` | `0.9908` | `0.9675` | `0.9885` |
| `BestStatic_DevGridWinner` | `0.5271` | `0.5296` | **`0.5283`** | `0.5442` | `0.5125` | `0.0000` | `0.5125` |
| `OracleRegime_UpperBound` *(CRN oracle ceiling)* | `0.9912` | `0.9942` | **`0.9927`** | `0.9946` | `0.9908` | `0.9675` | — |

#### `CTH-3` Full 6-Cell Breakdown (`occ in {0.25, 0.75}` x `{Cold, Crit, Hot}` — Confirming Uniform `R_init` -> Dynamic `R_probe`)

| Scale | Cell (`occ` x Regime) | `Endogenous_C4` | `BestStatic` | `OracleRegime` | `R_init` | `R_probe` | `nov_probe` |
|---|---|---:|---:|---:|---:|---:|---:|
| `M64` | `occ25_Cold_Consolidation` | **`1.0000`** | `0.0150` | `1.0000` | `0.110` | `0.987` | `0.003` |
| `M64` | `occ25_Critical_Recall` | **`1.0000`** | `0.6625` | `1.0000` | `0.108` | `0.022` | `0.027` |
| `M64` | `occ25_Hot_Exploration` | **`0.9775`** | `0.9550` | `0.9775` | `0.111` | `0.008` | `0.507` |
| `M64` | `occ75_Cold_Consolidation` | **`1.0000`** | `0.0075` | `1.0000` | `0.110` | `0.988` | `0.003` |
| `M64` | `occ75_Critical_Recall` | **`1.0000`** | `0.7100` | `1.0000` | `0.110` | `0.022` | `0.027` |
| `M64` | `occ75_Hot_Exploration` | **`0.9700`** | `0.8125` | `0.9700` | `0.115` | `0.007` | `0.402` |
| `M256` | `occ25_Cold_Consolidation` | **`1.0000`** | `0.0050` | `1.0000` | `0.053` | `0.989` | `0.003` |
| `M256` | `occ25_Critical_Recall` | **`1.0000`** | `0.6275` | `1.0000` | `0.057` | `0.011` | `0.027` |
| `M256` | `occ25_Hot_Exploration` | **`0.9900`** | `1.0000` | `0.9900` | `0.056` | `0.004` | `0.386` |
| `M256` | `occ75_Cold_Consolidation` | **`1.0000`** | `0.0025` | `1.0000` | `0.056` | `0.988` | `0.003` |
| `M256` | `occ75_Critical_Recall` | **`1.0000`** | `0.5850` | `1.0000` | `0.057` | `0.011` | `0.027` |
| `M256` | `occ75_Hot_Exploration` | **`0.9750`** | `0.9575` | `0.9750` | `0.057` | `0.004` | `0.343` |

### `CTH-4` (`HOMEOSTAT-3` — 100% Physical Multiphase Life With Live Causal `SO(64)` Wire, Scored Day-2 Writes, & Physical Thermal Erosion)
- Locked `9x9 = 81`-pt Static Comparators: `BestStatic_TH4=(0.0, 0.64)`, `AlwaysCold=(0.02, 0.18)`, `AlwaysCritical=(0.0, 0.64)`, `AlwaysHot=(0.56, 0.74)`.
- Live `SO(64)` Wire & Binding `AnswerHomeostasis` Telemetry (`Endogenous_Multiphase_Switching`): `wire_steps=8.0`, `min||Q-I||_F=8.997 > 8.0`, `I_outer drift=0.00e+00`, `max h_bar=0.9400 <= 0.96`, `max raw norm=1.1070 -> capped=1.0500 <= 1.05`.

| Arm (`CTH-4` 2-Cycle Physical Multiphase Life) | Multiphase Utility | Final Day-1 Retention | Final Day-2 Recall | Joint Life Score | Immature Imprints |
|---|---:|---:|---:|---:|---:|
| `Endogenous_Multiphase_Switching` | `0.9437` | `1.0000` | `0.9250` | **`0.9563`** | `15.9` |
| `BestStatic_TH4_DevGridWinner` | `0.2500` | `1.0000` | `0.0000` | **`0.4167`** | `0.0` |
| `AlwaysCold_DevTuned` | `0.4234` | `0.6896` | `0.0000` | **`0.3710`** | `0.1` |
| `AlwaysCritical_DevTuned` | `0.2500` | `1.0000` | `0.0000` | **`0.4167`** | `0.0` |
| `AlwaysHot_DevTuned` | `0.2820` | `0.1271` | `0.4437` | **`0.2843`** | `37.5` |
| `WireFrozen_Identity_Ablation` | `0.1500` | `0.9458` | `0.0000` | **`0.3653`** | `37.3` |
| `Endogenous_NoCap_Diag` *(binding-cap ablation diagnostic)* | `0.9437` | `0.9396` | `0.9250` | **`0.9361`** | `15.9` |

## 5. Empirical Physical-Law Gates (Strictly Falsifiable Empirical Checks)

| Empirical Gate | Category | Rule | Observed | Status |
|---|---|---|---|---|
| `cth1_equal_norm_resonance_credit_beats_ema_and_normpow8` | `temporal_equal_norm` | `commit>=0.85 & margin>=0.15 & normpow8<=ema+0.05` | `commit=0.961,ema=0.734,np8=0.728,margin=+0.203` | PASS |
| `cth1_noisy_resonance_overlap_imperfect_f1_still_beats_ema` | `temporal_robustness` | `0.70<=f1<=0.93 & mean_diff>0.15 & wins>=0.90*n` | `f1=0.837,diff=+0.375,wins=20/20` | PASS |
| `cth2_factorial_2x2_pure_credit_and_nonabelian_wire_killtest` | `temporal_2x2_wire` | `full>=0.85 & credit>=0.20 & wm>=0.20 & wire_drop>=0.25` | `full=0.974,cred=+0.417,wm=+0.476,wire=+0.724` | PASS |
| `cth3_uniform_init_endogenous_beats_81pt_static_all_4_slices` | `homeostat_factorial` | `occ25>+0.20 & occ75>+0.20 & M64>+0.20 & M256>+0.20` | `o25=+0.450,o75=+0.478,m64=+0.464,m256=+0.465` | PASS |
| `cth3_no_cell_collapse_near_oracle_and_phase_swap_robustness` | `homeostat_transfer` | `min64>=0.78 & min256>=0.78 & orac>=0.92 & swap>=0.82 & swap_diff>+0.20` | `min64=0.970,min256=0.975,orac=1.000,swap=0.989,sw_d=+0.476` | PASS |
| `cth3_81pt_beststatic_3way_tradeoff_ceiling` | `homeostat_impossibility` | `minR<0.35 & maxR>=0.75 & mean<=0.65` | `minR=0.011,maxR=0.884,mean=0.528` | PASS |
| `cth4_physical_multiphase_life_and_causal_wire_killtest` | `homeostat_wire_life` | `util>=0.85 & d1>=0.82 & d2>=0.80 & wire_drop>=0.25` | `util=0.944,d1=1.000,d2=0.925,wire=+0.591` | PASS |
| `cth4_beats_81pt_beststatic_and_physical_thermal_erosion` | `homeostat_thermal` | `margin>+0.15 & thermal_erosion_drop>=0.25` | `margin=+0.540,therm_drop=+0.873` | PASS |

## 6. Deterministic Unit, Construction & Hygiene Checks (Strictly Separate from Empirical Gates)

| Unit Check | Category | Rule | Observed | Status |
|---|---|---|---|---|
| `zero_bare_asserts_all_executed_files` | `hygiene` | `== 0` | `0` | PASS |
| `zero_forbidden_ast_and_argmax_text_in_d445_body` | `body_purity` | `ast==0 & text_argmax==0` | `ast=0,txt=0` | PASS |
| `pure_physics_ast_clean_all_executed_files` | `hygiene` | `== True` | `True` | PASS |
| `live_evaluate_single_seed_zero_pickle_and_banned` | `hygiene` | `== True` | `True` | PASS |
| `seed_disjointness_clean_d400_to_d444` | `custody` | `== True` | `True` | PASS |
| `py_vs_pyo_bit_exact` | `determinism` | `== True` | `True` | PASS |
| `dp_wilcoxon_unit_check_verified` | `numerical_identity` | `== True` | `True` | PASS |
| `no_duplicate_contrast_vectors_all_10` | `statistical_hygiene` | `n_duplicates == 0` | `0` | PASS |
| `equal_norm_unit_inputs_cth1_and_cth2` | `construction` | `max| ||x||-1 | < 1e-12` | `2.22e-16` | PASS |
| `so64_wire_orth_det_noncomm_and_i_outer_inv` | `construction` | `orth<1e-12 & |det-1|<1e-12 & nid>8 & comm>4 & drift==0` | `orth=1.5e-14,det=(1.000000000,1.000000000),nid=9.00,comm=9.83,drift=0.0e+00` | PASS |
| `ep_and_full_episode_bptt_fd_gradcheck_cos_ge_0999999` | `analytic_ep` | `ep>=0.999999 & bptt1>=0.999999 & bptt2>=0.999999` | `ep=1.000000000,bptt1=1.000000000,bptt2=1.000000000` | PASS |
| `c4_selector_zero_occupancy_and_regime_signature` | `construction` | `params==(R,nov,selector_params)` | `R,nov,selector_params` | PASS |
| `cth3_identical_uniform_initial_phases_all_6_cells` | `construction` | `max_R_init_M64<0.28 & max_R_init_M256<0.16` | `M64=0.115,M256=0.057` | PASS |
| `answer_homeostasis_binding_and_satcap_bounds_invariant` | `construction` | `raw>1.05 & cap<=1.05 & hbar<=0.96` | `raw=1.1070,cap=1.0500,hbar=0.9400` | PASS |
| `dev_selected_hyperparams_selection_sha256_verified` | `custody` | `recomputed_sha256 == selection_sha256` | `c3cc159a9290==c3cc159a9290` | PASS |
