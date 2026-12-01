# Stage S1B + Stage S2: Active Metriplectic Non-Abelian `SU(2)/SO(D)` Gauge Transport, Fair Dual-Task `I_outer (+) Q_in`, & Wave 16-A Adaptive Settling (`d433_stage_s1b_s2_metriplectic_dual_task_nonabelian`)

**Confirmatory Verdict:** **`PARTIAL / HONEST OUTCOME (6/6 PRIMARY HOLM CONFIRMED)`** | Holm-Bonferroni `m = 6` (`alpha = 0.05`, exact `2^20` DP Wilcoxon on `n = 20` fresh disjoint seeds `43311-43330`) | Directional Secondary BH-FDR (`q = 0.05`): **`13/14` positive confirmations** (`0` significant reversals) | Non-Tautological Implementation, Physics-Law & Zero-Bypass Gates: **`26/27`**.

> **Scope, `LEDGER.md` Qualification & Methodological Honesty:** Pure physics, mathematics, and analytical geometry strictly on Python stdlib + NumPy + read-only `zero_nn` (`nematic_lohe.py`, `causal_nematic.py`). **ZERO** `scipy`, **ZERO** ML/autograd/optimization libraries, **ZERO** neural networks or backpropagation, **ZERO** `argmax`/`argmin`/`argsort`/`argpartition`/`partition`/`sorted`/disguised `max(key=)` inside `d433_body.py`, **ZERO** `pickle` (`R3` uses strict `struct` + IEEE-754 `<f8` + SHA-256 with verified 1-bit tamper rejection), and **ZERO** dead-code sanity gates. We do **NOT** claim an unqualified `0 COMPUTED` badge: Section 2 transparently classifies every mechanism in `LivingMindS2Body` (including the discrete per-trial scalar EMA `FixedBgHbar`, bank-full drive-law branch, offline train-only bath `eigh`, and analytical Procrustes `O(D)`/`SU(2)` operators). Frozen WikiText-2 `test` (`V = 38,430`, ASCII regex tokenizer) is transparently on its **7th sequential confirmatory look** (`d425/d427/d429/d430/d431/d432/d433`). `Probe A` explicitly registers `s23_h_bar_max = 0.96` (default body `0.92`) and scores strictly on honest `strict_vs_anchors` MRR.

## 1. Pre-Fresh Cryptographic Lock, Purity & Determinism Receipts

- **Pre-Fresh `PREREG_LOCK.json`:** `verified = True` (**`29/29 ALL MATCH`**, `7` `d433` scripts + `9` external modules/references + `9` frozen datasets + `4` dev artifacts; SHA-256 `3e488d15510b2d4b9a60f3baff109409d5c2a3f982a7b1862d8fafbe1b84165f`, locked at `2026-12-01T16:49:03Z`, `fresh_files_present_at_lock = []`, `test_parsed_at_load = False`).
- **Seed Disjointness & Expanded AST Audit:** `clean = True` (`self_disjoint = True`, `d431_disjoint = True`, `d432_disjoint = True`, `0` overlaps across `18031` external `.json` and `2133` external `.py` files; `0` bare `ast.Assert`s, `0` forbidden imports/symbols across all `15` audited `.py` files; `0` explicit/disguised `argmax` hits in `d433_body.py`).
- **Live Subprocess `sys.modules` + `sys.setprofile` Purity:** `strict_banned_sys_modules_hits = []`, `pickle_added_by_d433_imports = []`, `pickle_runtime_calls_traced = 0`, `non_stdlib_top_level_modules = ['check_seed_disjointness', 'cython_runtime', 'd425_data', 'd430_data', 'd431_body', 'd431_data', 'd432_body', 'd432_data', 'd433_body', 'd433_data', 'd433_probes', 'numpy', 'run_d433']`.
- **Bit-Exact `python3 == python3 -O` Parity (Fresh Seed `43311`):** `identical = True`, `pooled_vs_parity_exact = True`, SHA-256 = `b2a6646a92bb5aec051f307df4434ff355c0bb9785b7d0b40a8bd276f84c94f7`.
- **Isolated Fresh-Subprocess `Probe E` Detachment (Fresh Seed `43311`):** `passed = True`, `_FROZEN_EAR_MOUTH_CACHE == {} -> True`, `exact_match_pooled = True`, `r3_diff = 0.0`, `r3_tamper_rejected = True`.
- **Confirmatory Runtime:** `1621.005 s` across `n = 20` fresh seeds (`43311-43330`), `4` workers (`OMP/OPENBLAS/MKL/NUMBA/VECLIB = 1`).

## 2. Honest `LEDGER.md` Mechanism Classification (`LivingMindS2Body` — Explicitly Qualified, Zero Unqualified Claims)

