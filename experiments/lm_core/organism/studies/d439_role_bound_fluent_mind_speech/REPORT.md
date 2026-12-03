# Stage S8 (`d439_role_bound_fluent_mind_speech`): Pure-Physics Role-Bound Fluent Mind Speech & Non-Local Episodic Return

**Headline Verdict (`mode = fresh`, `n = 20` seeds):** **`STAGE S8 PARTIAL / UNCONFIRMED (6/6 Primary Holm, 14/14 Secondary BH-FDR, 25/26 Gates)`**

## 1. Executive Summary & Purity / Pre-Registration Receipts

| Dimension | Observed Receipt |
|---|---|
| **Mode & Seed Set** | `fresh` (`n = 20`, seeds `43911..43930`) |
| **Primary Confirmatory Family (Holm `m = 6`, `alpha = 0.05`)** | **`6/6`** |
| **Secondary Mechanistic Family (Directional BH-FDR `q = 0.05`)** | **`14/14`** (`0` reversals) |
| **Strictly Non-Tautological Sanity & Physical-Law Gates** | **`25/26`** |
| **Pre-Fresh Cryptographic Lock (`PREREG_LOCK.json`)** | `verified = True` (`43/43`, incl. `clr_runtime/__init__.py`) |
| **Pure-Physics AST & Live `sys.modules` Audit** | `0` scipy/ML/pickle/bare-asserts; **`0` `argmax`/sort/ranking in `d439_body.py`**; **`0` `source_6grams` peeking in `d439_voice.py`** |
| **Bit-Exact `python3 == python3 -O` Parity** | `identical = True` |
| **WT-2 / PTB Held-Out `test_parsed_at_load` (this run)** | WT-2: `True` / PTB (5th look): `True` |
| **`FoldCoreArchive` Docked Read-Only Version** | `v0.2.2` (`cold_index_pr = 32.45`, `I_outer drift = 0.0e+00`) |
| **Unedited Verbatim Speech Gallery** | See [SPEECH_GALLERY.md](SPEECH_GALLERY.md) |

### Transparent Disclosure of Closed-Class Function Table & Unsupervised Discovery

Every spoken sentence in `RBS-1..RBS-4` is composed token-by-token over the full train-only English vocabulary by `RoleBoundLivingMindVoice` with **ZERO neural networks, ZERO templates, ZERO POS taggers, and ZERO held-out `source_6grams` peeking**. All open-class semantic embeddings (`64D` SPPMI-SVD `Z_sem` + Wave 16-B Goldilocks Mahalanobis whitening `W_gold`), Multi-Lag Hankel spectral syntax (`lags 1, 2, 3`), `64` unsupervised distributional syntax classes (`Wave 21 Thm 2b`), train-IDF weights, and `714` main predicates are discovered strictly from `train` only. `ClauseChargeGauge` uses an explicitly disclosed closed-class English function-word table (`PUNCT_ALL`: `8`, `DETERMINERS`: `20`, `PREPOSITIONS`: `40`, `COORDINATORS`: `5`, `SUBORDINATORS`: `17`, `ALL_AUXILIARIES`: `22`, `BAD_SENT_END`: `168`).

## 2. Primary Confirmatory Family (`RBS-1..RBS-6`, Holm-Bonferroni `m = 6`, `alpha = 0.05`)

