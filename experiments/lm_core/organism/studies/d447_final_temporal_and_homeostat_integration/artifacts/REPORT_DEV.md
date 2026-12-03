# Stage S10-B3 (`d447_final_temporal_and_homeostat_integration`) — DEV SCREEN (n = 5) (PASS)

- **DEV SCREEN (`n = 5`) Readiness Verdict:** **`PASS`** *(Exploratory dev screen ONLY where exact two-sided Wilcoxon `p_min = 2/32 = 0.0625 > 0.05`; Holm/BH confirmatory inference is reserved strictly for sealed fresh `n = 20`)* — Dev Primary Directional Wins `4/4`, Dev Secondary Directional Wins `4/4` (reversals: `0`), Empirical Physical Gates `8/8`, Unit & Construction Checks `16/16`.
- **Timestamp (UTC):** `2026-12-03T14:48:23Z` | **Seeds (`n = 5`):** `44701..44705` | **Wall Time:** `129.033s`
- **Python / NumPy:** `3.11.2` / `2.3.5`
- **Pre-Fresh Lock Verified:** `None` (`0/0`, `lock_sha256 = None`)
- **Locked Dev Grid `selection_sha256`:** `487222628872352c4e2443049a5e126cb094ceaea91937b2f1e4c81069394014` (grid wall time: `72.446s`)
- **Bit-Exact `python3 == python3 -O` Parity:** `True` | **Max Primary-Secondary `|r|`:** `0.9691`

## 1. Four Primary Confirmatory Contrasts (Holm-Bonferroni `m = 4`, `alpha = 0.05`)

| Rung | Contrast | Mean Diff | 95% t-CI | W/T/L | Raw Exact Wilcoxon `p` | Holm `p_adj` | Verdict |
|---|---|---:|---:|---:|---:|---:|---|
| `FTH-1` | `FTH_1_PacemakerLatch_vs_BestBaseline_InSubspaceEqualNormAcc` | `+0.366111` | `[+0.1954, +0.5369]` | `5/0/0` | `0.06250` | `0.25000` | DEV_PASS (5/5) |
| `FTH-2` | `FTH_2_GatedWireGatedCredit_vs_Best2x2AbelianBaseline_All4Acc` | `+0.266250` | `[+0.2208, +0.3117]` | `5/0/0` | `0.06250` | `0.25000` | DEV_PASS (5/5) |
| `FTH-3` | `FTH_3_EndogenousUnsupC4_vs_81ptBestStatic_EqualNormScaleTransfer` | `+0.400000` | `[+0.3868, +0.4132]` | `5/0/0` | `0.06250` | `0.25000` | DEV_PASS (5/5) |
| `FTH-4` | `FTH_4_EndogenousMultiphaseNonAbelian_vs_BestComparator_JointLifeScore` | `+0.248611` | `[+0.2448, +0.2525]` | `5/0/0` | `0.06250` | `0.25000` | DEV_PASS (5/5) |

## 2. Four Strictly Non-Redundant Secondary Contrasts (Directional BH-FDR `m = 4`, `q = 0.05`)

| Rung | Contrast | Mean Diff | 95% t-CI | W/T/L | Raw `p` | BH `q` | Status |
|---|---|---:|---:|---:|---:|---:|---|
| `FTH-1` | `S1_FTH1_PacemakerLatch_vs_SubspacePow8_InSubspaceLag32Acc` | `+0.598333` | `[+0.4099, +0.7868]` | `5/0/0` | `0.06250` | `0.06250` | `DEV_PASS (5/5)` |
| `FTH-2` | `S2_FTH2_NonAbelianOrderPairABBA_vs_AbelianNonIdWire` | `+0.510000` | `[+0.4695, +0.5505]` | `5/0/0` | `0.06250` | `0.06250` | `DEV_PASS (5/5)` |
| `FTH-3` | `S3_FTH3_WorstCellMinRegime_M256_ZeroRetuneTransfer` | `+0.850000` | `[+0.7740, +0.9260]` | `5/0/0` | `0.06250` | `0.06250` | `DEV_PASS (5/5)` |
| `FTH-4` | `S4_FTH4_PhysicalLangevinThermalProtection_Day1Ret_vs_AlwaysHot` | `+0.483333` | `[+0.4371, +0.5296]` | `5/0/0` | `0.06250` | `0.06250` | `DEV_PASS (5/5)` |

## 3. Complete `d445` Opus 5.5 Blocker (`B1-B3`) & Major (`M1-M5`) Elimination Receipts