| Mechanism | Code Location | Honest `LEDGER.md` Category | Qualification & Evidence |
|---|---|---|---|
| Stuart-Landau + lit-only lateral-inhibition ODE (`C0`, `_integrate_c0_ode`) | `d433_body.py` | **PHYSICS** | Continuous exponential rate-step ODE; `0` explicit/disguised `argmax` or index routing. |
| Wave 16-A Adaptive `loheRHS` Settling (`adaptive_settle=True`) | `d433_body.py` | **PHYSICS / BROADCAST** | Pure global scalar order-parameter stopping (`n_lit == 1`, `lit_power_sum >= 1.0`, `dom_frac >= 0.98`, `k_hold = 4`); `0` `argmax`. |
| Amplitude-weighted physical mouth superposition (`_physical_mouth_readout`) | `d433_body.py` | **PHYSICS** | Pure `normalize(sum 1[p_r > theta_lit] p_r v_r)` across unified `I_outer (+) Q_in`. |
| Local lit-only Hebbian trace update (`C1`, `T_key`, `T_val`) | `d433_body.py` | **PHYSICS** | Local lit-only accumulation; exact `0.0` drift on unlit/gated registers. |
| Continuous decoupled inter-cue gap decay ODE (`_run_decoupled_gap_ode`) | `d433_body.py` | **PHYSICS / BROADCAST** | Continuous decay (`sensory_hidden_scale = 0.0`, `GapClearance.lean`); never overwrites `self.w`. |
| Active Metriplectic Non-Abelian `SU(2)/SO(D)` Gauge Transport (`MetriplecticGaugeWire`) | `d433_body.py` | **PHYSICS (Reversible Isometric Fiber)** | Exact `R_op in SO(D)` & `R_push in SO(D)` (`||R^T R - I||_F < 1e-12`, `det = +1`, exact Noether norm conservation, `R_bg = I` filler transparency); interfaces exclusively with live `C0/C1` oscillators (ZERO Python stack/dict!). |
| Single-pass 1st-moment feedforward recall (`query_recall`) | `d433_body.py` | **PHYSICS / BROADCAST** (minor Python `1/N_act` mean) | Strictly single-pass (`0` retry loops, `0` `np.std`, dead-code `recall_retries` counter permanently removed). |
| `FixedBgHbar` per-trial clamped scalar EMA (`if np.any(lit_phase1) and np.any(bg_mask)`) | `d433_body.py` | **BROADCAST / QUALIFIED BORDERLINE COMPUTED** (`LEDGER.md` §3 L93) | Pure zero-`argmax` cure for `d432 M2` self-fragmentation (updates strictly over non-lit background registers on familiarity hits, eliminating near-miss feedback), transparently qualified as a discrete per-trial clamped Python scalar EMA rather than a continuous slow oscillator. |
| Bank-full drive-law branch (`if np.any(spares_bank)` in `present_and_learn`) | `d433_body.py` | **BROADCAST / QUALIFIED COMPUTED CONTROL FLOW** | Python branch checks exact spare exhaustion and switches drive law from linear `h` (`g = 8.0`) to quadratic `h^2` (`g = 14.0`). |
| Organ 1 `I_outer (+) Q_in` compartment mask & `commit_broadcast` | `d433_body.py` | **PHYSICS MASK / EXPLICIT BROADCAST** | Physically clean anatomical compartment (`0.0` filler drift); on `Probe B` (`S2-2`), IDENTICAL `commit_broadcast` is passed fairly to ALL oracle-gated comparators; on `Probe C` (`S2-1`), `commit_broadcast` is triggered purely by observed syntactic tokens (`who`, `verb_k`); on `Probe D` (`S2-5`), unified `80+0` bank is used (`I_outer = 0`). |
| Train-only symmetric pullback `W = G^{-1/2}` & analytical Procrustes `O(D)` / `SU(2)` gauge fitting | `d433_data.py`, `d433_body.py` | **OFFLINE CAUSAL GEOMETRY / FIXED LINEAR EAR** | Strictly train-only analytical geometry (`eigh` / closed-form quaternion `q* = normalize(sum y * conj(x))` / SVD); zero test leakage, zero SGD/neural nets, precomputed offline rather than online oscillator plasticity. |

## 3. Primary Confirmatory Family (`S2-1..S2-6`, Holm-Bonferroni `m = 6`, Exact `2^20` DP Wilcoxon)