| Rung | Contrast | Mean Diff ± SD | 95% Student-t CI | W/T/L | Exact Wilcoxon `p` | Holm `p_adj` | Verdict |
|---|---|---:|---:|---:|---:|---:|---|
| `RBS-1` | `RBS_1_RoleBoundTensor_vs_FlatBagD438_RoleSwapSeparation` | `+0.133602 ± 0.033184` | `[+0.118072, +0.149133]` | `20/0/0` | `1.9073e-06` | `1.1444e-05` | **PASS** |
| `RBS-2` | `RBS_2_RoleBoundLiveMind_vs_SeveredNull_PureLexTFIDF` | `+0.073983 ± 0.027440` | `[+0.061140, +0.086825]` | `20/0/0` | `1.9073e-06` | `1.1444e-05` | **PASS** |
| `RBS-3` | `RBS_3_NonAbelianLearnedSO64_vs_AbelianSchurR1SO2_PureLexTFIDF` | `+0.975000 ± 0.051299` | `[+0.950991, +0.999009]` | `20/0/0` | `1.9073e-06` | `1.1444e-05` | **PASS** |
| `RBS-4` | `RBS_4_ClosedLoopSelfFed3Hop_vs_OpenLoopPauli_Hops23PureLexTFIDF` | `+0.047029 ± 0.022837` | `[+0.036341, +0.057717]` | `20/0/0` | `1.9073e-06` | `1.1444e-05` | **PASS** |
| `RBS-5` | `RBS_5_EpisodicReturn_LiveMindFoldCore_vs_DirectDocEMASlow_WT2Lag10NLLGain` | `+0.050923 ± 0.014058` | `[+0.044344, +0.057502]` | `20/0/0` | `1.9073e-06` | `1.1444e-05` | **PASS** |
| `RBS-6` | `RBS_6_10KScaleH3b_RunnerUpContrastC12_vs_AllOscDomFrac_TicksSaved` | `+105.715625 ± 1.174614` | `[+105.165889, +106.265361]` | `20/0/0` | `1.9073e-06` | `1.1444e-05` | **PASS** |

## 3. Secondary Mechanistic Contrasts (`S1..S14`, Directional BH-FDR `q = 0.05`)

| Rung | Contrast | Mean Diff ± SD | 95% Student-t CI | W/T/L | Exact Wilcoxon `p` | BH `q` | Status |
|---|---|---:|---:|---:|---:|---:|---|
| `RBS-1` | `S1_RBS1_RoleBoundTensor_vs_FlatBagD438_PureLexRoleSwapSeparation` | `+0.023138 ± 0.015132` | `[+0.016056, +0.030219]` | `20/0/0` | `1.9073e-06` | `2.4275e-06` | **CONFIRMED_DIRECTIONAL** |
| `RBS-2` | `S2_RBS2_RoleBoundLiveMind_vs_HotOnlyMatched90_PureLexTFIDF` | `+0.031616 ± 0.020126` | `[+0.022197, +0.041036]` | `19/0/1` | `1.3351e-05` | `1.4378e-05` | **CONFIRMED_DIRECTIONAL** |
| `RBS-2` | `S3_RBS2_RoleBoundLiveMind_vs_D438FlatTilt_MKN5FluencyNLLReduction` | `+0.154696 ± 0.076980` | `[+0.118668, +0.190723]` | `20/0/0` | `1.9073e-06` | `2.4275e-06` | **CONFIRMED_DIRECTIONAL** |
| `RBS-2` | `S4_RBS2_RoleBoundLiveMind_vs_D438FlatTilt_Train4GramOverlapReduction` | `+0.056789 ± 0.035605` | `[+0.040126, +0.073453]` | `18/0/2` | `9.5367e-06` | `1.1126e-05` | **CONFIRMED_DIRECTIONAL** |
| `RBS-2` | `S5_RBS2_RoleBoundLiveMind_vs_D438FlatTilt_SubjectAnaphoraContinuity` | `+0.253462 ± 0.103759` | `[+0.204902, +0.302023]` | `20/0/0` | `1.9073e-06` | `2.4275e-06` | **CONFIRMED_DIRECTIONAL** |
| `RBS-2` | `S6_RBS2_CounterfactualMemoryEdit_AtoB_vs_UneditedControl_PureLexFlip` | `+0.287306 ± 0.079817` | `[+0.249950, +0.324661]` | `20/0/0` | `1.9073e-06` | `2.4275e-06` | **CONFIRMED_DIRECTIONAL** |
| `RBS-3` | `S7_RBS3_NonAbelianYOutOnly_vs_AbelianBFrameSO2_PureLexTFIDF` | `+0.925000 ± 0.085070` | `[+0.885186, +0.964814]` | `20/0/0` | `1.9073e-06` | `2.4275e-06` | **CONFIRMED_DIRECTIONAL** |
| `RBS-4` | `S8_RBS4_ClosedLoopSelfFed3Hop_vs_ScrambledEarNull_Hops23PureLexTFIDF` | `+0.036175 ± 0.028388` | `[+0.022889, +0.049461]` | `18/0/2` | `1.9073e-05` | `1.9073e-05` | **CONFIRMED_DIRECTIONAL** |
| `RBS-5` | `S9_RBS5B_EpisodicReturn_LiveMindFoldCore_vs_DirectDocEMASlow_PTBLag10NLLGain` | `+0.021980 ± 0.007750` | `[+0.018353, +0.025607]` | `20/0/0` | `1.9073e-06` | `2.4275e-06` | **CONFIRMED_DIRECTIONAL** |
| `RBS-5` | `S10_RBS5B_EpisodicReturn_LiveMindGeomCacheMix_vs_UnigramCache999_WT2Lag10NLLGain` | `+0.036623 ± 0.013902` | `[+0.030117, +0.043130]` | `20/0/0` | `1.9073e-06` | `2.4275e-06` | **CONFIRMED_DIRECTIONAL** |
| `RBS-5` | `S11_RBS5A_ContinuousStream_LiveMindGeomCacheMix_vs_UnigramCache_WT2NLLGain` | `+0.021356 ± 0.010474` | `[+0.016454, +0.026258]` | `20/0/0` | `1.9073e-06` | `2.4275e-06` | **CONFIRMED_DIRECTIONAL** |
| `RBS-5` | `S12_RBS5A_ZeroCountNovelTokens_LiveMindPoE_vs_UnigramCache_WT2NLLGain` | `+0.273362 ± 0.011919` | `[+0.267784, +0.278940]` | `20/0/0` | `1.9073e-06` | `2.4275e-06` | **CONFIRMED_DIRECTIONAL** |
| `RBS-6` | `S13_RBS6_10KRunnerUpContrast_HighCmin080_vs_LowCmin020_NonTautologicalTickShift` | `+10.284375 ± 2.538477` | `[+9.096331, +11.472419]` | `20/0/0` | `1.9073e-06` | `2.4275e-06` | **CONFIRMED_DIRECTIONAL** |
| `RBS-6` | `S14_RBS6_PerSectorStride_vs_GlobalStrideD437Bug_TMidCompAcc` | `+0.152083 ± 0.038887` | `[+0.133883, +0.170283]` | `20/0/0` | `1.9073e-06` | `2.4275e-06` | **CONFIRMED_DIRECTIONAL** |

