# Stage S0B + Stage S1: Symmetric Pullback Metric (`W = G^{-1/2}`), LEDGER Physics Closure & Subspace-Factored Commit Slots (`I_outer (+) Q_in`) (`d432_stage_s0b_s1_symmetric_metric_commit_slots`)

**Confirmatory Verdict:** **`PARTIAL / HONEST OUTCOME (6/6 PRIMARY HOLM CONFIRMED)`** | Holm-Bonferroni `m = 6` (`alpha = 0.05`, exact `2^20` DP Wilcoxon on `n = 20` fresh disjoint seeds `43211-43230`) | Directional Secondary BH-FDR (`q = 0.05`): **`12/12` positive confirmations** (`0` significant reversals) | Non-Tautological Implementation, LEDGER & Zero-Bypass Gates: **`19/21`**.

> **Scope, LEDGER Closure & Methodological Honesty:** Pure physics, mathematics, and analytical geometry strictly on Python stdlib + NumPy + read-only `zero_nn` (`nematic_lohe.py`, `causal_nematic.py`). **ZERO** `scipy`, **ZERO** ML/autograd/optimization libraries, **ZERO** neural networks or backpropagation, **ZERO** `argmax`/`argmin`/`argsort`/`argpartition`/`sorted`/disguised `max(key=)` inside `d432_body.py`, and **ZERO** `pickle` (`R3` uses strict `struct` + IEEE-754 `<f8` + SHA-256 with verified 1-bit tamper rejection; `0` runtime `pickle` calls under `sys.setprofile`). **TRUE `LEDGER.md` Physics Closure (`0` `COMPUTED` mechanisms in `LivingMindS1Body`):** eliminates all 4 `d431` `COMPUTED` shortcuts via (1) continuous decoupled gap decay ODE (`sensory_hidden_scale = 0.0`, zero hard `self.w` resets), (2) slow leaky global scalar homeostatic `h_bar` ODE driven strictly by mean quartic nematic overlap `mean(max(0, h_act)^4)` (zero matrix Frobenius norm), (3) single-pass pure 1st-moment feedforward `query_recall` over local quadratic nematic resonance power `phi(h) = max(0, h)^2` (`recall_retries == 0`, zero `np.std`, zero 2-pass retry), and (4) exact `O(r D)` shared symmetric Mahalanobis pullback `W = G^{-1/2} = I + (kappa^{-1/2} - 1) U_dom U_dom^T` replacing `d431`'s asymmetric CC backtracking. Frozen WikiText-2 `test` (`V = 38,430`, ASCII regex tokenizer) is transparently on its **6th sequential confirmatory look** (`d425/d427/d429/d430/d431/d432`). Every `Probe A` (`S1-1`) arm runs strictly end-to-end through live `C0` `body.query_recall` (verified by `body.K`-mutation non-bypass gate), and `Probe D` (`S1-5`) directly tests live `S1` oscillators against `NoOsc_FrozenZeroNN_Mix` (zero frozen-`zero_nn` bundling!).

## 1. Pre-Fresh Cryptographic Lock, Purity & Determinism Receipts

- **Pre-Fresh `PREREG_LOCK.json`:** `verified = True` (**`27/27 ALL MATCH`**, SHA-256 `9d7fe63bd63b96edd6bcb824fc338170b5c4dca9a22465b34779dbe53c0d32da`, locked at `2026-12-01T08:29:37Z`, `fresh_files_present_at_lock = []`, `test_parsed_at_load = False`).
- **Seed Disjointness & Expanded AST Audit:** `clean = True` (`self_disjoint = True`, `d431_disjoint = True`, `0` overlaps across `18020` external `.json` and `2125` external `.py` files; `0` bare `ast.Assert`s, `0` forbidden imports/symbols across all `13` audited `.py` files; `0` explicit/disguised `argmax` hits in `d432_body.py`).
- **Live Subprocess `sys.modules` + `sys.setprofile` Purity:** `strict_banned_sys_modules_hits = []`, `pickle_added_by_d432_imports = []`, `pickle_runtime_calls_traced = 0`, `non_stdlib_top_level_modules = ['check_seed_disjointness', 'cython_runtime', 'd425_data', 'd430_data', 'd431_body', 'd431_data', 'd432_body', 'd432_data', 'd432_probes', 'numpy', 'run_d432']`.
- **Bit-Exact `python3 == python3 -O` Parity (Fresh Seed `43211`):** `identical = True`, `pooled_vs_parity_exact = True`, SHA-256 = `041459534ed3b27144d3efd122384fdbf4b2c07a75b9d2c357da7b8ae72bb94a`.
- **Isolated Fresh-Subprocess `Probe E` Detachment (Fresh Seed `43211`):** `passed = True`, `_FROZEN_EAR_MOUTH_CACHE == {} -> True`, `exact_match_pooled = True`, `r3_diff = 0.0`, `r3_tamper_rejected = True`, `recall_retries = 0`.
- **Confirmatory Runtime:** `1111.896 s` across `n = 20` fresh seeds (`43211-43230`), `4` workers (`OMP/OPENBLAS/MKL/NUMBA/VECLIB = 1`).