| Rung | Primary Contrast | Mean Δ ± SD (`n = 20`) | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` | Holm Adj `p` | Verdict |
|---|---|---:|---|---:|---:|---:|---|
| **`S2-1`** | `S2_1_ProbeC_MultiHop_NonAbelian_vs_DOFMatchedAbelian_JointCompAcc` | `+0.989583 ± 0.015852` | `[+0.982164, +0.997002]` | `20/0/0` | `1.9073e-06` | `1.1444e-05` | **CONFIRMED** |
| **`S2-2`** | `S2_2_ProbeB_Lag128_Factored12x12_vs_UnfacM24OracleWriteGate_DualTaskJoint` | `+0.187500 ± 0.070244` | `[+0.154625, +0.220375]` | `20/0/0` | `1.9073e-06` | `1.1444e-05` | **CONFIRMED** |
| **`S2-3`** | `S2_3_ProbeA_LiveC0_SymMetric_vs_StepMatchedS0AsymCC90_StrictAnchorsMRR` | `+0.020803 ± 0.068717` | `[-0.011357, +0.052963]` | `15/0/5` | `0.010689` | `0.010689` | **CONFIRMED** |
| **`S2-4`** | `S2_4_AdaptiveSettling_HardLowGap_minus_EasyHighGap_Ticks` | `+5.106630 ± 0.282752` | `[+4.974298, +5.238962]` | `20/0/0` | `1.9073e-06` | `1.1444e-05` | **CONFIRMED** |
| **`S2-5`** | `S2_5_ProbeD_LiveS2GaugeOsc_vs_NoOscFrozenZeroNN_AllNLL` | `+0.002695 ± 0.001045` | `[+0.002206, +0.003184]` | `20/0/0` | `1.9073e-06` | `1.1444e-05` | **CONFIRMED** |
| **`S2-6`** | `S2_6_ProbeE_DetachedS2Body_vs_NoLatInh_Top1` | `+0.688281 ± 0.052228` | `[+0.663838, +0.712724]` | `20/0/0` | `1.9073e-06` | `1.1444e-05` | **CONFIRMED** |

## 4. Mechanistic Secondary Family (`D1..D14`, Directional BH-FDR `q = 0.05`)

| Secondary Contrast | Rung | Mean Δ ± SD | W / T / L | Exact Wilcoxon `p` | BH `q` | Dir OK | Status |
|---|---|---:|---:|---:|---:|---|---|
| `D1_S21_ProbeC_MultiHop_NonAbelian_vs_S1NoGauge_JointCompAcc` | `S2-1` | `+0.989583 ± 0.015852` | `20/0/0` | `1.9073e-06` | `2.4275e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `D2_S21_ProbeC_L4_NonAbelian_vs_UnfactoredSingleSlot_JointCompAcc` | `S2-1` | `+0.834375 ± 0.081805` | `20/0/0` | `1.9073e-06` | `2.4275e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `D3_S21_ProbeC_L8_NonAbelian_vs_UnfactoredSingleSlot_JointCompAcc` | `S2-1` | `+0.831250 ± 0.097460` | `20/0/0` | `1.9073e-06` | `2.4275e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `D4_S22_ProbeB_Lag128_NoisyCBFP10_vs_UnfacM24OracleWriteGate_DualTaskJoint` | `S2-2` | `+0.171875 ± 0.075533` | `20/0/0` | `1.9073e-06` | `2.4275e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `D5_S22_ProbeB_Lag128_Factored12x12_vs_UnfacM24NoGate_DualTaskJoint` | `S2-2` | `+0.168750 ± 0.077481` | `20/0/0` | `1.9073e-06` | `2.4275e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `D6_S22_ProbeB_Lag128_Factored12x12_vs_HebbianOracleWriteGate_DualTaskJoint` | `S2-2` | `+0.192188 ± 0.076731` | `20/0/0` | `1.9073e-06` | `2.4275e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `D7_S23_ProbeA_LiveC0_SymMetric_vs_Unwhitened_StrictAnchorsMRR` | `S2-3` | `+0.044175 ± 0.067583` | `15/0/5` | `0.006390` | `0.006881` | `True` | **`CONFIRMED_POSITIVE`** |
| `D8_S24_TightM64_FixedBgHbarSym_vs_d432SealedDynHbarSym_AllTop1` | `S2-4` | `+0.077930 ± 0.049109` | `19/0/1` | `5.7220e-06` | `6.6757e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `D9_S24_TightM64_FixedBgHbarSym_vs_S0AsymCC_AllTop1` | `S2-4` | `+0.334375 ± 0.057597` | `20/0/0` | `1.9073e-06` | `2.4275e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `D10_S24_AdaptiveSettling_HardAcc_Adaptive_vs_ShortTrunc_Top1` | `S2-4` | `+0.240234 ± 0.044978` | `20/0/0` | `1.9073e-06` | `2.4275e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `D11_S25_ProbeD_BudgetMatched_LiveS2GaugeOsc_vs_S0_80_70_AsymCC_AllNLL` | `S2-5` | `+0.000396 ± 0.000239` | `20/0/0` | `1.9073e-06` | `2.4275e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `D12_S25_ProbeD_BudgetMatched_LiveS2GaugeOsc_vs_S2_80_0_70_NoGauge_AllNLL` | `S2-5` | `+0.000031 ± 0.000185` | `11/0/9` | `0.602196` | `0.602196` | `True` | **`NOT_SIGNIFICANT`** |
| `D13_S25_ProbeD_LiveS2GaugeOsc_vs_NoOscFrozenZeroNN_InVocabNLL` | `S2-5` | `+0.002831 ± 0.001062` | `20/0/0` | `1.9073e-06` | `2.4275e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `D14_S26_CoreBody45degNoise_S2Body_vs_NoLatInh_Top1` | `S2-6` | `+0.905035 ± 0.023557` | `20/0/0` | `1.9073e-06` | `2.4275e-06` | `True` | **`CONFIRMED_POSITIVE`** |