## 4. Per-Rung Physical Arm Summaries

### 4.1 `RBS-1`: Clause-Phased Orthogonal Role Tensor Swap Separation (`Module 31` + `Wave 21 Thm 1`)

| Arm | Role-Swap `Z_sem` Sep | Role-Swap Pure-Lex Sep | Paired Swap Acc |
|---|---:|---:|---:|
| `role_bound_livemind` | `+0.133602` | `+0.023138` | `0.5750` |
| `flat_bag_d438` | `+0.000000` | `+0.000000` | `0.0000` |

### 4.2 `RBS-2`: Role-Bound Fluent Mind-Steered Prose (`64 x 16 = 1,024` Real Facts, ZERO `source_6grams`)

| Arm | Pure-Lex TF-IDF | 64-Way Top-1 | 64-Way Top-5 | `Z_sem` Cos | MKN-5 NLL (PPL) | Train 3g/4g/5g/6g | Anaphora Cont. | Pivot Splices |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `role_bound_livemind` | `0.0948` | `35.0%` | `74.4%` | `0.7824` | `2.275` (`9.9`) | `0.878/0.490/0.088/0.000` | `0.5332` | `0.0000` |
| `d438_flattilt_style` | `0.0945` | `33.1%` | `73.8%` | `0.7732` | `2.429` (`11.5`) | `0.841/0.547/0.215/0.000` | `0.2797` | `0.0000` |
| `yout_only_s8` | `0.0812` | `30.6%` | `61.9%` | `0.7815` | `2.214` (`9.3`) | `0.889/0.505/0.105/0.000` | `0.5014` | `0.0000` |
| `hot_only_matched_90` | `0.0632` | `19.4%` | `46.9%` | `0.7131` | `2.160` (`8.7`) | `0.902/0.519/0.112/0.000` | `0.4421` | `0.0000` |
| `severed_null` | `0.0208` | `6.2%` | `21.9%` | `0.5554` | `1.949` (`7.0`) | `0.918/0.525/0.114/0.000` | `0.1717` | `0.0000` |
| `wrong_memory_swap` | `0.0069` | `0.0%` | `3.8%` | `0.2314` | `2.273` (`9.8`) | `0.866/0.464/0.101/0.000` | `0.2639` | `0.0000` |