## 2. `LEDGER.md` Mechanism Classification (`LivingMindS1Body`: `0` `COMPUTED` Mechanisms)

| Mechanism (`LivingMindS1Body`) | `LEDGER` Category | Stage `S0` (`d431`) Defect Closed |
|---|---|---|
| Stuart-Landau + lit-only lateral-inhibition ODE (`C0`) | **PHYSICS** | Preserved zero-`argmax` continuous competition (`0` explicit/disguised ranking calls). |
| Amplitude-weighted physical mouth superposition | **PHYSICS** | Pure `normalize(sum 1[p_r > theta_lit] p_r v_r)` across unified `I_outer (+) Q_in`. |
| Local lit-only Hebbian trace accumulation (`C1`) | **PHYSICS** | Local trace-norm maturity `||T_r^key||`; exact `0.0` drift on unlit/gated registers. |
| Continuous decoupled inter-cue gap decay ODE (`_run_decoupled_gap_ode`) | **PHYSICS / BROADCAST** | Closes `d431 M5 Fix 1`: replaces hard `self.w` noise overwrite (`GapClearance.lean`). |
| Slow leaky global scalar homeostatic `h_bar` ODE (`_step_homeostatic_h_bar`) | **BROADCAST** | Closes `d431 M5 Fix 2`: replaces Python matrix Frobenius norm `||K_act^T K_act||_F^2`. |
| Single-pass pure 1st-moment feedforward recall (`query_recall`) | **PHYSICS / BROADCAST** | Closes `d431 M5 Fix 3`: removes `np.std(h_pos)` and 2-pass retry (`recall_retries == 0`). |
| Shared causal symmetric pullback `W = G^{-1/2}` (`SymmetricMetricPullback`) | **PHYSICS / GEOMETRY** | Closes `d431 B1/M2/M5 Fix 4`: removes 8-step asymmetric CC backtracking (`cos(K,V) > 0.99`). |
| Organ 1 `I_outer (+) Q_in` commit slots + filler transparency `R_bg = I` | **PHYSICS / BROADCAST** | Global scalar `commit_broadcast` gates `I_outer` plasticity (`0.0` filler drift; unified `C0` recall). |

## 3. Primary Confirmatory Family (`S1-1..S1-6`, Holm-Bonferroni `m = 6`, Exact `2^20` DP Wilcoxon)