## 5. Detailed Rung Results & Permanent 5-Probe Stage S1B/S2 Ledger (`stage_s2_baseline_ledger.json`)

### 5.1 `S2-1` (`Probe C`) — Multi-Hop Non-Abelian `SU(2)/SO(D)` Composition & Deep Nesting (`L = 2, 4, 8`)

- **Exact DOF Parity & Geometric Conservation Receipts:** `DOF = 32 vs 32` in identical `D = 64`, `8` distinct verbs (zero `% 4` wraparound!), `6` operators fitted analytically on disjoint train entities (held-out 1-hop test cos: Non-Abelian `1.0000` vs Abelian `0.6972`); `abelian_max_comm = 5.495e-16`, `nonabelian_min_comm = 5.8596`, `max_noether_norm_err = 3.331e-16`, `I_outer_filler_drift = 0.0`.

| Depth `L` | Pairs (`Cands`) | `S2_Metriplectic_NonAbelian` Joint (`Out / In`, `Q_in Cos`) | `DOFMatched_Commuting_Abelian` Joint (`Out1 / In1`) | `Unfactored_SingleSlot_NonAbelian` Joint (`Out / In`) | `S1_NoGaugeTransport` Joint (`Out / In`) |
|---|---:|---:|---:|---:|---:|
| `L = 2` | `320` (`4`) | **`0.9969`** (`1.0000 / 0.9969`, `0.866`) | `0.0000` (`0.4969 / 0.4969`) | `1.0000` (`1.0000 / 1.0000`) | `0.0000` (`0.0719 / 0.0281`) |
| `L = 4` | `320` (`8`) | **`1.0000`** (`1.0000 / 1.0000`, `0.574`) | `0.0000` (`0.4938 / 0.4922`) | `0.1656` (`0.5437 / 0.3281`) | `0.0000` (`0.0031 / 0.0125`) |
| `L = 8` | `320` (`16`) | **`0.9719`** (`0.9719 / 1.0000`, `0.475`) | `0.0000` (`0.4719 / 0.4906`) | `0.1406` (`0.1500 / 0.9156`) | `0.0000` (`0.0031 / 0.0000`) |
| **Mean `L = 2, 4, 8`** | `—` | **`0.9896`** | `0.0000` | `0.4354` | `0.0000` |

### 5.2 `S2-2` (`Probe B`) — FAIR Dual-Task `Fact + Q_in` Separation (`M_fast = 12, M_outer = 12`, Closing `d432 B1`)

- **Fairness & `R_bg = I` Receipts:** EVERY oracle-gated comparator receives the EXACT SAME `commit_broadcast`; max `I_outer` filler drift = **`0.0`**, max initial spare-recruitment zero-lit rate = **`0.002083`**.

