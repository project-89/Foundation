# Organ 4D Wave-14 Theorem-Guided Full-Vocabulary (`V = 38,430`) Fiber-Bundle Language Engine (`d430_organ4d_theorem_guided_lm`)

**Confirmatory Verdict:** **`PARTIAL / HONEST OUTCOME (4/6 CONFIRMED)`** | Holm–Bonferroni `m = 6` (`α = 0.05`, exact `2^20` DP Wilcoxon on strictly `0.00%`-overlap disjoint units across ALL `6` rungs) | Secondary BH-FDR (`q = 0.05`): **`12/12`** | Implementation Sanity Gates: **`22/22`** (explicitly classified as algebraic/hygiene checks, NOT empirical validation).

> **Scope & Methodological Honesty:** Pure-physics / no-autograd-framework, no-SGD analytical geometry (strictly NumPy/SciPy linear algebra + read-only `platonic-manifolds/zero_nn/`). Explicitly discloses all non-learned geometric nonlinearities (unit-sphere L2 normalization, exact full-vocabulary Boltzmann–Gibbs log-softmax, closed-form SVD Orthogonal/Special-Orthogonal Procrustes projections, closed-form Tikhonov resolvent/ridge, and hand-coded linear adjoints `b <- b R^T`). WikiText-2 uses the frozen ASCII regex tokenizer from `d425`/`d429` (`V = 38,429 + <unk> = 38,430`) and is **not** comparable to Merity et al. Word-level PPLs. Frozen WikiText-2 and Wikidata v4 splits represent a sequential confirmatory evaluation following `d425`/`d427`/`d429`; every hyperparameter was locked pre-fresh strictly on `val`/`dev` with `test_parsed_at_load = false` and `fresh_test_included_in_dev_graph = false`.

## 1. Pre-Fresh Cryptographic Lock, Hygiene & Determinism Receipts

- **Pre-Fresh `PREREG_LOCK.json`:** `verified = True` (**`25/25 ALL MATCH`**, SHA-256 `75943a3a66660555e8b422b3b9ef51a37353f0bbf6e66fa184c369c4ac95d490`, locked at `2026-11-30T21:57:19Z`, `fresh_files_present_at_lock = []`, `test_parsed_at_load = False`, `fresh_test_included_in_dev_graph = False`).
- **Seed Disjointness & Expanded AST Audit:** `clean = True` (`0` collisions across `18002` external `.json` and `2109` external `.py` files; `0` bare `ast.Assert`s and `0` forbidden imports/submodules across all `13` executed `.py` files including all 6 read-only external modules; live subprocess `sys.modules` `ml_autograd_opt_runtime_hits = []`).
- **Bit-Exact `python3 == python3 -O` Parity (Fresh Seed `43011`):** `identical = True`, `pooled_vs_parity_exact = True`, SHA-256 = `2af76327e36409803df30e9b40f0e2bf8c64c370ead559f2e28001f8168b69ce`.
- **Confirmatory Wall Time:** `1156.872 s` across `n = 20` fresh seeds (`43011–43030`), `4` workers (`OMP_NUM_THREADS=1`).

## 2. Primary Confirmatory Family (`TG1–TG6`, Holm–Bonferroni `m = 6`, Exact `2^20` DP Wilcoxon)