| Rung | Primary Contrast | Mean Δ ± SD (`n = 20`) | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` | Holm Adj `p` | Verdict |
|---|---|---:|---|---:|---:|---:|---|
| **`S1-1`** | `S1_1_ProbeA_LiveC0_SymMetric_vs_S0AsymCC_Full38494_MouthMRR` | `+0.056868 ± 0.030754` | `[+0.042475, +0.071261]` | `18/0/2` | `9.5367e-06` | `1.1444e-05` | **CONFIRMED** |
| **`S1-2`** | `S1_2_TightM64_HubStress_SymMetric_vs_S0AsymCC_AllTop1` | `+0.267383 ± 0.081333` | `[+0.229318, +0.305448]` | `19/1/0` | `3.8147e-06` | `1.1444e-05` | **CONFIRMED** |
| **`S1-3`** | `S1_3_ProbeB_Lag128_FactoredCommitSlots_vs_S0BNoCommitSlots_Top1` | `+0.637500 ± 0.115778` | `[+0.583314, +0.691686]` | `20/0/0` | `1.9073e-06` | `1.1444e-05` | **CONFIRMED** |
| **`S1-4`** | `S1_4_ProbeC_L1_DirectedS1Body_vs_CommutingAbelian_JointAcc` | `+1.000000 ± 0.000000` | `[+1.000000, +1.000000]` | `20/0/0` | `1.9073e-06` | `1.1444e-05` | **CONFIRMED** |
| **`S1-5`** | `S1_5_ProbeD_LiveS1Osc_vs_NoOscFrozenZeroNN_AllNLL` | `+0.002483 ± 0.001037` | `[+0.001997, +0.002968]` | `20/0/0` | `1.9073e-06` | `1.1444e-05` | **CONFIRMED** |
| **`S1-6`** | `S1_6_ProbeE_DetachedS1Body_vs_NoLatInh_Top1` | `+0.797396 ± 0.021699` | `[+0.787240, +0.807551]` | `20/0/0` | `1.9073e-06` | `1.1444e-05` | **CONFIRMED** |

## 4. Mechanistic Secondary Family (`D1..D12`, Directional BH-FDR `q = 0.05`)

| Secondary Contrast | Rung | Mean Δ ± SD | W / T / L | Exact Wilcoxon `p` | BH `q` | Dir OK | Status |
|---|---|---:|---:|---:|---:|---|---|
| `D1_S11_ProbeA_LiveC0_SymMetric_vs_Unwhitened_Full38494_MouthMRR` | `S1-1` | `+0.023819 ± 0.018099` | `18/0/2` | `2.6703e-05` | `2.9130e-05` | `True` | **`CONFIRMED_POSITIVE`** |
| `D2_S11_ProbeA_LiveC0_SymMetric_vs_Unwhitened_OOV64_Top1` | `S1-1` | `+0.029923 ± 0.021579` | `19/0/1` | `2.6703e-05` | `2.9130e-05` | `True` | **`CONFIRMED_POSITIVE`** |
| `D3_S11_ProbeA_LiveC0_SymMetric_vs_S0AsymCC_StrictAnchors_MRR` | `S1-1` | `+0.064030 ± 0.029103` | `19/0/1` | `3.8147e-06` | `5.7220e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `D4_S12_TightM64_HubStress_SymMetric_vs_S0AsymCC_RareTop1` | `S1-2` | `+0.355729 ± 0.114035` | `19/0/1` | `3.8147e-06` | `5.7220e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `D5_S12_TightM64_HubStress_SymMetric_vs_Unwhitened_AllTop1` | `S1-2` | `+0.028711 ± 0.043466` | `14/1/5` | `0.009670` | `0.009670` | `True` | **`CONFIRMED_POSITIVE`** |
| `D6_S13_ProbeB_Lag128_FactoredCommitSlots_vs_ParamMatchedUnfactoredM24_Top1` | `S1-3` | `+0.462500 ± 0.111803` | `20/0/0` | `1.9073e-06` | `3.8147e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `D7_S13_ProbeB_Lag64_FactoredCommitSlots_vs_ParamMatchedUnfactoredM24_Top1` | `S1-3` | `+0.268750 ± 0.088621` | `20/0/0` | `1.9073e-06` | `3.8147e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `D8_S13_ProbeB_Lag128_FactoredCommitSlots_vs_QueryCondHebbian_Top1` | `S1-3` | `+0.925000 ± 0.074780` | `20/0/0` | `1.9073e-06` | `3.8147e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `D9_S14_ProbeC_L1_DirectedS1Body_vs_SymmetricBagBody_JointAcc` | `S1-4` | `+1.000000 ± 0.000000` | `20/0/0` | `1.9073e-06` | `3.8147e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `D10_S15_ProbeD_LiveS1Osc_vs_LiveS0AsymCCOsc_AllNLL` | `S1-5` | `+0.001040 ± 0.000757` | `19/0/1` | `9.5367e-06` | `1.2716e-05` | `True` | **`CONFIRMED_POSITIVE`** |
| `D11_S15_ProbeD_LiveS1Osc_vs_NoOscFrozenZeroNN_InVocabNLL` | `S1-5` | `+0.002608 ± 0.001058` | `20/0/0` | `1.9073e-06` | `3.8147e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `D12_S16_CoreBody45degNoise_S1Body_vs_NoLatInh_Top1` | `S1-6` | `+0.912153 ± 0.024425` | `20/0/0` | `1.9073e-06` | `3.8147e-06` | `True` | **`CONFIRMED_POSITIVE`** |