- **MKN-5 Fluency Tax (`RoleBound_LiveMind - Severed_Null`):** `+0.3252` nats (vs `d438` locked `+0.6735` nats).
- **Counterfactual Memory Edit (`S6 / D3`, exact same cue):** Pure-Lex TF-IDF Flip = `+0.2846` vs unedited `-0.0027`; `Z_sem` Flip = `+1.1579`.
- **Unpolluted Clean GoC Tap & Vault Round-Trip:** GoC exact = `20/20`, Vault exact = `20/20`, GoC live vs shuffled adj cos = `0.5798` vs `0.2846`.

### 4.3 `RBS-3`: Non-Abelian Learned `SO(64)` vs Fair Commuting Controls (`d438 M3` Cure)

| Arm | Independent Pure-Lex TF-IDF Acc | `Z_sem` Acc |
|---|---:|---:|
| `full_nonabelian_learned` | `1.0000` | `1.0000` |
| `na_yout_only` | `1.0000` | `1.0000` |
| `abelian_schur_r1_so2` | `0.0250` | `0.0437` |
| `abelian_bframe_so2` | `0.0750` | `0.0563` |
| `abelian_z2_exact` | `0.0000` | `0.0000` |

### 4.4 `RBS-4`: Closed-Loop 3-Hop `MOUTH -> EAR -> FoldCore` vs Fair `OpenLoop_Pauli` + Zero-Pickle `R3` Reboot

| Arm | Hops 2-3 Pure-Lex TF-IDF | Hops 2-3 `Z_sem` Cos |
|---|---:|---:|
| `closed_loop_3hop` | `0.0507` | `0.5435` |
| `open_loop_pauli` | `0.0036` | `0.2603` |
| `scrambled_ear_null` | `0.0145` | `0.3311` |

- **Authentic Zero-Oracle Cold Page Hits:** Hop-2 Page 0 = `83.3%`, Hop-3 Page 1 = `54.2%`.
- **Mid-Paragraph Zero-Pickle `R3` Reboot:** `max_body_diff = 0.000e+00`, `max_procrustes = 0.000e+00`, exact strings = `True`, `sys.setprofile` pickle calls = `0`.

### 4.5 `RBS-5`: Honest Strictly-Causal Held-Out Perplexity (WT-2 & PTB 5th Look — `Wave 15` + `Wave 21 Thm 3`)

#### `RBS-5B` (Primary): Distractor-Separated Non-Local Episodic Return Gain vs `Base_MKN5` Across Lag `L = 1, 3, 6, 10` (Higher = Better NLL Gain)