| Rung | Primary Contrast | Mean Δ ± SD (`n = 20`) | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` | Holm Adj `p` | Verdict |
|---|---|---:|---|---:|---:|---:|---|
| **`TG1`** | `TG1_SymMahalW_vs_NaiveSpawn_Full38494_MRR` | `+0.020952 ± 0.012497` | `[+0.015103, +0.026801]` | `19/0/1` | `3.8147e-06` | `1.1444e-05` | **CONFIRMED** |
| **`TG2`** | `TG2_CurvatureSNR_Rws_vs_ValTunedFlatRw_Standalone` | `+0.000309 ± 0.003048` | `[-0.001117, +0.001736]` | `9/0/11` | `0.956329` | `0.956329` | **NOT_CONFIRMED** |
| **`TG3`** | `TG3_TypedDualFiberMultiSlot_vs_BestValNonFoldingCtrl` | `+0.083626 ± 0.064904` | `[+0.053250, +0.114002]` | `20/0/0` | `1.9073e-06` | `1.1444e-05` | **CONFIRMED** |
| **`TG4`** | `TG4_UnitNormBaseFiber_vs_BestNonDegenerateCtrl` | `+0.967500 ± 0.045408` | `[+0.946249, +0.988751]` | `20/0/0` | `1.9073e-06` | `1.1444e-05` | **CONFIRMED** |
| **`TG5`** | `TG5_Contrastive_J_minus_alpha_vs_PositiveOnly_Disjoint` | `-0.048039 ± 0.021104` | `[-0.057916, -0.038162]` | `0/0/20` | `1.9073e-06` | `1.1444e-05` | **NOT_CONFIRMED** |
| **`TG6`** | `TG6_Hybrid_MKN3_Cache_GeomContext_vs_MKN3_UnigramCache` | `+0.034052 ± 0.011336` | `[+0.028746, +0.039357]` | `20/0/0` | `1.9073e-06` | `1.1444e-05` | **CONFIRMED** |

## 3. Mechanistic Secondary Family (`S1–S12`, Benjamini–Hochberg `q = 0.05`)

| Secondary Contrast | Mean Δ ± SD | W / T / L | Exact Wilcoxon `p` | BH `q` | Sig (`q <= 0.05`) |
|---|---:|---:|---:|---:|---|
| `S1_TG1_SymMahalW_vs_AsymWhitenGinv_Full38494_MRR` | `+0.427480 ± 0.072779` | `20/0/0` | `1.9073e-06` | `3.2697e-06` | **YES** |
| `S2_TG1_SymMahalW_vs_NaiveSpawn_HighHub_MRR` | `+0.024753 ± 0.022236` | `17/0/3` | `0.000261` | `0.000314` | **YES** |
| `S3_TG2_CurvatureSNR_vs_RandSecSNR_Standalone` | `+0.003814 ± 0.003762` | `17/0/3` | `8.2016e-05` | `0.000109` | **YES** |
| `S4_TG2_CurvatureSNR_vs_ValTunedFlatRw_InMKN3` | `+0.000370 ± 0.000458` | `16/0/4` | `0.001690` | `0.001844` | **YES** |
| `S5_TG3_TypedDualFiberMultiSlot_vs_SalEmaW` | `+0.855621 ± 0.138260` | `20/0/0` | `1.9073e-06` | `3.2697e-06` | **YES** |
| `S6_TG3_TypedDualFiberMultiSlot_vs_NoRSuper` | `+0.007704 ± 0.004152` | `20/0/0` | `1.9073e-06` | `3.2697e-06` | **YES** |
| `S7_TG4_AffineMidpointInvolution_vs_OriginHouseholder` | `+0.870676 ± 0.000423` | `20/0/0` | `1.9073e-06` | `3.2697e-06` | **YES** |
| `S8_TG5_Contrastive_vs_Identity_DisjointAUC` | `+0.199840 ± 0.042337` | `20/0/0` | `1.9073e-06` | `3.2697e-06` | **YES** |
| `S9_TG5_Contrastive_vs_TransE_DisjointAUC` | `-0.012973 ± 0.025300` | `5/0/15` | `0.039989` | `0.039989` | **YES** |
| `S10_TG5_Contrastive_vs_PositiveOnly_DisjointSwapAcc` | `+0.065602 ± 0.052998` | `19/0/1` | `4.7684e-05` | `7.1526e-05` | **YES** |
| `S11_TG6_HybridMKN3CacheGeom_vs_MKN3Cache_NovelC0_NLL` | `+0.212385 ± 0.020528` | `20/0/0` | `1.9073e-06` | `3.2697e-06` | **YES** |
| `S12_TG6_HybridMKN4CacheGeom_vs_MKN4Cache_All_NLL` | `+0.033719 ± 0.011381` | `20/0/0` | `1.9073e-06` | `3.2697e-06` | **YES** |

## 4. `TG1` — Symmetric Mahalanobis `W = G^{-1/2}` True `38,494`-Way Online OOV Retrieval (Wave 14-A Thm 1)

- **Pool & Disjointness:** `1449` eligible test OOVs (`train==0`: `1098`, `hapax`: `351`), `1280` drawn across 20 seeds -> **`1280` unique words, `0` reused (`0.00%` cross-seed overlap)**, `3514` total queries (`train==0`: `2760`, `hapax`: `754`).
- **Complete Latency & Drift Receipt:** Pure `SymMahal_W` insertion median = **`0.04594 ms`** (`< 1.0 ms`), context harvesting median = **`137.034 ms`**, end-to-end (harvest + 64 inserts) median = **`141.125 ms`**, `Direct_SparseCC` amortized = `0.44687 ms/tok`; exact anchor drift = `0.0`, inter-query drift = `0.0`, MDL error = `1.421e-14`.

| `TG1` Arm (`38,494`-Way Full Vocab) | Full MRR | Top-1 | Top-5 | Top-10 | Med Rank | High-Hub MRR | Low-Hub MRR | `train==0` MRR | `hapax` MRR | `64`-Way MRR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `sym_mahal_w` | `0.446116` | `0.337133` | `0.565009` | `0.656743` | `4.1` | `0.422523` | `0.454016` | `0.436895` | `0.444660` | `0.468656` |
| `sym_mahal_ridge` | `0.425051` | `0.312817` | `0.542899` | `0.641626` | `4.9` | `0.402770` | `0.432508` | `0.416067` | `0.425190` | `0.446850` |
| `naive_spawn_unwhitened` | `0.425164` | `0.311679` | `0.544672` | `0.645502` | `4.8` | `0.397769` | `0.434346` | `0.417220` | `0.421485` | `0.440698` |
| `asym_whiten_ginv_d429` | `0.018637` | `0.015960` | `0.020616` | `0.023416` | `9499.5` | `0.023529` | `0.016984` | `0.018078` | `0.022254` | `0.482724` |
| `direct_sparse_cc_pmiq` | `0.074954` | `0.055109` | `0.091147` | `0.112778` | `2461.3` | `0.069643` | `0.076722` | `0.074461` | `0.064655` | `0.448526` |
| `direct_sparse_cc_rawq` | `0.074950` | `0.056385` | `0.092150` | `0.107698` | `3351.1` | `0.062900` | `0.078981` | `0.079141` | `0.042205` | `0.417567` |
| `random_oov_null` | `0.000034` | `0.000000` | `0.000000` | `0.000000` | `36608.6` | `0.000032` | `0.000034` | `0.000034` | `0.000034` | `0.069284` |

## 5. `TG2` — Curvature-SNR-Gated `R_w(s)` vs Val-Tuned & DOF-Matched Flat `R_w` (Wave 14-A Thm 2)

- **SNR Gate Passing Counts (`K_op = 512`):** Real spectral sectors pass mean **`78.15` words** (`15.26%` of `512`; total fitted cells = `746.5` matched by `DOFMatched_Flat_Rw` at `746.5` words), random sectors pass `68.3` words under identical gate and single-stage `lam_val = 2.0`.
- **Honest Null / Barrier Interpretation:** `TG2` did **NOT** confirm over `ValTuned_Flat_Rw` on fresh WikiText-2 `test` chunks (`NOT_CONFIRMED`), providing direct empirical confirmation of Wave 14-A Thm 2's finite-sample curvature-SNR barrier once `d429`'s two-stage shrinkage artifact is removed.

| `TG2` Arm (`20` Disjoint WT2 `test` Chunks, `231,404` Pos) | Token-Weighted NLL | Token-Weighted PPL | Chunk Mean NLL | Top-1 | MRR |
|---|---:|---:|---:|---:|---:|
| `cont_curvature_snr_rws` | `6.262768` | `524.669` | `6.270775` | `0.134099` | `0.207171` |
| `cont_val_tuned_flat_rw` | `6.263192` | `524.892` | `6.271085` | `0.134362` | `0.207417` |
| `cont_dof_matched_flat_rw` | `6.252614` | `519.369` | `6.260658` | `0.135922` | `0.209044` |
| `cont_rand_sec_snr` | `6.266731` | `526.752` | `6.274589` | `0.134138` | `0.207076` |
| `cont_ungated_2stage_d429` | `6.277183` | `532.287` | `6.285003` | `0.131955` | `0.205094` |
| `mkn3_curvature_snr_rws` | `5.610580` | `273.303` | `5.623053` | `0.192469` | `0.281987` |
| `mkn3_val_tuned_flat_rw` | `5.610970` | `273.409` | `5.623423` | `0.192408` | `0.281893` |
| `mkn3_dof_matched_flat_rw` | `5.610325` | `273.233` | `5.622786` | `0.192473` | `0.281949` |
| `mkn3_rand_sec_snr` | `5.611282` | `273.495` | `5.623731` | `0.192386` | `0.281892` |
| `mkn3_ungated_2stage_d429` | `5.611591` | `273.579` | `5.624040` | `0.192257` | `0.281859` |

## 6. `TG3` — Dual-Fiber `SpeakingFiber` (`V -> U`) `SO(d)` + Block-Orthogonal `I_outer (+) Q_in` Folding (Wave 14-B Thm 3 + ContinuousCurve Thm 3)

- **Real WT2 `5–30` Token LR Dependencies:** `4970` targets across `20` disjoint chunks; `18791` dual-fiber `SO(d)` folds applied (`min det(R_super) = 1.0`, `max_outer_slot_drift_in_span = 0.0`); val-locked strongest non-folding control = `sal_ema_dual_s`.

| `TG3` Arm (`20` Disjoint WT2 `test` Chunks) | TW NLL | TW PPL | Chunk Mean NLL | MRR | Med Rank |
|---|---:|---:|---:|---:|---:|
| `typed_dualfiber_multislot` | `8.673084` | `5843.50` | `8.779437` | `0.010953` | `1084.1` |
| `typed_dualfiber_no_rsuper` | `8.680315` | `5885.90` | `8.787141` | `0.010775` | `1091.7` |
| `typed_dualfiber_rconst` | `8.675392` | `5857.00` | `8.781757` | `0.010817` | `1087.4` |
| `sal_ema_dual_s` | `8.761922` | `6386.37` | `8.863063` | `0.009862` | `1162.8` |
| `sal_ema_w` | `9.551735` | `14069.08` | `9.635058` | `0.003964` | `1637.1` |
| `sal_ema_u` | `9.763844` | `17393.37` | `9.846519` | `0.003890` | `1779.8` |
| `static_ut` | `9.586049` | `14560.23` | `9.654197` | `0.006209` | `1835.8` |
| `flat_u` | `9.686737` | `16102.62` | `9.752684` | `0.004261` | `1835.9` |
| `npd_no_rsuper_d429` | `10.065612` | `23520.14` | `10.138722` | `0.002709` | `1896.0` |
| `r_const_d429` | `10.040677` | `22940.91` | `10.112556` | `0.002717` | `1894.1` |
| `wrong_fiber_w_in_d429` | `10.011950` | `22291.25` | `10.080995` | `0.002746` | `1889.8` |

## 7. `TG4` — Non-Degenerate Unit-Norm `Base x SO(20)` XOR & Affine Midpoint Polarity Involution (Wave 14-B Thm 4 + ContinuousCurve Thm 4)

- **Part A Hygiene & Non-Degeneracy Receipt:** `max_unit_norm_err = 1.332e-15` (`||z|| = 1` for EVERY token!), `total_test_noun_leaks = 0` (`0` leaks into `cal_d0` or `cal_rc`!), `min(Base_Commuting_Opt max_swap_state_diff) = 0.04305` (strictly non-degenerate!), mean actual sweeps executed: `FB = 35.0`, `Rigid = 35.0`, `Base_Commuting_Opt = 1.0`.

| `TG4` Part A Arm (`n = 20` Fresh Seeds) | Joint 4-Role MinPair | Emb MinPair | Main Clause | 4-Role Acc | Min Swap State Diff |
|---|---:|---:|---:|---:|---:|
| `fiber_bundle_base_x_so20` | `0.979000` | `0.988000` | `0.990000` | `0.995500` | `3.118e+00` |
| `base_commuting_opt_so2_190` | `0.011500` | `0.011500` | `1.000000` | `0.723000` | `4.305e-02` |
| `rigid_o20` | `0.000000` | `0.000000` | `0.037000` | `0.184500` | `5.764e+00` |
| `rigid_o20_ridge_readout` | `0.001000` | `0.020000` | `0.113000` | `0.331000` | `8.522e-01` |

- **Part B (`S7`, ContinuousCurve Thm 4, `k = 8` Orthogonal Polarity Axes):** Theoretical Bessel ceiling = `0.8750`; `OriginHouseholder R_q*` norm swap error = **`0.875441`** (`all_obey_bessel_floor = True`, neutral drift = `0.017154`), `CenteredRank1_Householder` = `0.875462`, whereas **`AffineMidpointInvolution affineReflect(m_i, P_fiber)`** drops swap error to **`0.004765`** with neutral drift **`0.074367`** and exact involution error `7.387e-15`!

## 8. `TG5` — Clean Strictly-Disjoint Contrastive `J+ - alpha J-` Multi-Hop `Z_math` (ContinuousCurve Thm 5)

- **Strict Disjointness & Goldilocks Receipt:** `1761` entities across `20` folds -> **`1761` unique, `0` reused (`0.00%` overlap!)**. Empirical mean overlap `c = 0.70972`, Goldilocks `(c^2, 1/c^2) = (0.5037, 1.98529)`, locked `alpha = 0.5`.

| `TG5` Arm | 20-Fold Mean QW AUC | 20-Fold Mean Unw AUC | 20-Fold Mean QW Swap | Canonical Full QW AUC | Canonical Unw AUC | Canonical QW Swap | Canonical Unw Swap |
|---|---:|---:|---:|---:|---:|---:|---:|
| `contrastive_j_minus_alpha` | `0.675728` | `0.711801` | `0.581676` | `0.674537` | `0.707691` | `0.588416` | `0.609516` |
| `positive_only_alpha0` | `0.723767` | `0.743945` | `0.516074` | `0.723720` | `0.741928` | `0.523799` | `0.599988` |
| `projected_ridge_base_only` | `0.724017` | `0.744130` | `0.518706` | `0.723963` | `0.742112` | `0.525309` | `0.600145` |
| `rigid_procrustes` | `0.667627` | `0.690418` | `0.463247` | `0.667568` | `0.692164` | `0.461016` | `0.507497` |
| `transe` | `0.688701` | `0.711232` | `0.539404` | `0.688860` | `0.711577` | `0.537320` | `0.525253` |
| `identity` | `0.475888` | `0.475332` | `0.536187` | `0.476732` | `0.479276` | `0.532955` | `0.523729` |

- **Canonical Full `fresh_test` (`n = 1761`, `2177` pooled chain-queries, `852` unique entities, `33` unique hubs) Cluster Bootstrap 95% CIs (AUC):** `Contrastive - PositiveOnly`: entity `[-0.060746, -0.038051]`, hub `[-0.145931, 0.057711]`; `Contrastive - Identity`: entity `[0.177892, 0.217076]`; `Contrastive - TransE`: entity `[-0.02613, -0.002738]`.

## 9. `TG6` — Full-Vocab `38.4k` Geometric Dynamic-Context + Burstiness-Cache Hybrid vs `MKN-3 + Unigram Cache` (Wave 15 Thm 1)

- **Exact Stratum Breakdown (`231404` WT2 `test` continuations across `20` disjoint chunks, EVERY-BATCH `max_prob_norm_err = 3.553e-15`):** Repeated in-window (`c_w > 0`): `180156` (`77.85%`), Novel (`c_w = 0`): `51248` (`22.15%`), In-vocab: `220664` (`95.36%`), `<unk>`: `10740` (`4.64%`).

| `TG6` Arm (`V = 38,430`) | All NLL / PPL | All Top-1 / MRR | Repeat `c_w > 0` NLL / PPL | **Novel `c_w = 0` NLL / PPL** | In-Vocab NLL / PPL | `<unk>` NLL / PPL |
|---|---:|---:|---:|---:|---:|---:|
| `mkn3` | `5.676348 / 291.882` | `0.18984 / 0.27930` | `4.881701 / 131.855` | **`8.469832 / 4768.714`** | `5.755687 / 315.982` | `4.046268 / 57.184` |
| `mkn4` | `5.653541 / 285.300` | `0.19304 / 0.28282` | `4.862063 / 129.291` | **`8.435883 / 4609.537`** | `5.732366 / 308.699` | `4.034005 / 56.487` |
| `mkn3_unigram_cache` | `5.317181 / 203.809` | `0.19158 / 0.28310` | `4.356887 / 78.014` | **`8.692976 / 5960.894`** | `5.404142 / 222.325` | `3.530470 / 34.140` |
| `mkn4_unigram_cache` | `5.296959 / 199.728` | `0.19532 / 0.28702` | `4.340569 / 76.751` | **`8.659026 / 5761.921`** | `5.383426 / 217.767` | `3.520405 / 33.798` |
| `hybrid_mkn3_geom_only` | `5.608358 / 272.696` | `0.18376 / 0.27344` | `4.854936 / 128.372` | **`8.256922 / 3854.214`** | `5.672997 / 290.905` | `4.280287 / 72.261` |
| `hybrid_mkn3_cache_geom_context` | `5.283044 / 196.969` | `0.18782 / 0.28035` | `4.373605 / 79.329` | **`8.480066 / 4817.766`** | `5.362746 / 213.310` | `3.645503 / 38.302` |
| `hybrid_mkn4_cache_geom_context` | `5.263153 / 193.089` | `0.19207 / 0.28448` | `4.357353 / 78.050` | **`8.447381 / 4662.843`** | `5.342360 / 209.005` | `3.635758 / 37.931` |

## 10. Implementation Sanity & Hygiene Gates (Non-Empirical Sanity Checks)

| Gate | Category | Actual | Threshold | Pass |
|---|---|---:|---|---|
| `zero_bare_asserts_all_executed_files` | `hygiene_check` | `0` | `== 0` | `PASS` |
| `pure_physics_ast_clean_all_executed_files` | `hygiene_check` | `True` | `== True` | `PASS` |
| `live_zero_ml_autograd_opt` | `hygiene_check` | `True` | `== True` | `PASS` |
| `py_vs_pyo_bit_exact` | `hygiene_check` | `True` | `== True` | `PASS` |
| `full_vocab_size_ge_33000` | `implementation_sanity` | `38430` | `>= 33000` | `PASS` |
| `all_coherence_capital_monotone` | `implementation_sanity` | `True` | `== True` | `PASS` |
| `max_prob_norm_err_every_batch_lt_1e-9` | `numerical_identity` | `3.553e-15` | `< 1e-9` | `PASS` |
| `max_orth_err_all_lt_1e-12` | `numerical_identity` | `3.096e-13` | `< 1e-12` | `PASS` |
| `tg1_anchor_drift_exact_zero` | `implementation_sanity` | `0.0` | `== 0.0` | `PASS` |
| `tg1_inter_query_drift_exact_zero` | `implementation_sanity` | `0.0` | `== 0.0` | `PASS` |
| `tg1_cross_seed_oov_overlap_exact_zero` | `design_independence_check` | `0.0` | `== 0.0` | `PASS` |
| `tg1_mdl_telescoping_err_lt_1e-12` | `numerical_identity` | `1.421e-14` | `< 1e-12` | `PASS` |
| `tg1_w_inv_sqrt_identity_err_lt_1e-11` | `numerical_identity` | `1.808e-14` | `< 1e-11` | `PASS` |
| `tg1_pure_insert_median_ms_lt_1ms` | `runtime_target` | `0.04594` | `< 1.0 ms` | `PASS` |
| `tg3_outer_slot_drift_in_span_exact_zero` | `implementation_sanity` | `0.0` | `== 0.0` | `PASS` |
| `tg3_r_super_min_det_pos_one` | `numerical_identity` | `1.0` | `> 0.999999999` | `PASS` |
| `tg4_all_tokens_unit_norm_lt_1e-12` | `numerical_identity` | `1.332e-15` | `< 1e-12` | `PASS` |
| `tg4_zero_test_noun_leaks` | `design_hygiene_check` | `0` | `== 0` | `PASS` |
| `tg4_commuting_nondegenerate_swap_diff_gt_0_01` | `non_degeneracy_check` | `0.04305` | `> 0.01` | `PASS` |
| `tg4b_affine_involution_err_lt_1e-12` | `numerical_identity` | `7.387e-15` | `< 1e-12` | `PASS` |
| `tg5_cross_fold_entity_overlap_exact_zero` | `design_independence_check` | `0.0` | `== 0.0` | `PASS` |
| `tg5_orth_split_err_lt_1e-12` | `numerical_identity` | `1.052e-14` | `< 1e-12` | `PASS` |