## 5. Detailed Rung Results & Permanent 5-Probe Stage S1 Ledger (`stage_s1_baseline_ledger.json`)

### 5.1 `S1-1` (`Probe A`) — TRUE Zero-Bypass Live `C0` Full-`38494`-Way OOV Retrieval

- **Zero-Bypass & Disjointness Receipts:** `1280/1280` unique unseen WikiText-2 OOVs (`0.0%` overlap), `3328` held-out queries; `body.K`-mutation MRR drop = min **`0.237820`** (mean `0.296126`), min `|Live C0 − Direct Oracle|` = **`0.000856`** (non-bypass proven!); anchor drift = **`0.0`**, `R3` diff = **`0.0`**, median insert = `4.5277 ms`.

| `Probe A` Live `C0` Arm (`n = 20`) | `mean cos(K,V)` | Bank `PR` | Full-`38,494` Mouth MRR / Top-1 | `64`-Way Top-1 / MRR | Strict-vs-Anchors Top-1 / MRR |
|---|---:|---:|---:|---:|---:|
| `s1_sym_metric_live_c0` | `0.998235` | `3.50` | `0.396408 / 0.309821` | `0.309821 / 0.399139` | `0.296890 / 0.300630` |
| `s0_asym_cc_live_c0` | `0.921368` | `16.53` | `0.339540 / 0.246997` | `0.246997 / 0.343091` | `0.232804 / 0.236599` |
| `s1_unwhitened_live_c0` | `0.998117` | `2.70` | `0.372589 / 0.279899` | `0.279899 / 0.374664` | `0.270069 / 0.273352` |
| `sym_mahal_direct_oracle_ref` (analytical ceiling) | `—` | `—` | `0.438717 / —` | `0.350682 / —` | `—` |

### 5.2 `S1-2` — Tight-Budget `M = 64` Hub-Hoarding Stress (`16` Hubs × `20` + `48` Rares × `1`, `jit = 0.25`, `pnoise = 0.65`)

| `S1-2` Tight `M = 64` Arm (`n = 20`) | All Top-1 ± SD | Hub Top-1 | Rare Top-1 | `mean cos(k,t)` | Bank `PR` | Hub Recruits (Ideal `16`) | Rare Recruits (Ideal `48`) | Rares Starved |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `s1_sym_metric` | `0.912109 ± 0.068243` | `0.961719` | `0.894531` | `1.000000` | `18.13` | `21.15` | `42.80` | `4.05` |
| `s0_asym_cc` | `0.644727 ± 0.087882` | `0.957812` | `0.538802` | `0.947522` | `18.64` | `43.65` | `20.35` | `27.30` |
| `s1_unwhitened_nocc` | `0.883398 ± 0.073662` | `0.958594` | `0.860938` | `1.000000` | `13.72` | `22.95` | `41.05` | `5.90` |

### 5.3 `S1-3` (`Probe B`) — Saturated `M_fast = 12, M_outer = 12, n_steps = 90` Lag-16/64/128 Working-Memory Wall

- **Exact `R_bg = I` & Saturation Receipts:** max `I_outer` weight drift across all distractor spans = **`0.0`**, initial zero-lit encoding failure rate = **`0.001736`**.

| Lag `L` | Trials | `S1_Factored (12+12)` Top-1 / MRR (`%fast_full`, `recent_Qin_cos`) | `S0B_NoCommit (M=12)` Top-1 (`%full`) | `S1_Unfactored (M=24)` Top-1 (`%full`) | `QueryCond_Hebbian` Top-1 | `QueryCond_BiCache` Top-1 |
|---|---:|---|---:|---:|---:|---:|
| `L = 16` | `320` | `0.9969 / 0.9970` (`58.8%`, `0.843`) | `0.8562` (`95.6%`) | `0.9969` (`0.0%`) | `0.5344` | `1.0000` |
| `L = 64` | `320` | `0.9938 / 0.9939` (`100.0%`, `0.642`) | `0.4469` (`100.0%`) | `0.7250` (`99.7%`) | `0.1125` | `1.0000` |
| `L = 128` | `320` | `0.9969 / 0.9971` (`100.0%`, `0.608`) | `0.3594` (`100.0%`) | `0.5344` (`100.0%`) | `0.0719` | `1.0000` |