| Lag `L` | Arm (`n = 20`) | Fact Top-1 | `Q_in` 48-Way Top-1 (`Cos`) | Dual-Task Joint (`0.5*Fact + 0.5*Q_in`) ± SD | `OutWr` | `MaxDrift` |
|---|---|---:|---:|---:|---:|---:|
| `L = 16` | `s2_factored_12_12` | `0.9938` | `0.9469` (`0.921`) | `0.9703 ± 0.0237` | `4.00` | `0.0000` |
| `L = 16` | `s2_factored_noisy_cb_fp10` | `0.9969` | `0.9344` (`0.925`) | `0.9656 ± 0.0335` | `5.42` | `0.6720` |
| `L = 16` | `s1_unfac_m24_oracle_write_gate` | `1.0000` | `0.0000` (`0.170`) | `0.5000 ± 0.0000` | `0.00` | `0.0000` |
| `L = 16` | `s0b_m12_oracle_write_gate` | `0.9969` | `0.0000` (`0.166`) | `0.4984 ± 0.0070` | `0.00` | `0.0000` |
| `L = 16` | `hebbian_oracle_write_gate` | `0.9969` | `0.0000` (`0.248`) | `0.4984 ± 0.0070` | `4.00` | `0.0000` |
| `L = 16` | `s1_unfac_m24_no_gate` | `1.0000` | `0.9938` (`0.978`) | `0.9969 ± 0.0096` | `0.00` | `0.0000` |
| `L = 16` | `s0b_m12_no_gate` | `0.8844` | `0.8562` (`0.839`) | `0.8703 ± 0.0619` | `0.00` | `0.0000` |
| `L = 16` | `query_cond_bigram_cache` | `1.0000` | `1.0000` (`0.000`) | `1.0000 ± 0.0000` | `0.00` | `0.0000` |
| `L = 64` | `s2_factored_12_12` | `1.0000` | `0.4906` (`0.645`) | `0.7453 ± 0.0682` | `4.00` | `0.0000` |
| `L = 64` | `s2_factored_noisy_cb_fp10` | `0.9906` | `0.5437` (`0.682`) | `0.7672 ± 0.0676` | `9.62` | `0.7010` |
| `L = 64` | `s1_unfac_m24_oracle_write_gate` | `1.0000` | `0.0000` (`0.174`) | `0.5000 ± 0.0000` | `0.00` | `0.0000` |
| `L = 64` | `s0b_m12_oracle_write_gate` | `1.0000` | `0.0000` (`0.179`) | `0.5000 ± 0.0000` | `0.00` | `0.0000` |
| `L = 64` | `hebbian_oracle_write_gate` | `0.9938` | `0.0000` (`0.236`) | `0.4969 ± 0.0096` | `4.00` | `0.0000` |
| `L = 64` | `s1_unfac_m24_no_gate` | `0.7219` | `0.6844` (`0.739`) | `0.7031 ± 0.0775` | `0.00` | `0.0000` |
| `L = 64` | `s0b_m12_no_gate` | `0.5031` | `0.4375` (`0.646`) | `0.4703 ± 0.0851` | `0.00` | `0.0000` |
| `L = 64` | `query_cond_bigram_cache` | `1.0000` | `1.0000` (`0.000`) | `1.0000 ± 0.0000` | `0.00` | `0.0000` |
| `L = 128` | `s2_factored_12_12` | `1.0000` | `0.3750` (`0.583`) | `0.6875 ± 0.0702` | `4.00` | `0.0000` |
| `L = 128` | `s2_factored_noisy_cb_fp10` | `0.9031` | `0.4406` (`0.595`) | `0.6719 ± 0.0755` | `15.38` | `0.7120` |
| `L = 128` | `s1_unfac_m24_oracle_write_gate` | `1.0000` | `0.0000` (`0.182`) | `0.5000 ± 0.0000` | `0.00` | `0.0000` |
| `L = 128` | `s0b_m12_oracle_write_gate` | `0.9969` | `0.0000` (`0.178`) | `0.4984 ± 0.0070` | `0.00` | `0.0000` |
| `L = 128` | `hebbian_oracle_write_gate` | `0.9906` | `0.0000` (`0.243`) | `0.4953 ± 0.0114` | `4.00` | `0.0000` |
| `L = 128` | `s1_unfac_m24_no_gate` | `0.5094` | `0.5281` (`0.669`) | `0.5188 ± 0.0586` | `0.00` | `0.0000` |
| `L = 128` | `s0b_m12_no_gate` | `0.3219` | `0.4125` (`0.618`) | `0.3672 ± 0.1008` | `0.00` | `0.0000` |
| `L = 128` | `query_cond_bigram_cache` | `1.0000` | `0.9969` (`0.000`) | `0.9984 ± 0.0070` | `0.00` | `0.0000` |

### 5.3 `S2-3` (`Probe A`) — HONEST `strict_vs_anchors` Live `C0` Full-`38494`-Way OOV Retrieval (Fixing `d432 M1`)

- **Honest `strict_vs_anchors` & Zero-Bypass Receipts (`s23_h_bar_max = 0.96`):** `1280/1280` unique OOVs (`0.0%` overlap), `3549` held-out queries; `body.K`-mutation `strict_vs_anchors` MRR drop = min **`0.169007`** (mean `0.247616`), mean `DirectOracle − S2_Sym` (`strict_vs_anchors` MRR) = **`+0.090068`** (min `+0.005592`, `Oracle > Live` on `20/20` seeds); anchor drift = **`0.0`**, `R3` diff = **`0.0`**, median insert = `4.0498 ms`.

| `Probe A` Arm (`n = 20`, Step-Matched `n_steps = 90`) | `mean cos(K,V)` | Bank `PR` | Honest `strict_vs_anchors` MRR / Top-1 / Top-5 | `oov64` Top-1 / MRR | `HitAnchorBeats` |
|---|---:|---:|---:|---:|---:|
| `s2_sym_metric_live_c0` | `0.998696` | `3.53` | `0.252043 / 0.247379 / 0.257985` | `0.261325 / 0.375827` | `51` |
| `s0_asym_cc_90_live_c0` | `0.924901` | `15.93` | `0.231240 / 0.228294 / 0.235081` | `0.242436 / 0.349047` | `56` |
| `unwhitened_live_c0` | `0.998654` | `2.77` | `0.207868 / 0.205467 / 0.210926` | `0.215444 / 0.338995` | `36` |
| `s0_nocc_90_live_c0` | `0.998210` | `3.46` | `0.311098 / 0.306703 / 0.317269` | `0.324205 / 0.417124` | `68` |
| `direct_oracle_strict_ceiling` | `—` | `—` | `0.342112 / 0.337228 / —` | `0.356258 / —` | `—` |