| `d445` Defect | Physical Cure Built Into `d447` | Observed Receipt |
|---|---|---|
| **B1 + M1** (Oracle `U_sens` & trivial `NormPow8`) | Zero `U_sens` in body; in-subspace equal-norm `||x_t||==1.0` identical 4-prototype stream + `PacemakerCycle` onset latch (`1-occ`) vs oracle-subspace `SubspacePow8_Stateless_Null` | `max| ||x||-1 |=4.4e-16`, `subproj(t0/dist)=0.931/0.931`, `std(w^8)=0.173`, `L32 vs SubspacePow8=+0.5983` |
| **M2** (Empty-input `CommutingWire_I`) | Replaced completely by real non-identity commuting `AbelianNonIdWire_DevTuned` receiving ALL real inputs (`||[R_A,R_B]||_F<=1e-13`, `||R_A-I||_F>4.0`) | `All4 vs Abelian=+0.2662`, `(AB/BA) vs Abelian=+0.5100`, `PureCredit=+0.4263`, `PureWM=+0.5537` |
| **B3 + M3 + M4** (Cold `0.28` gain, closed-form `nov`, regime-labeled cal) | Strict `||x||==1.0` in ALL 3 regimes (`Cold_AssociativePair`, `Critical_SingleDisambig`, `Hot_BasinEscape`), live amplitude-driven `(R_probe, nov)` (`|d_nov|>0.5`, `|d_R|>0.5`), 100% unsupervised 3-means + unlabeled cluster-reward calibration | `max| ||x||-1 |=3.3e-16`, `Endo=0.9742` vs `BestStatic=0.5742` vs `PerSeedOracleStatic(M64)=0.5983` |
| **B2 + M5** (Self-inverse wire, `if regime`, doomed static, no open-loop) | Literal `0` `if` statements in `_run_fth4_arm`, genuine uncancelled `S_3` wire composition vs `AbelianNonIdWire_Ablation`, competing `M=32` bank (`75%` full), and `OpenLoop_WrongPhaseSchedule_Null` | `vs OpenLoop=+0.7222`, `vs Static=+0.3972`, `vs AbelianWire=+0.2486` (`seq AB/BA=+0.9833`), `D1 vs AlwaysHot=+0.4833` |

## 4. Per-Rung Physical Arm Breakdowns & Locked Dev Hyperparameters

### `FTH-1` (`TEMPORAL-1/2` — In-Subspace Equal-Norm `PacemakerCycle` Onset-Latch Delayed Credit)
- Locked Dev Hyperparameters (`129`-pt dev grid): `CommitSlot_PacemakerLatch_EP: eta=320.0`, `TrueEMA: rho=0.999, eta=1500.0, base=False`, `SubspacePow8: rho=1.0, eta=1500.0, base=True`, `BPTT_Oracle_Ref: eta=180.0`.
- Stateful `PacemakerCycle` onset latch: `prec=1.0000, rec=1.0000, F1=1.0000`.

| Arm (`FTH-1` In-Subspace Equal-Norm `||x_t|| == 1.0`) | `L = 8` | `L = 16` | `L = 32` | Mean (`L in {8,16,32}`) |
|---|---:|---:|---:|---:|
| `CommitSlot_PacemakerLatch_EP` | `0.9583` | `0.9700` | `0.9667` | **`0.9650`** |
| `TrueEMA_WithBaseline_DevGridWinner` | `0.6467` | `0.5783` | `0.3717` | **`0.5322`** |
| `SubspacePow8_Stateless_Null` | `0.7583` | `0.4367` | `0.3683` | **`0.5211`** |
| `OneStep_Elig_Null` | `0.2217` | `0.2317` | `0.1700` | **`0.2078`** |
| `NullBroadcast_GlobalScalar` | `0.3850` | `0.3583` | `0.3817` | **`0.3750`** |
| `ShuffledOutcome_Null` | `0.3433` | `0.3433` | `0.3567` | **`0.3478`** |
| `BPTT_Oracle_Ref` *(reverse-mode reference ceiling)* | `0.9833` | `0.9700` | `0.9633` | **`0.9722`** |