| Corpus & Lag `L` | `LiveMind_FoldCore` (Full / Ret48) | `Direct_DocEMA_Slow` (Full / Ret48) | `Direct_DocEMA_Fast` (Full / Ret48) | `Severed_Matched` (Full / Ret48) | `UnigramCache_999` (Full / Ret48) | `LiveMind_GeomCacheMix` (Full / Ret48) |
|---|---:|---:|---:|---:|---:|---:|
| **WT-2 `L_1`** | `+0.0532` / `+0.0498` | `+0.0319` / `+0.0316` | `+0.0349` / `+0.0159` | `+0.0447` / `+0.0393` | `+0.2460` / `+0.2568` | `+0.2781` / `+0.2862` |
| **WT-2 `L_3`** | `+0.0492` / `+0.0461` | `+0.0104` / `+0.0061` | `+0.0349` / `+0.0158` | `+0.0454` / `+0.0412` | `+0.1901` / `+0.1928` | `+0.2221` / `+0.2232` |
| **WT-2 `L_6`** | `+0.0512` / `+0.0494` | `+0.0019` / `-0.0030` | `+0.0359` / `+0.0173` | `+0.0496` / `+0.0461` | `+0.1497` / `+0.1416` | `+0.1856` / `+0.1767` |
| **WT-2 `L_10`** | `+0.0497` / `+0.0472` | `-0.0013` / `-0.0058` | `+0.0339` / `+0.0139` | `+0.0492` / `+0.0450` | `+0.1213` / `+0.1043` | `+0.1579` / `+0.1398` |
| **PTB `L_1`** | `+0.0278` / `+0.0264` | `+0.0132` / `+0.0105` | `+0.0201` / `+0.0080` | `+0.0255` / `+0.0252` | `+0.1330` / `+0.1082` | `+0.1525` / `+0.1281` |
| **PTB `L_3`** | `+0.0244` / `+0.0243` | `+0.0042` / `+0.0004` | `+0.0200` / `+0.0070` | `+0.0251` / `+0.0240` | `+0.1018` / `+0.0741` | `+0.1198` / `+0.0935` |
| **PTB `L_6`** | `+0.0234` / `+0.0206` | `+0.0006` / `-0.0040` | `+0.0198` / `+0.0062` | `+0.0255` / `+0.0220` | `+0.0855` / `+0.0586` | `+0.1033` / `+0.0755` |
| **PTB `L_10`** | `+0.0231` / `+0.0210` | `+0.0011` / `-0.0039` | `+0.0204` / `+0.0070` | `+0.0260` / `+0.0234` | `+0.0759` / `+0.0466` | `+0.0941` / `+0.0648` |

#### `RBS-5A` (Wave 15 Continuous Stream): Full-Stream PPL & Zero-Count Novel-Token Separation

| Corpus | `Pure_MKN5` NLL (PPL) | `Direct_DocEMA` NLL (PPL) | `LiveMind_PoE` NLL (PPL) | `Simple_Unigram_Cache` NLL (PPL) | `LiveMind_GeomCacheMix` NLL (PPL) | Zero-Count Novel Gain (`LiveMind - Cache`) |
|---|---:|---:|---:|---:|---:|---:|
| **WT-2** | `5.7297` (`316.4`) | `5.6700` (`298.8`) | `5.6833` (`302.7`) | `5.3315` (`211.4`) | `5.3101` (`207.2`) | `+0.2734` |
| **PTB (5th Look)** | `5.1554` (`181.2`) | `5.1208` (`175.0`) | `5.1345` (`177.4`) | `5.0108` (`155.7`) | `4.9983` (`153.7`) | `+0.2248` |

- **Exact Causality & Normalization:** `max |prob_norm_err| = 1.957e-15`, `max |causal_prefix_diff| = 0.000e+00`.

### 4.6 `RBS-6`: Non-Tautological Runner-Up Contrast `C_12` at `M = 10,240` (`Wave 21 Thm 4`) & `D11` Stride

| `M = 10,240` Regime | `C_12` `mean_t_stop` | `1-lit` Recall | `mean_C_12` |
|---|---:|---:|---:|
| `d438_075_14deg` | `68.56` | `100.00%` | `0.9636` |
| `h3b_075_16deg` | `74.28` | `100.00%` | `0.9656` |
| `tight_080_16deg` | `74.00` | `100.00%` | `0.9408` |
| `hard_075_20deg` | `92.31` | `100.00%` | `0.9693` |