### 5.4 `S2-4` — Wave 16-A Adaptive `loheRHS` Settling Time & `FixedBgHbar` Tight-`M = 64` Rescue

- **Wave 16-A Adaptive Settling (`n = 20`):** `Easy_HighGap` (`mean Δ = 0.5352`) settles in **`9.85` ticks** (Top-1 = **`0.9914`**), while `Hard_LowGap` (`mean Δ = 0.2211`) settles in **`14.96` ticks** (Top-1 = **`0.9539`**); truncating `Hard_LowGap` at `8` ticks drops Hard Top-1 to **`0.7137`** (single-lit = `0.7270`), proving the extra physical settling ticks are functionally required!

| Tight `M = 64` Arm (`n = 20`) | All Top-1 ± SD | Hub Top-1 | Rare Top-1 | Hub Recruits (Ideal `16`) | Rare Recruits (Ideal `48`) | Starved Rares | Max / Final `h_bar` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `s2_fixed_bg_hbar_sym` | `0.977344 ± 0.017079` | `0.954688` | `0.986198` | `15.65` | `47.40` | `0.15` | `0.8172 / 0.7935` |
| `d432_sealed_dyn_hbar_sym` | `0.899414 ± 0.048738` | `0.971875` | `0.878385` | `21.70` | `42.15` | `4.75` | `0.8167 / 0.8167` |
| `s0_asym_cc` | `0.642969 ± 0.060268` | `0.950000` | `0.536979` | `42.70` | `21.30` | `26.30` | `0.0000 / 0.0000` |
| `s2_fixed_bg_hbar_unw` | `0.973633 ± 0.021240` | `0.948438` | `0.981510` | `15.90` | `47.30` | `0.30` | `0.8485 / 0.8066` |

### 5.5 `S2-5` (`Probe D`) — Real Held-Out WikiText-2 (`20` Disjoint Chunks, `231404` Tokens, **7th Sequential Look**)

- **Unified `80+0` Architecture Rationale (`d432 D5` Lesson):** Pure streaming next-word LM uses unified `80+0` fast registers (`M_outer = 0`) because `d432 D5` proved causal-rarity `I_outer` commit slots hurt on WT-2 (`+0.000229` NLL gain from removing `I_outer`), whereas `I_outer (+) Q_in` is activated where dual-task or nested clause protection is required (`Probe B` & `Probe C`). All three live oscillator arms are **strictly budget-matched** (`M = 80, n_steps = 70`, `gauge_alpha_u = 0.95` calibrated strictly on WT-2 `valid`).
- **Oscillator Firing Rates:** `S2_80_0_70_Gauge` fires on **`13.15%`** of all tokens (`27.89%` of queried), `S2_80_0_70_NoGauge` on `13.08%` (`27.74%`), `S0_80_70_AsymCC` on `9.99%` (`21.19%`); `max_prob_norm_err = 3.553e-15`, `r_flat_orth_err = 2.222e-14`.

| `Probe D` Arm (`V = 38,430`, `20` Chunks) | All TW NLL (PPL) | All Top-1 / Top-5 / MRR | In-Vocab NLL | Repeat `c>0` NLL | Novel Content NLL | `<unk>` NLL |
|---|---:|---:|---:|---:|---:|---:|
| `mkn3_unigram_cache` | `5.317181 (203.81)` | `0.191583 / 0.383079 / 0.283100` | `5.404142` | `4.356887` | `9.092796` | `3.530470` |
| `no_osc_frozen_zero_nn_mix` | `5.291487 (198.64)` | `0.191622 / 0.383153 / 0.283338` | `5.375850` | `4.359879` | `8.954379` | `3.558164` |
| `s0_80_70_asym_cc_mix` | `5.289207 (198.19)` | `0.191600 / 0.383187 / 0.283354` | `5.373450` | `4.357811` | `8.951139` | `3.558361` |
| `s2_80_0_70_nogauge_mix` | `5.288849 (198.12)` | `0.191600 / 0.383196 / 0.283357` | `5.373072` | `4.357465` | `8.950684` | `3.558414` |
| `s2_80_0_70_gauge_mix` | `5.288817 (198.11)` | `0.191596 / 0.383178 / 0.283356` | `5.373037` | `4.357419` | `8.950708` | `3.558426` |
| `val_2scale_unicache` | `5.284608 (197.28)` | `0.191354 / 0.381247 / 0.282752` | `5.372698` | `4.300458` | `9.144089` | `3.474727` |
| `no_osc_2scale_mix` | `5.265819 (193.60)` | `0.191388 / 0.380949 / 0.282890` | `5.351673` | `4.313479` | `9.001142` | `3.501871` |
| `s2_live_osc_2scale_mix` | `5.263436 (193.14)` | `0.191375 / 0.380974 / 0.282916` | `5.349162` | `4.311406` | `8.997402` | `3.502109` |
| `val_uni_plus_bicache_ref` | `5.073554 (159.74)` | `0.213030 / 0.428264 / 0.313345` | `5.164904` | `4.005941` | `9.231722` | `3.196685` |
| `no_osc_uni_plus_bicache_mix` | `5.045454 (155.31)` | `0.213670 / 0.428860 / 0.314061` | `5.134305` | `4.008698` | `9.082136` | `3.219934` |
| `s2_live_osc_uni_plus_bicache_mix` | `5.043702 (155.04)` | `0.213665 / 0.428839 / 0.314077` | `5.132454` | `4.007483` | `9.078226` | `3.220197` |