### `FTH-2` (`TEMPORAL-3` — In-Subspace `2x2` Factorial & Non-Abelian `S_3` vs Real `AbelianNonIdWire`)
- Episode: `t_1=0 (Cue_1) -> mid=6 -> t_2=7 (Cue_2) -> post=12 -> r_19` (`||x_t|| == 1.0`, identical `{A,B}` in-subspace distribution on ALL 20 ticks). Target: `(A,B)->0, (B,A)->1, (A,A)->2, (B,B)->3`.
- Locked Dev Hyperparameters (`116`-pt dev grid): `GatedWire_GatedCredit: eta=180.0`, `GatedWire_EMACredit: rho_e=0.995, eta=1000.0, base=False`, `EMAWM_GatedCredit: rho_s=0.5, eta=180.0`, `AbelianNonIdWire: eta=24.0`, `BPTT_2Hop_Oracle_Ref: eta=180.0`.

| Arm (`FTH-2` 2x2 Factorial + Real Non-Identity Commuting `AbelianNonIdWire`) | All-4 Order Acc | Dedicated `(AB/BA)` Acc (`S2`) |
|---|---:|---:|
| `GatedWire_GatedCredit` | **`0.9637`** | `0.9400` |
| `GatedWire_EMACredit_DevTuned` | **`0.5375`** | `0.4813` |
| `EMAWM_GatedCredit_DevTuned` | **`0.4100`** | `0.4325` |
| `AbelianNonIdWire_DevTuned` | **`0.6975`** | `0.4300` |
| `OneStep_Elig_Null` | **`0.2350`** | `0.2612` |
| `BPTT_2Hop_Oracle_Ref` *(reverse-mode reference ceiling)* | **`0.9825`** | `0.9575` |

### `FTH-3` (`HOMEOSTAT-2` — Strict Equal-Unit-Norm `||x|| == 1.0`, Dynamical `(R_probe, nov)` & Unsupervised 3-Cluster Calibration)
- Calibration: **`unsupervised_2d_3means_plus_unlabeled_cluster_reward_plateau_medoid`** (ZERO regime labels!).
- Discovered Unsupervised Clusters (`M = 64` dev): `C0=[0.994311, 0.049479] -> (T=0.0, h=0.46)`, `C1=[0.0117, 0.294642] -> (T=0.0, h=0.85)`, `C2=[0.012587, 1.397748] -> (T=0.9, h=0.8)`.
- Locked `9x9 = 81`-pt `BestStatic_81pt_DevGridWinner`: `(T=0.56, h_bar=0.89)` (dev unlabeled mean `0.5833`).
- Unsupervised Cluster Purity: `M=64: 1.0000` | `M=256 (0-retune): 1.0000` | `PhaseSwap M=64: 1.0000` | Per-Seed Post-Hoc Oracle Static (`M=64`): `0.5983` (Endo margin `+0.3883`).