- **Legacy `AllOsc_DomFrac` on `H3b (0.75, 16 deg)`:** `mean_t_stop = 180.00` -> `C_12` saves **`+105.72` ticks** (`2.42x` speedup).
- **Non-Tautological Counterfactual Sweep (Close-Rival `M = 10,240`, `c_min < 1 - B_quiet`):** `t_stop(0.20) = 81.70` < `t_stop(0.55) = 84.37` < `t_stop(0.80) = 91.99` (strictly monotonic on **`18/20`** seeds!).
- **`D11` Per-Sector Online Gauge Stride:** `PerSector` `t_mid = 0.1938` vs `GlobalBug = 0.0417`, monotonic on **`20/20`** seeds.

## 5. Strictly Non-Tautological Sanity & Physical-Law Gates

| Gate | Category | Rule | Observed | Status |
|---|---|---|---|---|
| `zero_bare_asserts_all_executed_files` | `hygiene_check` | `== 0` | `0` | **PASS** |
| `zero_argmax_or_sort_in_d439_body` | `physical_law_check` | `== 0` | `0` | **PASS** |
| `zero_source_6gram_peeking_in_d439_voice` | `hygiene_check` | `== 0` | `0` | **PASS** |
| `pure_physics_ast_clean_all_executed_files` | `hygiene_check` | `== True` | `True` | **PASS** |
| `live_zero_scipy_ml_autograd_pickle` | `hygiene_check` | `== True` | `True` | **PASS** |
| `seed_disjointness_clean` | `hygiene_check` | `== True` | `True` | **PASS** |
| `py_vs_pyo_bit_exact` | `hygiene_check` | `== True` | `True` | **PASS** |
| `dp_wilcoxon_unit_check_verified` | `numerical_identity` | `== True` | `True` | **PASS** |
| `stage_s8_body_unit_invariants_passed` | `physical_law_check` | `== True` | `True` | **PASS** |
| `body_reset_keep_gauge_outer_drift_zero` | `non_interference_check` | `== 0.0` | `0.0` | **PASS** |
| `rbs2_archive_outer_drift_exact_zero` | `implementation_sanity` | `== 0.0` | `0.0` | **PASS** |
| `rbs2_archive_cold_index_pr_gt` | `physical_law_check` | `> 15.0` | `32.4532` | **PASS** |
| `rbs2_archive_page_top2_hit_ge` | `physical_law_check` | `>= 0.90` | `0.9875` | **PASS** |
| `rbs2_clean_goc_tap_byte_exact_all_seeds` | `non_interference_check` | `== True` | `True` | **PASS** |
| `rbs2_clean_vault_roundtrip_exact_all_seeds` | `implementation_sanity` | `== True` | `True` | **PASS** |
| `rbs3_outer_filler_drift_exact_zero` | `implementation_sanity` | `== 0.0` | `0.0` | **PASS** |
| `rbs3_noether_norm_err_lt` | `physical_law_check` | `< 1e-12` | `1.1102230246251565e-15` | **PASS** |
| `rbs4_r3_mid_paragraph_body_diff_exact_zero` | `implementation_sanity` | `== 0.0` | `0.0` | **PASS** |
| `rbs4_r3_mid_paragraph_procrustes_lt` | `numerical_identity` | `< 1e-12` | `0.0` | **PASS** |
| `rbs4_r3_mid_paragraph_exact_strings_all` | `implementation_sanity` | `== True` | `True` | **PASS** |
| `rbs4_r3_zero_pickle_calls_traced` | `hygiene_check` | `== 0` | `0` | **PASS** |
| `rbs5_wt2_ptb_prob_norm_err_lt` | `numerical_identity` | `< 1e-9` | `1.9570948859192883e-15` | **PASS** |
| `rbs5_wt2_ptb_causal_prefix_invariance_exact_zero` | `causality_check` | `== 0.0` | `0.0` | **PASS** |
| `rbs6_10k_all4_regimes_1lit_recall_ge` | `physical_law_check` | `>= 0.99` | `1.0` | **PASS** |
| `rbs6_c12_counterfactual_strict_monotonic_all_seeds` | `physical_law_check` | `== True` | `False` | **FAIL** |
| `rbs6_d11_per_sector_monotonic_all_seeds` | `online_adaptation_check` | `== True` | `True` | **PASS** |