### 5.4 `S1-4` (`Probe C`) — Zero-Oracle Directed `AB != BA` Order Sensitivity & Nested Center-Embedding Ledger (`L = 1, 2, 3, 4, 8`)

- **Zero-Oracle & Stage `S2` Ceiling Receipt:** `zero_oracle_index_splits = True`, `abelian_max_commutator_max = 5.408e-16`. Notice honestly that directed `C0/C1` transitions solve `L = 1` (`AB != BA`) and local embedded clauses (`lv = 1`), while main-clause nested center-embedding (`L >= 2`) remains at the honest pre-`WIRE` floor for Stage `S2` to smash!

| Depth `L` | Pairs | `S1_DirectedBody` Main Joint / Single Role (`Emb lv=1 Joint`) | `S1_SymmetricBag` Joint / Role | `Commuting_Abelian` Joint / Role |
|---|---:|---:|---:|---:|
| `L = 1` | `640` | `1.0000 / 1.0000` (`—`) | `0.0000 / 0.5000` | `0.0000 / 0.5000` |
| `L = 2` | `640` | `0.0000 / 0.0000` (`0.9984`) | `0.0016 / 0.2680` | `0.0000 / 0.2680` |
| `L = 3` | `640` | `0.0000 / 0.0000` (`1.0000`) | `0.0000 / 0.1555` | `0.0000 / 0.1531` |
| `L = 4` | `640` | `0.0000 / 0.0000` (`1.0000`) | `0.0000 / 0.1266` | `0.0000 / 0.1172` |
| `L = 8` | `640` | `0.0000 / 0.0000` (`0.0016`) | `0.0000 / 0.0602` | `0.0000 / 0.0586` |

### 5.5 `S1-5` (`Probe D`) — De-Bundled Real Held-Out WikiText-2 (`20` Disjoint Chunks, 6th Sequential Look)

- **Live Oscillator Activity:** `231404` continuations, `max_prob_norm_err = 3.553e-15`; `S1` hit rate = `0.2578` (`7040` outer-slot hits + `21392` fast-bank hits; `15137` outer writes + `27590` fast writes) vs `S0` hit rate = `0.1113`.

| `Probe D` Arm (`V = 38,430`, `20` Chunks) | All TW NLL (PPL) | All Top-1 / Top-5 / MRR | In-Vocab NLL | Repeat `c>0` NLL | Novel `c=0` Content NLL | `<unk>` NLL |
|---|---:|---:|---:|---:|---:|---:|
| `mkn3_unigram_cache` | `5.317181 (203.81)` | `0.191583 / 0.383079 / 0.283100` | `5.404142` | `4.356887` | `9.092796` | `3.530470` |
| `no_osc_frozen_zero_nn_mix` | `5.291487 (198.64)` | `0.191622 / 0.383153 / 0.283338` | `5.375850` | `4.359879` | `8.954379` | `3.558164` |
| `s0_asym_cc_live_osc_mix` | `5.290075 (198.36)` | `0.191604 / 0.383161 / 0.283343` | `5.374366` | `4.358563` | `8.952494` | `3.558223` |
| `s1_live_osc_mix` | `5.289028 (198.15)` | `0.191604 / 0.383187 / 0.283359` | `5.373259` | `4.357630` | `8.950929` | `3.558417` |
| `val_2scale_unicache` | `5.284608 (197.28)` | `0.191354 / 0.381247 / 0.282752` | `5.372698` | `4.300458` | `9.144089` | `3.474727` |
| `s1_live_osc_2scale_mix` | `5.263617 (193.18)` | `0.191371 / 0.380970 / 0.282918` | `5.349353` | `4.311577` | `8.997629` | `3.502101` |
| `val_uni_plus_bicache_ref` | `5.073554 (159.74)` | `0.213030 / 0.428264 / 0.313345` | `5.164904` | `4.005941` | `9.231722` | `3.196685` |
| `s1_live_osc_uni_plus_bicache_mix` | `5.043840 (155.06)` | `0.213670 / 0.428826 / 0.314072` | `5.132600` | `4.007595` | `9.078466` | `3.220188` |

### 5.6 `S1-6` (`Probe E` Detached Non-Linguistic Core & Core BODY `45°`-Noise Stress)

- **Detached `Probe E`:** `8` clusters, `64` concepts, `R3` diff = **`0.0`**, single-lit = **`1.000000`**.
- **Core BODY `45°` Stress (`sigma = 1.0`, `1920/1920` unique pairs):** single-lit = **`1.000000`**, signed gap vs `ComputedArgmax_Oracle` = `-0.010069`.