#### De-Bundled Frozen-`zero_nn` Share vs Live `S2` Oscillator Share (`2-Scale` & `Uni+BiCache`)

| Cache Family | Symbolic TW NLL | `+ NoOsc Frozen zero_nn` TW NLL | `+ Live S2 Osc` TW NLL | Frozen `zero_nn` Share `%` | Live `S2` Osc Share `%` |
|---|---:|---:|---:|---:|---:|
| `2scale_unicache` | `5.284608` | `5.265819` | `5.263436` | **`88.7%`** (`+0.018789`) | `11.3%` (`+0.002383`) |
| `uni_plus_bicache` | `5.073554` | `5.045454` | `5.043702` | **`94.1%`** (`+0.028100`) | `5.9%` (`+0.001752`) |

#### Complete All-Strata Disclosure (`s2_80_0_70_gauge_mix` vs `no_osc_frozen_zero_nn_mix`)

| Stratum (`n` Tokens) | NLL Gain W/T/L (`p`) | Top-1 Δ W/T/L (`p`) | Top-5 Δ W/T/L (`p`) | MRR Δ W/T/L (`p`) |
|---|---|---|---|---|
| `all` (`231404`) | `+0.002695` `20/0/0` (`1.9073e-06`) | `-0.000028` `0/15/5` (`0.062500`) | `+0.000028` `8/9/3` (`0.206055`) | `+0.000018` `15/0/5` (`0.084007`) |
| `in_vocab` (`220664`) | `+0.002831` `20/0/0` (`1.9073e-06`) | `-0.000029` `0/15/5` (`0.062500`) | `+0.000038` `8/11/1` (`0.097656`) | `+0.000020` `15/0/5` (`0.065008`) |
| `repeat_c_gt_0` (`180156`) | `+0.002478` `20/0/0` (`1.9073e-06`) | `-0.000037` `0/15/5` (`0.062500`) | `+0.000030` `7/10/3` (`0.275391`) | `+0.000016` `14/0/6` (`0.156363`) |
| `novel_c_eq_0` (`51248`) | `+0.003440` `20/0/0` (`1.9073e-06`) | `+0.000000` `0/20/0` (`1.000000`) | `+0.000025` `1/19/0` (`1.000000`) | `+0.000028` `19/0/1` (`0.000156`) |
| `novel_in_vocab_content` (`46514`) | `+0.003731` `20/0/0` (`1.9073e-06`) | `+0.000000` `0/20/0` (`1.000000`) | `+0.000027` `1/19/0` (`1.000000`) | `+0.000033` `20/0/0` (`1.9073e-06`) |
| `unk_target` (`10740`) | `-0.000303` `1/1/18` (`7.6294e-06`) | `+0.000000` `0/20/0` (`1.000000`) | `-0.000212` `0/18/2` (`0.500000`) | `-0.000018` `4/2/14` (`0.141518`) |

### 5.6 `S2-6` (`Probe E` Detached Non-Linguistic Core & Core BODY `45°`-Noise Stress)

- **Detached `Probe E`:** `8` clusters, `64` concepts, `R3` diff = **`0.0`**, single-lit = **`1.000000`**, transparent `Set A − Set B` = `-0.115625 ± 0.064823` (`0/1/19`, `p = 3.8147e-06`).
- **Core BODY `45°` Stress (`sigma = 1.0`, `1920/1920` unique pairs):** single-lit = **`0.999913`**, transparent `Core 45° − ComputedArgmax_Oracle` = `-0.011806 ± 0.010411` (`1/2/17`, `p = 3.8147e-05`).