| Arm (`FTH-3` Equal-Norm 2x3 Factorial) | `M = 64` | `M = 256` (0-retune) | Joint Mean | `occ = 0.25` | `occ = 0.75` | Min 6-Cell `M = 256` (`S3`) | PhaseSwap `M = 64` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Endogenous_UnsupC4_Selector` | `0.9867` | `0.9617` | **`0.9742`** | `0.9817` | `0.9667` | `0.8500` | `0.9854` |
| `BestStatic_81pt_DevGridWinner` | `0.5850` | `0.5633` | **`0.5742`** | `0.5750` | `0.5733` | `0.0000` | `0.6021` |

#### `FTH-3` Full 6-Cell Breakdown (`occ in {0.25, 0.75}` x Equal-Norm `{Cold, Crit, Hot}`)

| Scale | Cell (`occ` x Regime) | `Endogenous_UnsupC4` | `BestStatic_81pt` | `R_init` | `R_probe` | `nov_probe` |
|---|---|---:|---:|---:|---:|---:|
| `M64` | `occ25_Cold_AssociativePair` | **`1.0000`** | `0.0000` | `0.113` | `0.995` | `0.050` |
| `M64` | `occ25_Critical_SingleDisambig` | **`1.0000`** | `0.8400` | `0.102` | `0.011` | `0.295` |
| `M64` | `occ25_Hot_BasinEscape` | **`0.9800`** | `0.9300` | `0.116` | `0.012` | `1.398` |
| `M64` | `occ75_Cold_AssociativePair` | **`1.0000`** | `0.0000` | `0.109` | `0.991` | `0.050` |
| `M64` | `occ75_Critical_SingleDisambig` | **`1.0000`** | `0.8100` | `0.103` | `0.012` | `0.295` |
| `M64` | `occ75_Hot_BasinEscape` | **`0.9400`** | `0.9300` | `0.109` | `0.013` | `1.398` |
| `M256` | `occ25_Cold_AssociativePair` | **`1.0000`** | `0.0000` | `0.054` | `0.993` | `0.050` |
| `M256` | `occ25_Critical_SingleDisambig` | **`1.0000`** | `0.8000` | `0.058` | `0.006` | `0.295` |
| `M256` | `occ25_Hot_BasinEscape` | **`0.9100`** | `0.8800` | `0.055` | `0.006` | `1.397` |
| `M256` | `occ75_Cold_AssociativePair` | **`1.0000`** | `0.0000` | `0.059` | `0.984` | `0.050` |
| `M256` | `occ75_Critical_SingleDisambig` | **`1.0000`** | `0.7900` | `0.060` | `0.009` | `0.295` |
| `M256` | `occ75_Hot_BasinEscape` | **`0.8600`** | `0.9100` | `0.058` | `0.006` | `1.398` |

### `FTH-4` (`HOMEOSTAT-3` — Branchless Multiphase Life, Uncancelled `S_3` Wire, Competing `M = 32` Bank & Open-Loop Control)
- Locked `9x9 = 81`-pt Comparators: `BestStatic_81pt=(0.0, 0.66)`, `AlwaysHot=(0.72, 0.8)`.
- Binding `AnswerHomeostasis` & `I_outer` Telemetry (`Endogenous_Multiphase_NonAbelian`): `I_outer drift=0.00e+00`, `max h_bar=0.8500 <= 0.96`, `max raw norm=1.1458 -> capped=1.0500 <= 1.05`.

| Arm (`FTH-4` 2-Cycle Competing `M = 32` Life) | Multiphase Utility | `S_3` Seq Recall | Final Day-1 Ret | Final Day-2 Rec | Joint Life Score | Imprints |
|---|---:|---:|---:|---:|---:|---:|
| `Endogenous_Multiphase_NonAbelian` | `0.9125` | `0.9833` | `1.0000` | `0.9500` | **`0.9542`** | `12.0` |
| `BestStatic_81pt_DevGridWinner` | `0.6708` | `0.6833` | `1.0000` | `0.0000` | **`0.5569`** | `0.0` |
| `OpenLoop_WrongPhaseSchedule_Null` | `0.1958` | `0.7833` | `0.5000` | `0.0000` | **`0.2319`** | `12.0` |
| `AlwaysHot_DevTuned` | `0.3958` | `0.8000` | `0.5167` | `0.5000` | **`0.4708`** | `20.4` |
| `AbelianNonIdWire_Ablation` | `0.6667` | `0.0000` | `0.5000` | `0.9500` | **`0.7056`** | `12.0` |
| `Endogenous_NoCap_Diag` *(uncapped diagnostic)* | `0.9125` | `0.9833` | `1.0000` | `0.9500` | **`0.9542`** | `12.0` |

## 5. Empirical Physical-Law Gates (Strictly Falsifiable Empirical Checks)

| Empirical Gate | Category | Rule | Observed | Status |
|---|---|---|---|---|
| `fth1_pacemaker_latch_beats_ema_and_subspacepow8` | `temporal_equal_norm` | `commit>=0.85 & margin>=+0.15 & lag32_vs_sub8>=+0.20` | `commit=0.965,margin=+0.366,l32_sub8=+0.598` | PASS |
| `fth2_2x2_and_nonabelian_beats_abelian_nonid` | `temporal_2x2_wire` | `full>=0.85 & credit>=+0.15 & wm>=+0.15 & vs_abelian>=+0.15 & abba>=+0.30` | `full=0.964,cred=+0.426,wm=+0.554,ab4=+0.266,abba=+0.510` | PASS |
| `fth3_equal_norm_unsup_c4_beats_81pt_static_all_4_slices` | `homeostat_factorial` | `occ25>+0.20 & occ75>+0.20 & M64>+0.20 & M256>+0.20` | `o25=+0.407,o75=+0.393,m64=+0.402,m256=+0.398` | PASS |
| `fth3_zero_retune_m256_worst_cell_phase_swap_and_oracle_static` | `homeostat_transfer` | `min64>=0.78 & min256>=0.78 & swap>=0.80 & swap_diff>+0.20 & beats_oracle_static` | `min64=0.940,min256=0.860,swap=0.985,sw_d=+0.383,orac_d=+0.388` | PASS |
| `fth3_equal_norm_81pt_static_3way_impossibility_ceiling` | `homeostat_impossibility` | `minR<0.35 & maxR>=0.75 & mean<=0.65` | `minR=0.000,maxR=0.930,mean=0.574` | PASS |
| `fth4_multiphase_life_all_3_components_strong` | `homeostat_life` | `util>=0.82 & d1>=0.82 & d2>=0.78` | `util=0.912,d1=1.000,d2=0.950` | PASS |
| `fth4_beats_best_comp_static_and_openloop_wrongphase` | `homeostat_closed_loop` | `vs_best>=+0.12 & vs_openloop>=+0.20 & vs_static>=+0.20` | `vs_best=+0.249,vs_ol=+0.722,vs_st=+0.397` | PASS |
| `fth4_uncancelled_nonabelian_wire_and_thermal_erosion` | `homeostat_wire_thermal` | `vs_abelian_wire>=+0.10 & seq_abba>=+0.30 & thermal_d1_drop>=+0.25` | `vs_ab=+0.249,seq=+0.983,d1_hot=+0.483` | PASS |

## 6. Deterministic Unit, Construction & Hygiene Checks (Strictly Separate from Empirical Gates)

| Unit Check | Category | Rule | Observed | Status |
|---|---|---|---|---|
| `zero_bare_asserts_all_executed_files` | `hygiene` | `== 0` | `0` | PASS |
| `zero_forbidden_ast_and_argmax_text_in_d447_body` | `body_purity` | `ast==0 & text_argmax==0` | `ast=0,txt=0` | PASS |
| `zero_if_regime_arm_T_ast_in_fth4_and_body` | `branch_purity` | `fth4_if==0 & body_bad==0` | `fth4_if=0,body_bad=0` | PASS |
| `pure_physics_ast_clean_all_executed_files` | `hygiene` | `== True` | `True` | PASS |
| `live_setprofile_zero_pickle_and_banned` | `hygiene` | `dev(44701) & fresh(44711 in fresh mode) clean` | `dev44701=True,fresh44711=pre_lock_skipped` | PASS |
| `seed_disjointness_clean_d400_to_d446` | `custody` | `== True` | `True` | PASS |
| `py_vs_pyo_bit_exact` | `determinism` | `== True` | `True` | PASS |
| `dp_wilcoxon_unit_check_verified` | `numerical_identity` | `== True` | `True` | PASS |
| `no_duplicate_contrast_vectors_all_8` | `statistical_hygiene` | `n_duplicates == 0` | `dup=0,max_ps_r=0.969` | PASS |
| `strict_equal_unit_norm_fth1_fth2_and_all_3_fth3_regimes` | `construction` | `max| ||x||-1 | <= 1e-14` | `f1=4.4e-16,f2=2.2e-16,f3=3.3e-16` | PASS |
| `fth1_so64_prototype_rotation_invariance_and_matched_subproj` | `construction` | `rot_diff<1e-13 & |t0-dist|<0.05 & std(w^8)>0.10` | `rot=0.0e+00,sub=(0.931,0.931),std8=0.173` | PASS |
| `so64_nonabelian_vs_abelian_nonid_wire_algebra` | `construction` | `orth<1e-12 & |det-1|<1e-12 & na_comm>4 & ab_comm<=1e-13 & ab_nid>4 & drift==0` | `orth=2.5e-14,na_c=8.93,ab_c=2.0e-14,ab_nid=8.68,drift=0.0e+00` | PASS |
| `ep_and_full_episode_bptt_fd_gradcheck_cos_ge_0999999` | `analytic_ep` | `ep>=0.999999 & bptt1>=0.999999 & bptt2>=0.999999` | `ep=1.000000000,bptt1=1.000000000,bptt2=1.000000000` | PASS |
| `fth3_dynamical_nov_and_R_amplitude_sensitivity` | `dynamical_emergence` | `|d_nov|>0.50 & |d_R|>0.50 for identical x` | `d_nov=1.401,d_R=0.991` | PASS |
| `fth3_uniform_init_phases_and_unsupervised_3means_order_inv` | `construction` | `R_init_M64<0.28 & M256<0.16 & perm_diff<=1e-14` | `M64=0.116,M256=0.060,perm=0.0e+00` | PASS |
| `answer_homeostasis_binding_satcap_and_selection_sha256` | `custody_and_caps` | `raw>1.05 & cap<=1.05 & hbar<=0.96 & sha_ok` | `raw=1.146,cap=1.050,hbar=0.850,sha=4872226288` | PASS |