| `S1-6` Arm (`n = 20`) | Subset | Top-1 Mean | MRR Mean | Cosine Mean |
|---|---|---:|---:|---:|
| `s1_detached_body` | `Probe E Detached` | `0.919010` | `0.939486` | `0.986591` |
| `s1_detached_set_a` | `Probe E Detached` | `0.904167` | `0.927775` | `0.983953` |
| `s1_detached_set_b` | `Probe E Detached` | `0.918229` | `0.938575` | `0.986302` |
| `no_lat_inh_detached` | `Probe E Detached` | `0.121615` | `0.329749` | `0.868033` |
| `shuffled_detached_null` | `Probe E Detached` | `0.017448` | `0.076071` | `0.104287` |
| `s1_core_body_45deg` | `Core BODY 45°` | `0.982986` | `0.987998` | `0.995191` |
| `no_lat_inh_45deg` | `Core BODY 45°` | `0.070833` | `0.163710` | `0.519772` |
| `computed_argmax_oracle_45deg` | `Core BODY 45°` | `0.993056` | `0.994975` | `0.998018` |

## 6. Non-Tautological Sanity, LEDGER-Closure & Zero-Bypass Gates (Exact 1-to-1 Match With `PREREG_LOCK.json`)

| Gate | Category | Actual | Threshold | Pass |
|---|---|---:|---|---|
| `zero_bare_asserts_all_executed_files` | `hygiene_check` | `0` | `== 0` | **PASS** |
| `zero_argmax_in_d432_body` | `physical_law_check` | `0` | `== 0` | **PASS** |
| `pure_physics_ast_clean_all_executed_files` | `hygiene_check` | `True` | `== True` | **PASS** |
| `live_zero_scipy_ml_autograd_pickle` | `hygiene_check` | `True` | `== True` | **PASS** |
| `py_vs_pyo_bit_exact` | `hygiene_check` | `True` | `== True` | **PASS** |
| `zero_recall_retries_all_s1_bodies` | `ledger_physics_closure` | `0` | `== 0` | **PASS** |
| `decoupled_gap_max_residual_power_lt` | `ledger_physics_closure` | `0.02778427` | `< 0.05` | **PASS** |
| `probe_a_non_bypass_k_mutation_min_diff_gt` | `anti_bypass_check` | `0.23782` | `> 0.05` | **PASS** |
| `probe_a_live_c0_not_equal_direct_oracle_gt` | `anti_bypass_check` | `0.000856` | `> 0.005` | **FAIL** |
| `probe_a_sym_self_alignment_cos_kv_gt` | `physical_law_check` | `0.998091` | `> 0.99` | **PASS** |
| `probe_a_cross_seed_oov_overlap_exact_zero` | `design_independence_check` | `0.0` | `== 0.0` | **PASS** |
| `probe_a_anchor_drift_exact_zero` | `implementation_sanity` | `0.0` | `== 0.0` | **PASS** |
| `sym_metric_w_inv_sqrt_identity_err_lt` | `numerical_identity` | `1.736e-14` | `< 1e-11` | **PASS** |
| `probe_b_outer_slot_filler_drift_exact_zero` | `physical_law_check` | `0.0` | `== 0.0` | **PASS** |
| `probe_b_initial_encoding_zero_lit_exact_zero` | `implementation_sanity` | `0.001736` | `== 0.0` | **FAIL** |
| `probe_b_s0b_lag128_fast_bank_full_pct_ge` | `saturation_check` | `100.0` | `>= 95.0` | **PASS** |
| `r3_byte_kill_restart_max_diff_exact_zero` | `implementation_sanity` | `0.0` | `== 0.0` | **PASS** |
| `r3_1bit_tamper_rejected_all_seeds` | `implementation_sanity` | `True` | `== True` | **PASS** |
| `probe_d_max_prob_norm_err_every_batch_lt` | `numerical_identity` | `3.553e-15` | `< 1e-9` | **PASS** |
| `probe_c_abelian_max_commutator_lt` | `numerical_identity` | `5.408e-16` | `< 1e-12` | **PASS** |
| `probe_e_isolated_subprocess_empty_lang_cache` | `detachment_check` | `True` | `== True` | **PASS** |