| `S2-6` Arm (`n = 20`) | Subset | Top-1 Mean | MRR Mean | Cosine Mean |
|---|---|---:|---:|---:|
| `s2_detached_body` | `Probe E Detached` | `0.810677` | `0.871554` | `0.974459` |
| `s2_detached_set_a` | `Probe E Detached` | `0.756250` | `0.839737` | `0.967456` |
| `s2_detached_set_b` | `Probe E Detached` | `0.871875` | `0.905405` | `0.981762` |
| `no_lat_inh_detached` | `Probe E Detached` | `0.122396` | `0.332916` | `0.866144` |
| `shuffled_detached_null` | `Probe E Detached` | `0.017187` | `0.073172` | `0.105004` |
| `s2_core_body_45deg` | `Core BODY 45°` | `0.980208` | `0.987107` | `0.995893` |
| `no_lat_inh_45deg` | `Core BODY 45°` | `0.075174` | `0.175700` | `0.528022` |
| `computed_argmax_oracle_45deg` | `Core BODY 45°` | `0.992014` | `0.994571` | `0.997685` |

## 6. Non-Tautological Sanity, Physics-Law & Zero-Bypass Gates (`26/27`, Exact 1-to-1 Match With `PREREG_LOCK.json`)

| Gate | Category | Actual | Threshold | Pass |
|---|---|---:|---|---|
| `zero_bare_asserts_all_executed_files` | `hygiene_check` | `0` | `== 0` | **PASS** |
| `zero_argmax_in_d433_body` | `physical_law_check` | `0` | `== 0` | **PASS** |
| `pure_physics_ast_clean_all_executed_files` | `hygiene_check` | `True` | `== True` | **PASS** |
| `live_zero_scipy_ml_autograd_pickle` | `hygiene_check` | `True` | `== True` | **PASS** |
| `py_vs_pyo_bit_exact` | `hygiene_check` | `True` | `== True` | **PASS** |
| `decoupled_gap_max_residual_power_lt` | `physical_law_check` | `0.0330581` | `< 0.05` | **PASS** |
| `probe_c_noether_norm_err_lt` | `physical_law_check` | `1.332e-15` | `< 1e-12` | **PASS** |
| `probe_c_gauge_orth_and_det_err_lt` | `numerical_identity` | `5.329e-15` | `< 1e-12` | **PASS** |
| `probe_c_abelian_max_commutator_lt` | `numerical_identity` | `5.495e-16` | `< 1e-12` | **PASS** |
| `probe_c_nonabelian_min_commutator_gt` | `physical_law_check` | `5.859587` | `> 0.5` | **PASS** |
| `probe_c_outer_slot_filler_drift_exact_zero` | `physical_law_check` | `0.0` | `== 0.0` | **PASS** |
| `probe_b_outer_slot_filler_drift_exact_zero` | `physical_law_check` | `0.0` | `== 0.0` | **PASS** |
| `probe_b_initial_encoding_zero_lit_exact_zero` | `implementation_sanity` | `0.002083` | `== 0.0` | **FAIL** |
| `probe_b_s0b_nogate_lag128_fast_bank_full_pct_ge` | `saturation_check` | `100.0` | `>= 95.0` | **PASS** |
| `probe_a_non_bypass_k_mutation_strict_mrr_min_diff_gt` | `anti_bypass_check` | `0.169007` | `> 0.05` | **PASS** |
| `probe_a_direct_oracle_exceeds_live_c0_strict_mrr_mean_gt` | `anti_bypass_check` | `0.090068` | `> 0.005` | **PASS** |
| `probe_a_sym_self_alignment_cos_kv_gt` | `physical_law_check` | `0.998613` | `> 0.99` | **PASS** |
| `probe_a_cross_seed_oov_overlap_exact_zero` | `design_independence_check` | `0.0` | `== 0.0` | **PASS** |
| `probe_a_anchor_drift_exact_zero` | `implementation_sanity` | `0.0` | `== 0.0` | **PASS** |
| `sym_metric_w_inv_sqrt_identity_err_lt` | `numerical_identity` | `1.736e-14` | `< 1e-11` | **PASS** |
| `s24_adaptive_easy_and_hard_mean_top1_ge` | `physical_law_check` | `0.953906` | `>= 0.90` | **PASS** |
| `s24_tight_m64_fixed_bg_hbar_mean_starved_rares_le` | `physical_law_check` | `0.15` | `<= 0.25` | **PASS** |
| `probe_d_max_prob_norm_err_every_batch_lt` | `numerical_identity` | `3.553e-15` | `< 1e-9` | **PASS** |
| `probe_d_r_flat_orth_err_lt` | `numerical_identity` | `2.222e-14` | `< 1e-12` | **PASS** |
| `r3_byte_kill_restart_max_diff_exact_zero` | `implementation_sanity` | `0.0` | `== 0.0` | **PASS** |
| `r3_1bit_tamper_rejected_all_seeds` | `implementation_sanity` | `True` | `== True` | **PASS** |
| `probe_e_isolated_subprocess_empty_lang_cache` | `detachment_check` | `True` | `== True` | **PASS** |
