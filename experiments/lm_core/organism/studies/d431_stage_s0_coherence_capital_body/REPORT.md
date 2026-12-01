# Stage S0: Coherence-Capital-Driven Continuous-Time Coupled-Oscillator Body (`d431_stage_s0_coherence_capital_body`)

**Confirmatory Verdict:** **`CONFIRMED (6/6 PRIMARY HOLM CONFIRMED)`** | Holm-Bonferroni `m = 6` (`alpha = 0.05`, exact `2^20` DP Wilcoxon on `n = 20` fresh disjoint seeds `43111-43130`) | Directional Secondary BH-FDR (`q = 0.05`): **`11/12` positive confirmations** (`0` significant reversals) | Implementation Sanity & Hygiene Gates: **`16/16`** (algebraic/physical-law/hygiene checks, NOT empirical hypothesis validation).

> **Scope, Solver Framing & Methodological Honesty:** Pure physics, mathematics, and analytical geometry strictly on Python stdlib + NumPy + read-only `zero_nn` (`nematic_lohe.py`, `causal_nematic.py`). **ZERO** `scipy` (not even `scipy.stats` — uses closed-form `t_{0.975, df=19} = 2.093024054408263`, `t_{0.975, df=3} = 3.182446305284263`, and pure-Python `2^n` DP Wilcoxon), **ZERO** ML/autograd/optimization libraries, **ZERO** backpropagation or SGD, **ZERO** `argmax`/`argmin`/`argsort` inside `LivingMindS0Body`, and **ZERO** `pickle` (`R3` uses strict `struct` + IEEE-754 `float64` + SHA-256; note that `import numpy` itself loads Python stdlib `pickle` internally in NumPy 2.3.5, while `d431` adds `0` `pickle` imports, `0` AST hits, and executes `0` `pickle` runtime calls under `sys.setprofile`). Discloses all non-learned geometric operations transparently: continuous-time Stuart-Landau + lit-only lateral-inhibition ODE (`C0`), local trace-norm Hebbian accumulation (`C1`), certified `CapitalLegal` Riemannian tangent ascent of Coherence Capital (`C_p = I_phi * PR^p`) in both the frozen Ear atlas and live `C1` key consolidation, closed-form eigendecomposition for `W = G^{-1/2}`, and closed-form SVD Orthogonal Procrustes for the frozen `K_op = 512` local gauge. Frozen WikiText-2 `test` (ASCII regex tokenizer, `V = 38,429 + <unk> = 38,430`, not comparable to Merity et al. word PPLs) is on its 5th sequential confirmatory look after `d425/d427/d429/d430`. `Probes B` and `C` are explicitly classified as **NON-CLAIM Locked Baseline Ledgers** establishing Stage S0's starting floor for Stages `S1 -> S5`.

## 1. Pre-Fresh Cryptographic Lock, Purity & Determinism Receipts

- **Pre-Fresh `PREREG_LOCK.json`:** `verified = True` (**`23/23 ALL MATCH`**, SHA-256 `f1a89e0dcf17cc908ccf9c4259fdfe5a8634c674e5b9d4577df7b781f1169431`, locked at `2026-12-01T03:50:43Z`, `fresh_files_present_at_lock = []`, `test_parsed_at_load = False`).
- **Seed Disjointness & Expanded AST Audit:** `clean = True` (`0` overlaps across `18011` external `.json` and `2117` external `.py` files; `0` bare `ast.Assert`s, `0` forbidden imports/symbols across all `11` audited `.py` files; `0` `argmax`/`argmin`/`argsort`/`argpartition` hits in `d431_body.py`).
- **Full-Suite Subprocess Live `sys.modules` Purity (`d431_data`, `d431_body`, `d431_probes`, `run_d431`):** `strict_banned_sys_modules_hits (scipy|torch|jax|tensorflow|sklearn|mlx|autograd|optax|flax) = []`, `pickle_added_by_d431_imports = []`, `pickle_runtime_calls_traced = 0`, `non_stdlib_top_level_modules = ['check_seed_disjointness', 'cython_runtime', 'd425_data', 'd430_data', 'd431_body', 'd431_data', 'd431_probes', 'numpy', 'run_d431']` (`pickle_loaded_by_bare_numpy_baseline = True`).
- **Bit-Exact `python3 == python3 -O` Parity (Fresh Seed `43111`):** `identical = True`, `pooled_vs_parity_exact = True`, SHA-256 = `aa80755d78d6d66a6ab5501e863e72152945656e86bdd29b7d9a8a35809cf89d`.
- **Confirmatory Runtime:** `853.651 s` across `n = 20` fresh seeds (`43111-43130`), `4` workers (`OMP/OPENBLAS/MKL/NUMBA/VECLIB = 1`).

## 2. Primary Confirmatory Family (`S0-1..S0-6`, Holm-Bonferroni `m = 6`, Exact `2^20` DP Wilcoxon)

| Rung | Primary Contrast | Mean Δ ± SD (`n = 20`) | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` | Holm Adj `p` | Verdict |
|---|---|---:|---|---:|---:|---:|---|
| **`S0-1`** | `S0_1_PhysicalBodyCC_vs_NoLatInh_Top1` | `+0.899305 ± 0.038120` | `[+0.881465, +0.917146]` | `20/0/0` | `1.9073e-06` | `1.1444e-05` | **CONFIRMED** |
| **`S0-2`** | `S0_2_ContinualJointAB_AfterR3_vs_UnprotectedOverwrite_Top1` | `+0.535243 ± 0.053202` | `[+0.510344, +0.560142]` | `20/0/0` | `1.9073e-06` | `1.1444e-05` | **CONFIRMED** |
| **`S0-3`** | `S0_3_SkewedHubRecall_CC_vs_UnregulatedNoCC_Top1` | `+0.007227 ± 0.008714` | `[+0.003148, +0.011305]` | `15/4/1` | `0.000275` | `0.000275` | **CONFIRMED** |
| **`S0-4`** | `S0_4_ProbeA_OscillatorSymMahal_vs_OscillatorUnwhitened_Full38494_MRR` | `+0.020115 ± 0.010349` | `[+0.015272, +0.024959]` | `19/0/1` | `9.5367e-06` | `1.9073e-05` | **CONFIRMED** |
| **`S0-5`** | `S0_5_ProbeE_DetachedCore_vs_NoLatInh_Top1` | `+0.841406 ± 0.034068` | `[+0.825462, +0.857351]` | `20/0/0` | `1.9073e-06` | `1.1444e-05` | **CONFIRMED** |
| **`S0-6`** | `S0_6_ProbeD_S0LinearMix_vs_MKN3UnigramCache_Full38430_NLL` | `+0.026879 ± 0.005861` | `[+0.024136, +0.029622]` | `20/0/0` | `1.9073e-06` | `1.1444e-05` | **CONFIRMED** |

## 3. Mechanistic Secondary Family (`S1..S12`, Directional BH-FDR `q = 0.05`)

| Secondary Contrast | Rung | Mean Δ ± SD | W / T / L | Exact Wilcoxon `p` | BH `q` | Dir OK | Status |
|---|---|---:|---:|---:|---:|---|---|
| `S1_S01_PhysicalBodyCC_vs_ShuffledNull_Top1` | `S0-1` | `+0.981944 ± 0.011243` | `20/0/0` | `1.9073e-06` | `2.5431e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `S2_S01_PhysicalBodyCC_NonInferior_ArgmaxOracle_Margin005` | `S0-1` | `+0.047917 ± 0.012514` | `20/0/0` | `1.9073e-06` | `2.5431e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `S3_S02_SetARetention_AfterR3AndB_vs_UnprotectedOverwrite_Top1` | `S0-2` | `+0.696528 ± 0.075406` | `20/0/0` | `1.9073e-06` | `2.5431e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `S4_S03_ActiveBankPR_CC_vs_UnregulatedNoCC` | `S0-3` | `+15.490856 ± 1.060773` | `20/0/0` | `1.9073e-06` | `2.5431e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `S5_S03_SkewedHubRecall_CC_vs_StaticFixedThreshold_Top1` | `S0-3` | `+0.136719 ± 0.049215` | `20/0/0` | `1.9073e-06` | `2.5431e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `S6_S04_ProbeA_OscillatorSymMahal_vs_FrozenStaticAtlas_MRR` | `S0-4` | `+0.442803 ± 0.078779` | `20/0/0` | `1.9073e-06` | `2.5431e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `S7_S04_ProbeA_OscillatorSymMahal_vs_NaiveSpawnDirect_MRR` | `S0-4` | `+0.020432 ± 0.010430` | `19/0/1` | `9.5367e-06` | `1.1444e-05` | `True` | **`CONFIRMED_POSITIVE`** |
| `S8_S05_ProbeE_DetachedCore_vs_ShuffledNull_Top1` | `S0-5` | `+0.906771 ± 0.037402` | `20/0/0` | `1.9073e-06` | `2.5431e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `S9_S06_ProbeD_S0LinearMix_vs_MKN3Cache_Top1` | `S0-6` | `+0.000041 ± 0.000409` | `9/5/6` | `0.561401` | `0.561401` | `True` | **`NOT_SIGNIFICANT`** |
| `S10_S06_ProbeD_S0LinearMix_vs_MKN3Cache_MRR` | `S0-6` | `+0.000255 ± 0.000276` | `17/0/3` | `0.000851` | `0.000928` | `True` | **`CONFIRMED_POSITIVE`** |
| `S11_S06_ProbeD_S0LinearMix_vs_MKN3Cache_NovelC0InVocContent_NLL` | `S0-6` | `+0.139693 ± 0.016125` | `20/0/0` | `1.9073e-06` | `2.5431e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `S12_S06_ProbeD_S0LinearMix2Scale_vs_ValTuned2ScaleCache_NLL` | `S0-6` | `+0.019932 ± 0.005886` | `20/0/0` | `1.9073e-06` | `2.5431e-06` | `True` | **`CONFIRMED_POSITIVE`** |

## 4. Core `BODY` (`S0-1`), `LEARNING + R3` (`S0-2`), & Coherence Capital (`S0-3`)

- **`S0-1` Physical Selection Without `argmax` (`96` real English `64D` concept pairs/seed, `1920/1920` unique -> `0.0%` cross-seed overlap):** Mean single-lit decision rate = **`1.000000`** (multi-lit = `0.000000`, zero-lit = `0.000000`); raw signed parity gap vs `ComputedArgmax_Oracle` = **`-0.002083`** (`|gap| = 0.008680`).

| `S0-1` Arm (`n = 20`) | Top-1 Mean ± SD | MRR Mean | Output Cosine Mean |
|---|---:|---:|---:|
| `s0_physical_body_cc` | `0.991667 ± 0.007071` | `0.994708` | `0.997997` |
| `no_lat_inh_body` | `0.092361 ± 0.038474` | `0.198263` | `0.544378` |
| `computed_argmax_oracle` | `0.993750 ± 0.011901` | `0.996059` | `0.995336` |
| `shuffled_null` | `0.009722 ± 0.009860` | `0.052605` | `0.164769` |

- **`S0-2` Continual Learning + `R3` Zero-Pickle Byte Kill-Restart (`Set A -> R3 -> Set B`):** Pre-kill Set A Top-1 = `0.994097`, post-kill Set A Top-1 = `0.994097`, max `R3` state abs diff = **`0.0`**, max post-restart recall drift = **`0.0`**.

| `S0-2` Arm (`n = 20`) | Joint A+B Top-1 | Set A Retention Top-1 | Set B Acquisition Top-1 | Joint A+B Cosine |
|---|---:|---:|---:|---:|
| `s0_physical_body_cc` | `0.989931` | `0.991320` | `0.987847` | `0.997581` |
| `unprotected_fast_overwrite` | `0.454688` | `0.294792` | `0.614583` | `0.736341` |
| `fixed_pool_no_novelty_hebbian` | `0.425347` | `0.472222` | `0.379861` | `0.769146` |

- **`S0-3` Quadratic Nematic Coherence Capital (`C_p = I_phi^nem * PR^p`, `p = 0.20`) Anti-Collapse on Zipf-Skewed Real English Hubs** (`16` frequent hubs + `48` rare concepts, stream length `256`):

| `S0-3` Arm (`n = 20`) | All Top-1 | Hub Top-1 | Rare Top-1 | All Cosine | Bank `PR` | Bank `C_p` | Active Regs |
|---|---:|---:|---:|---:|---:|---:|---:|
| `s0_physical_body_cc` | `0.978906` | `0.957031` | `0.987500` | `0.994657` | `31.6399` | `121.2017` | `64.45` |
| `unregulated_nocc_body` | `0.971680` | `0.935937` | `0.984115` | `0.991567` | `16.1490` | `109.1927` | `62.65` |
| `pr_bar_only_no_repulsion` | `0.975195` | `0.948438` | `0.986719` | `0.991996` | `16.0300` | `109.9810` | `63.20` |
| `static_fixed_threshold` | `0.842188` | `0.676562` | `0.897396` | `0.942722` | `17.8769` | `96.0452` | `54.00` |

## 5. Permanent Fixed 5-Probe Stage S0 Baseline Ledger (`Probes A-E`, Exported to `stage_s0_baseline_ledger.json`)

### 5.1 `Probe A` (`S0-4`) — True Full-`38494`-Way Online OOV Learning in Live `S0` Oscillator Core

- **Disjoint Pool & Drift Receipt:** `1280/1280` unique unseen WikiText-2 OOV words (`0.0%` cross-seed overlap), `3565` held-out queries; median live oscillator insert latency = **`6.0945 ms`**, anchor drift = **`0.0`**, `R3` kill-restart diff = **`0.0`**, live `C0` oscillator competition `64`-way Top-1 = `0.230375` (mean carved registers: SymMahal `64.0/64`, Unwhitened `63.9/64`).

| `Probe A` Arm (`38,494`-Way Full Vocab, `n = 20`) | Full MRR | Full Top-1 | Full Top-5 | Full Top-10 | Med Rank | `64`-Way MRR |
|---|---:|---:|---:|---:|---:|---:|
| `s0_oscillator_sym_mahal` | `0.442803` | `0.336572` | `0.557650` | `0.660533` | `4.1` | `0.466048` |
| `s0_oscillator_sym_mahal_keys` | `0.270281` | `0.201987` | `0.342738` | `0.387372` | `64.5` | `0.381330` |
| `s0_oscillator_unwhitened` | `0.422688` | `0.313274` | `0.539909` | `0.644102` | `4.7` | `0.439869` |
| `naive_spawn_direct` | `0.422371` | `0.312303` | `0.540394` | `0.644830` | `4.7` | `0.439440` |
| `sym_mahal_direct_oracle` | `0.442803` | `0.336572` | `0.557650` | `0.660533` | `4.1` | `0.466048` |
| `frozen_static_atlas` | `0.000000` | `0.000000` | `0.000000` | `0.000000` | `38494.0` | `0.000000` |

### 5.2 `Probe B` (NON-CLAIM Locked Baseline Ledger for `S1` & `S3`) — Long-Range Fact Recall Across Intervening WikiText-2 Text

| Intervening Lag `L` | Total Trials | `S0_BareBody` Top-1 / MRR | `ValTuned_DecayingEMA` Top-1 / MRR | `Symbolic_2Scale_Cache` Top-1 / MRR |
|---|---:|---:|---:|---:|
| `L = 16` | `320` | `0.8031 / 0.8188` | `0.0187 / 0.0899` | `0.2625 / 0.5339` |
| `L = 64` | `320` | `0.8187 / 0.8289` | `0.0094 / 0.0859` | `0.1219 / 0.4088` |
| `L = 128` | `320` | `0.8125 / 0.8302` | `0.0219 / 0.0944` | `0.0719 / 0.3473` |

### 5.3 `Probe C` (NON-CLAIM Locked Baseline Ledger for `S2` & `S4`) — Zero-Oracle Nested Role-Swap (`L = 1..4`)

- **Zero-Oracle Receipt:** `zero_oracle_index_splits = True`, `abelian_max_commutator_max = 5.579e-16` (strictly commuting `SO(2)^32`).

| Nesting Depth `L` | Total Min Pairs | `S0_BareBody` MinPair Joint / Single Role | `Commuting_Abelian` MinPair Joint / Single Role |
|---|---:|---:|---:|
| `L = 1` | `640` | `0.1297 / 0.4945` | `0.0000 / 0.5000` |
| `L = 2` | `640` | `0.0844 / 0.3156` | `0.0000 / 0.2602` |
| `L = 3` | `640` | `0.0344 / 0.2211` | `0.0000 / 0.1602` |
| `L = 4` | `640` | `0.0187 / 0.1508` | `0.0000 / 0.1281` |

### 5.4 `Probe D` (`S0-6`) — Full-Vocab `38,430` Wave 16-B Thm 4 Linear Mixture (`mix_only`, ZERO Gibbs Tilting)

- **Coverage & Oscillator Coupling Receipt:** `231404` WT2 `test` continuations across `20` disjoint chunks; every-batch `max_prob_norm_err = 3.553e-15`; live `S0` oscillator online episode writes = `42727`, familiarity-gated hit rate = `0.1053`.

| `Probe D` Arm (`V = 38,430`, `20` Disjoint Chunks) | All TW NLL (PPL) | All Top-1 | All MRR | Repeat `c>0` NLL | Novel `c=0` Content NLL | In-Vocab NLL |
|---|---:|---:|---:|---:|---:|---:|
| `mkn3` | `5.676348 (291.88)` | `0.189837` | `0.279297` | `4.881701` | `8.869652` | `5.755687` |
| `mkn3_unigram_cache` | `5.317181 (203.81)` | `0.191583` | `0.283100` | `4.356887` | `9.092796` | `5.404142` |
| `s0_linear_mix_mkn3_cache` | `5.290607 (198.46)` | `0.191622` | `0.283348` | `4.359077` | `8.953140` | `5.374924` |
| `s0_linear_mix_no_osc_ablation` | `5.291487 (198.64)` | `0.191622` | `0.283338` | `4.359879` | `8.954379` | `5.375850` |
| `val_2scale_unicache` | `5.284608 (197.28)` | `0.191354` | `0.282752` | `4.300458` | `9.144089` | `5.372698` |
| `s0_linear_mix_2scale_cache` | `5.265056 (193.46)` | `0.191392` | `0.282905` | `4.312834` | `8.999873` | `5.350870` |
| `val_uni_plus_bicache_ref` | `5.073554 (159.74)` | `0.213030` | `0.313345` | `4.005941` | `9.231722` | `5.164904` |
| `s0_linear_mix_uni_plus_bicache` | `5.044911 (155.23)` | `0.213665` | `0.314065` | `4.008359` | `9.080785` | `5.133731` |

### 5.5 `Probe E` (`S0-5`) — Detached Non-Language Core (`S^{63}` Clustered Trajectories, `Set A -> R3 -> Set B`)

- **Zero-Language Detachment Receipt:** `8` clusters, `64` continuous `S^63` pairs; `R3` detached max abs diff = **`0.0`**, single-lit decision rate = **`1.000000`**.

| `Probe E` Detached Arm (`n = 20`) | Top-1 Mean | MRR Mean | Cosine Mean |
|---|---:|---:|---:|
| `s0_detached_core` | `0.922656` | `0.943321` | `0.987956` |
| `s0_detached_set_a` | `0.930208` | `0.949868` | `0.989349` |
| `s0_detached_set_b` | `0.910938` | `0.932590` | `0.985542` |
| `no_lat_inh_detached_core` | `0.081250` | `0.240884` | `0.655398` |
| `shuffled_detached_null` | `0.015885` | `0.075235` | `0.110916` |

## 6. Implementation Sanity & Hygiene Gates (Exact 1-to-1 Match With `PREREG_LOCK.json`)

| Gate | Category | Actual | Threshold | Pass |
|---|---|---:|---|---|
| `zero_bare_asserts_all_executed_files` | `hygiene_check` | `0` | `== 0` | **PASS** |
| `zero_argmax_in_d431_body` | `physical_law_check` | `0` | `== 0` | **PASS** |
| `pure_physics_ast_clean_all_executed_files` | `hygiene_check` | `True` | `== True` | **PASS** |
| `live_zero_scipy_ml_autograd_pickle` | `hygiene_check` | `True` | `== True` | **PASS** |
| `py_vs_pyo_bit_exact` | `hygiene_check` | `True` | `== True` | **PASS** |
| `full_vocab_size_ge` | `implementation_sanity` | `38430` | `>= 33000` | **PASS** |
| `atlas_coherence_capital_monotone` | `implementation_sanity` | `True` | `== True` | **PASS** |
| `body_cc_monotone_violations_exact_zero` | `physical_law_check` | `0` | `== 0` | **PASS** |
| `r3_byte_kill_restart_max_diff_exact_zero` | `implementation_sanity` | `0.0` | `== 0.0` | **PASS** |
| `s01_cross_seed_concept_overlap_exact_zero` | `design_independence_check` | `0.0` | `== 0.0` | **PASS** |
| `s04_cross_seed_oov_overlap_exact_zero` | `design_independence_check` | `0.0` | `== 0.0` | **PASS** |
| `s04_anchor_drift_exact_zero` | `implementation_sanity` | `0.0` | `== 0.0` | **PASS** |
| `s04_w_inv_sqrt_identity_err_lt` | `numerical_identity` | `1.736e-14` | `< 1e-11` | **PASS** |
| `s06_max_prob_norm_err_every_batch_lt` | `numerical_identity` | `3.553e-15` | `< 1e-9` | **PASS** |
| `s06_r_flat_orth_err_lt` | `numerical_identity` | `2.222e-14` | `< 1e-12` | **PASS** |
| `probec_abelian_max_commutator_lt` | `numerical_identity` | `5.579e-16` | `< 1e-12` | **PASS** |
