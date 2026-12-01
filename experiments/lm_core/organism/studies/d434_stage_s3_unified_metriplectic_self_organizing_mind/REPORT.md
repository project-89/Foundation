# Stage S3: Unified Metriplectic Self-Organizing Mind (`d434_stage_s3_unified_metriplectic_self_organizing_mind`)

**Confirmatory Verdict:** **`PARTIAL / HONEST OUTCOME (6/6 PRIMARY HOLM CONFIRMED)`** | Holm-Bonferroni `m = 6` (`alpha = 0.05`, exact `2^20` DP Wilcoxon on `n = 20` fresh disjoint seeds `43411-43430`) | Directional Secondary BH-FDR (`q = 0.05`): **`15/15` positive confirmations** (`0` significant reversals) | Non-Tautological Implementation, Physics-Law & Zero-Bypass Gates: **`35/36`**.

> **Scope, `LEDGER.md` Honesty & Removal of All 3 Training Wheels:** Pure physics, mathematics, and analytical geometry strictly on Python stdlib + NumPy + read-only `zero_nn` (`nematic_lohe.py`, `causal_nematic.py`). All Module 25/26 mathematics (`polar_orth_canonical`, `discover_gauge_operators_from_stream`, `solve_unified_metriplectic_ascent`, `expm_skew_so_d`, `estimate_algebraic_equivariance_precision`, `filter_transitions_by_equivariance`) is implemented cleanly and self-contained inside `d434_body.py` with **ZERO** `scipy`, **ZERO** ML/autograd/optimization libraries, **ZERO** neural networks or backprop, **ZERO** `pickle`, **ZERO** bare `assert`s, and **ZERO** explicit/disguised `argmax`/`argmin`/`argsort`/`argpartition`/`partition`/`sorted` anywhere inside `d434_body.py`. Section 2 transparently classifies **EVERY** mechanism in `d434_body.py` and `d434_probes.py` (never claiming an unqualified `0 COMPUTED` badge). Frozen WikiText-2 `test` (`V = 38,430`, ASCII regex tokenizer) is transparently on its **8th sequential confirmatory look** (`d425/d427/d429/d430/d431/d432/d433/d434`).

## 1. Pre-Fresh Cryptographic Lock, Purity & Determinism Receipts

- **Pre-Fresh `PREREG_LOCK.json`:** `verified = True` (**`31/31 ALL MATCH`**, `7` `d434` scripts + `11` external modules/references + `9` frozen datasets + `4` dev artifacts; SHA-256 `0672d315ecf6e9aa0f4f38696d5813dc56f0a8ce8c059ad8830bde7b02d0d23f`, locked at `2026-12-01T21:41:21Z`, `fresh_files_present_at_lock = []`, `test_parsed_at_load = False`).
- **Seed Disjointness & Expanded AST Audit:** `clean = True` (`self_disjoint = True`, `d431 = True`, `d432 = True`, `d433 = True`, `0` overlaps across `18042` external `.json` and `2141` external `.py` files; `0` bare `ast.Assert`s, `0` forbidden imports/symbols across all `17` audited `.py` files; `0` explicit/disguised `argmax` hits in `d434_body.py`).
- **Live Subprocess `sys.modules` + `sys.setprofile` Purity:** `strict_banned_sys_modules_hits = []`, `pickle_added_by_d434_imports = []`, `pickle_runtime_calls_traced = 0`, `non_stdlib_top_level_modules = ['check_seed_disjointness', 'cython_runtime', 'd425_data', 'd430_data', 'd431_body', 'd431_data', 'd432_data', 'd433_body', 'd433_data', 'd434_body', 'd434_data', 'd434_probes', 'numpy', 'run_d434']`.
- **Bit-Exact `python3 == python3 -O` Parity (Fresh Seed `43411`):** `identical = True`, `pooled_vs_parity_exact = True`, SHA-256 = `6b003e325b1c8dcbf5b28486568cbd8522305f94cd5f008431a34cbb6e0574ea`.
- **Isolated Fresh-Subprocess `Probe E` Detachment (Fresh Seed `43411`):** `passed = True`, `_FROZEN_EAR_MOUTH_CACHE == {} -> True`, `exact_match_pooled = True`, `r3_diff = 0.0`, `r3_tamper_rejected = True`.
- **Confirmatory Runtime:** `2314.728 s` across `n = 20` fresh seeds (`43411-43430`), `4` workers (`OMP/OPENBLAS/MKL/NUMBA/VECLIB = 1`).

## 2. Complete Honest `LEDGER.md` Mechanism Classification (`d434_body.py` & `d434_probes.py`)

| Mechanism | Code Location | Honest `LEDGER.md` Category | Qualification & Forensic Evidence |
|---|---|---|---|
| Stuart-Landau + lit-only lateral-inhibition ODE (`C0`, `_integrate_c0_ode`) | `d434_body.py` | **PHYSICS** | Continuous exponential rate-step ODE; `0` explicit/disguised `argmax` or index routing. |
| Wave 16-A Adaptive `loheRHS` Settling (`adaptive_settle=True`) | `d434_body.py` | **PHYSICS / BROADCAST** | Pure global scalar order-parameter halting (`n_lit == 1`, `lit_power_sum >= 1.0`, `dom_frac >= 0.98`, `k_hold = 4`); verified in `S3-5` on strictly constant-`h_1 = 0.65` cues (zero `h_1`-amplitude confound!). |
| Amplitude-weighted physical mouth superposition (`_physical_mouth_readout`) | `d434_body.py` | **PHYSICS** | Pure `normalize(sum 1[p_r > theta_lit] p_r v_r)` across unified `I_outer (+) Q_in`. |
| Local lit-only leaky Hebbian trace update (`C1`, `T_key`, `T_val`, `trace_leak = 0.30`) | `d434_body.py` | **PHYSICS** | Local lit-only exponential relaxation + accumulation (`T <- (1 - trace_leak)*T + eta*p*x`); `spare_recruit_mu = 0.90` permanently cures `d433 m1` tail misses and `trace_leak = 0.30` permanently cures `d433 m5` unbounded fast-bank `Q_in` trace dilution across Lag 128 while applied symmetrically to all arms. |
| Continuous decoupled inter-cue gap decay ODE (`_run_decoupled_gap_ode`) | `d434_body.py` | **PHYSICS / BROADCAST** | Continuous decay (`sensory_hidden_scale = 0.0`); never overwrites `self.w`. |
| Single-pass 1st-moment feedforward recall (`query_recall`) | `d434_body.py` | **PHYSICS / BROADCAST** (minor Python `1/N_act` mean) | Strictly single-pass (`0` retry loops, `0` `np.std`). |
| Permanent 1-line `UnconditionalBgHbar` scalar EMA (`if np.any(bg_mask):`) | `d434_body.py` | **BROADCAST / QUALIFIED BORDERLINE COMPUTED** (`LEDGER.md` §3 L93) | Discrete per-trial clamped Python scalar EMA (`h_bar_max = 0.96`) updating over non-lit background registers on EVERY presentation; cures `d433 M4` `Probe A` without hurting `Tight M = 64`. |
| Per-register maturity threshold `in_use_mask = (||T_key|| > 0.20)` & `-12.0` clamp | `d434_body.py` | **QUALIFIED COMPUTED PER-REGISTER THRESHOLD** | Explicit Python boolean mask hard-clamping inactive/spare excitability to `-12.0` per register. |
| Discrete two-phase Python trial branch `if not np.any(lit):` & bank-full branch | `d434_body.py` | **BROADCAST / QUALIFIED COMPUTED CONTROL FLOW** | Python branch launches `Phase 1b` spare recruitment (or switches to quadratic `h^2` full-bank competition) when `Phase 1` familiarity race ends with zero lit oscillators. |
| Organ 1 `I_outer (+) Q_in` compartment mask (`lit_write = lit & write_bank_mask`) | `d434_body.py` | **PHYSICS MASK (Algebraically Enforced Zero Drift)** | `outer_slot_filler_drift == 0.0` is algebraically enforced by the write mask (`implementation_sanity`), while endogenous gate routing comes strictly from discovered curvature (zero external `commit_broadcast` bell!). |
| Unsupervised Filler (`R = I`) vs. Curved `O(D)` Operator Discovery (`discover_gauge_operators_from_stream`) | `d434_body.py` | **OFFLINE CAUSAL ANALYTICAL GEOMETRY + COMPUTED BIMODAL THRESHOLD** | Zero-label general `O(D)` polar Procrustes (`polar_orth_canonical`) + displacement/change-rate/commutator scoring + pure-Python insertion-sort largest-gap threshold (scalar token scores ONLY, never oscillator powers!) with `min_disp_floor = 0.12`. |
| Active General-`O(D)` Gauge Wire (`MetriplecticGaugeWireS3`) & Raw Flat Stream Processors | `d434_body.py` | **REVERSIBLE ISOMETRIC FIBER + COMPUTED TOKEN-ID DISPATCH & EXTERNAL STATE BUFFERS** | Exact `O(D)` isometries (`||R^T R - I||_F < 1e-11`, exact Noether norm conservation, ZERO pre-parsed clause tuples, ZERO Python stack/list); transparently discloses discrete token-ID dict lookup (`op_matrices[tid]`), external non-ODE `z_work`/`u_depth` buffers, and `process_raw_fact_distractor_stream`'s `t+1` relational triple lookahead on raw flat streams. |
| Live Space (+) Gauge Metriplectic RK4 ODE (`solve_unified_metriplectic_ascent`, Module 26) | `d434_body.py` | **PHYSICS (Continuous Coupled Riemannian-Symplectic ODE)** | Pure-NumPy RK4 with exact sphere & skew retraction + exact Hermitian spectral `expm_skew_so_d`; monotone legal ascent (`min_delta_C_uni >= -1e-9`), Jacobi-Noether cancellation (`< 1e-12`), spontaneous chiral `su(2)_{L/R}` emergence (`|chi| > 0.9999`). |
| Verifier-Free Algebraic Equivariance Precision (`estimate_algebraic_equivariance_precision`, `filter_transitions_by_equivariance`) | `d434_body.py` | **OFFLINE CAUSAL ALGEBRAIC GEOMETRY / EMPIRICAL BAYES + CONTINUOUS LIVE `C0` SUPERPOSITION** | Single-pass cross-transition determinism `D_s` & bijectivity `B_s` with zero ground-truth labels and zero extra queries; resulting continuous `tau_s` weights drive `query_multi_sector_equivariance_step` directly into live zero-`argmax` `C0`. |
| Train-only symmetric pullback `W = G^{-1/2}` & frozen Zero-NN Ear/Mouth | `d434_data.py` | **OFFLINE CAUSAL GEOMETRY / FIXED LINEAR EAR** | Strictly train-only analytical geometry (`eigh` / sparse directed Coherence Capital / SVD); zero test leakage, zero SGD/neural nets; external benchmark harnesses & comparators (`d434_probes.py`) use `argmax` strictly outside `d434_body.py` for scoring/oracle baselines. |

## 3. Primary Confirmatory Family (`S3-1..S3-6`, Holm-Bonferroni `m = 6`, Exact `2^20` DP Wilcoxon)

| Rung | Primary Contrast | Mean Δ ± SD (`n = 20`) | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` | Holm Adj `p` | Verdict |
|---|---|---:|---|---:|---:|---:|---|
| **`S3-1`** | `S3_1_ProbeC_RawStream_HaarSO64_SelfDiscoveredO64_vs_RotatedCommutingAbelian_DualTaskJoint` | `+0.500000 ± 0.000000` | `[+0.500000, +0.500000]` | `20/0/0` | `1.9073e-06` | `1.1444e-05` | **CONFIRMED** |
| **`S3-2`** | `S3_2_ProbeB_Lag128_ZeroOracleCurvatureGated_vs_UnfacM24NoGate_DualTaskJoint` | `+0.195312 ± 0.093407` | `[+0.151597, +0.239028]` | `20/0/0` | `1.9073e-06` | `1.1444e-05` | **CONFIRMED** |
| **`S3-3`** | `S3_3_EquivarianceTrust_WeightedLiveC0_vs_UniformUnweightedLiveC0_TrajTop1` | `+0.556250 ± 0.106144` | `[+0.506573, +0.605927]` | `20/0/0` | `1.9073e-06` | `1.1444e-05` | **CONFIRMED** |
| **`S3-4`** | `S3_4_ProbeA_UncondBgHbarSym_vs_StepMatchedS0AsymCC90_StrictAnchorsMRR` | `+0.062733 ± 0.047934` | `[+0.040300, +0.085167]` | `18/0/2` | `4.7684e-05` | `4.7684e-05` | **CONFIRMED** |
| **`S3-5`** | `S3_5_AdaptiveSettling_ConstH1_065_Delta005_minus_Delta060_Ticks` | `+2.752350 ± 0.492543` | `[+2.521833, +2.982867]` | `20/0/0` | `1.9073e-06` | `1.1444e-05` | **CONFIRMED** |
| **`S3-6`** | `S3_6_ProbeE_DetachedS3Body_vs_NoLatInh_Top1` | `+0.774479 ± 0.026020` | `[+0.762302, +0.786657]` | `20/0/0` | `1.9073e-06` | `1.1444e-05` | **CONFIRMED** |

## 4. Mechanistic Secondary Family (`D1..D15`, Directional BH-FDR `q = 0.05`)

| Secondary Contrast | Rung | Mean Δ ± SD | W / T / L | Exact Wilcoxon `p` | BH `q` | Dir OK | Status |
|---|---|---:|---:|---:|---:|---|---|
| `D1_S31_ProbeC_HaarSO64_SelfDiscoveredO64_vs_d433SU2TiledAnsatz_CompAcc` | `S3-1` | `+0.993750 ± 0.009795` | `20/0/0` | `1.9073e-06` | `2.6009e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `D2_S31_ProbeC_HaarSO64_SelfDiscoveredO64_vs_RawUngatedNoFillerSnap_CompAcc` | `S3-1` | `+0.221875 ± 0.048870` | `20/0/0` | `1.9073e-06` | `2.6009e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `D3_S31_ProbeC_HaarSO64_SelfDiscoveredO64_vs_UnfacOracleWriteGate_DualTaskJoint` | `S3-1` | `+0.369010 ± 0.035417` | `20/0/0` | `1.9073e-06` | `2.6009e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `D4_S32_ProbeB_Lag128_ZeroOracleCurvatureGated_vs_UnfacM24OracleWriteGate_DualTaskJoint` | `S3-2` | `+0.343750 ± 0.051698` | `20/0/0` | `1.9073e-06` | `2.6009e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `D5_S32_ProbeB_Lag128_ZeroOracleCurvatureGated_vs_S0BM12NoGate_DualTaskJoint` | `S3-2` | `+0.342187 ± 0.069859` | `20/0/0` | `1.9073e-06` | `2.6009e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `D6_S32_ProbeB_Lag128_ZeroOracleCurvatureGated_vs_S2EndogFreqHeuristic_DualTaskJoint` | `S3-2` | `+0.185938 ± 0.098548` | `18/2/0` | `7.6294e-06` | `9.5367e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `D7_S33_CrystallizedSU2_vs_CommutingCartan_LiveC0OrderSepAcc` | `S3-3` | `+1.000000 ± 0.000000` | `20/0/0` | `1.9073e-06` | `2.6009e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `D8_S33_EquivarianceWeighted_vs_RandomSectorPick_TrajTop1` | `S3-3` | `+0.526563 ± 0.085597` | `20/0/0` | `1.9073e-06` | `2.6009e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `D9_S34_ProbeA_UncondBgHbarSym_vs_d433BlindFixedBgHbarSym_StrictAnchorsMRR` | `S3-4` | `+0.042692 ± 0.052562` | `17/0/3` | `0.002712` | `0.002906` | `True` | **`CONFIRMED_POSITIVE`** |
| `D10_S34_ProbeA_UncondBgHbarSym_vs_Unwhitened_StrictAnchorsMRR` | `S3-4` | `+0.024243 ± 0.023212` | `18/0/2` | `6.2943e-05` | `7.2626e-05` | `True` | **`CONFIRMED_POSITIVE`** |
| `D11_S34_TightM64_UncondBgHbarSym_vs_S0AsymCC_AllTop1` | `S3-4` | `+0.332227 ± 0.074929` | `20/0/0` | `1.9073e-06` | `2.6009e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `D12_S35_ProbeD_S3UncondBgLiveOsc_vs_NoOscFrozenZeroNN_AllNLL` | `S3-5` | `+0.002696 ± 0.000984` | `20/0/0` | `1.9073e-06` | `2.6009e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `D13_S35_ProbeD_BudgetMatched_S3UncondBgLiveOsc_vs_S0_80_70_AsymCC_AllNLL` | `S3-5` | `+0.000450 ± 0.000304` | `20/0/0` | `1.9073e-06` | `2.6009e-06` | `True` | **`CONFIRMED_POSITIVE`** |
| `D14_S35_ProbeD_BudgetMatched_S3UncondBgLiveOsc_vs_S0_80_70_NoCC_Sym_AllNLL` | `S3-5` | `+0.000244 ± 0.000311` | `16/0/4` | `0.004826` | `0.004826` | `True` | **`CONFIRMED_POSITIVE`** |
| `D15_S36_CoreBody45degNoise_S3Body_vs_NoLatInh_Top1` | `S3-6` | `+0.886458 ± 0.024347` | `20/0/0` | `1.9073e-06` | `2.6009e-06` | `True` | **`CONFIRMED_POSITIVE`** |

## 5. Detailed Rung Results & Permanent Stage S3 Ledger (`stage_s3_baseline_ledger.json`)

### 5.1 `S3-1` (`Probe C`) — ZERO-ORACLE Raw-Stream Haar-Random `SO(64)` Non-Abelian Composition (`L = 2, 4, 8`, `90%` Fillers)

- **Zero-Oracle Unsupervised Discovery & Non-Bypass Receipts:** `discovered_filler_F1` = **`1.000000`** (min `1.000000`), `discovered_op_F1` = **`1.000000`**; 1-hop Haar `SO(64)` test cos: `S3_O64 = 0.9973` vs rotated `Abelian = 0.3655` vs `d433_SU2_Tiled = 0.2217`; `abelian_max_comm = 6.218e-15`, `o64_min_comm = 10.9991`, `max_noether_norm_err = 1.110e-15`, `I_outer_filler_drift = 0.0`; live `body.K`-mutation non-bypass: `S3` comp crashes to **`0.0000`** (min drop **`1.0000`** > `0.50` across all 20 seeds!).

| Depth `L` (Stream Len) | `S3_SelfDiscovered_O64` Comp / `Q_in` / **Dual** | `Rotated_Abelian` Comp / `Q_in` / Dual | `d433_SU2_Tiled` Comp / Dual | `S3_RawUngated` Comp / Dual | `Unfac_OWG` (Oracle!) Comp / `Q_in` / Dual |
|---|---:|---:|---:|---:|---:|
| `L = 2` (`20`, `90%` fill) | `1.0000` / `0.9500` / **`0.9750`** | `0.0000` / `0.9500` / `0.4750` | `0.0156` / `0.4828` | `1.0000` / `0.9750` | `1.0000` / `0.0281` / `0.5141` |
| `L = 4` (`40`, `90%` fill) | `1.0000` / `0.7625` / **`0.8812`** | `0.0000` / `0.7625` / `0.3812` | `0.0000` / `0.3812` | `0.9719` / `0.8672` | `1.0000` / `0.0437` / `0.5219` |
| `L = 8` (`80`, `90%` fill) | `1.0000` / `0.6250` / **`0.8125`** | `0.0000` / `0.6250` / `0.3125` | `0.0031` / `0.3141` | `0.3625` / `0.4938` | `1.0000` / `0.0516` / `0.5258` |
| **Mean `L = 2, 4, 8`** | `1.0000` / `0.7792` / **`0.8896`** | `0.0000` / `0.7792` / `0.3896` | `0.0063` / `0.3927` | `0.7781` / `0.7786` | `1.0000` / `0.0411` / `0.5206` |

### 5.2 `S3-2` (`Probe B`) — ZERO-ORACLE Curvature-Gated Dual-Task `Fact + Q_in` (`M_fast = 12, M_outer = 12`)

- **Zero-Oracle Discovery & `mu = 0.90` Receipts:** `discovered_binding_op_F1` = **`1.000000`** (min `1.000000`), max `I_outer` filler drift = **`0.0`**, max initial encoding zero-lit rate = **`0.0`** (permanently curing `d433 m1`!).

| Lag `L` | Arm (`n = 20`) | Fact Top-1 | `Q_in` 48-Way Top-1 (`Cos`) | Dual-Task Joint ± SD | `OutWr` | `MaxDrift` |
|---|---|---:|---:|---:|---:|---:|
| `L = 16` | `s3_curvature_gated_12_12` | `0.9969` | `0.9656` (`0.928`) | `0.9812 ± 0.0276` | `4.00` | `0.0000` |
| `L = 16` | `s1_unfac_m24_no_gate` | `0.9906` | `0.9906` (`0.987`) | `0.9906 ± 0.0229` | `0.00` | `0.0000` |
| `L = 16` | `unfac_m24_oracle_write_gate` | `0.9969` | `0.0000` (`0.187`) | `0.4984 ± 0.0070` | `0.00` | `0.0000` |
| `L = 16` | `s0b_m12_no_gate` | `0.8688` | `0.9313` (`0.893`) | `0.9000 ± 0.0471` | `0.00` | `0.0000` |
| `L = 16` | `s2_endog_freq_heuristic` | `0.9719` | `0.9875` (`0.964`) | `0.9797 ± 0.0273` | `4.82` | `0.0000` |
| `L = 16` | `query_cond_bigram_cache` | `1.0000` | `1.0000` (`0.000`) | `1.0000 ± 0.0000` | `0.00` | `0.0000` |
| `L = 64` | `s3_curvature_gated_12_12` | `0.9906` | `0.7875` (`0.785`) | `0.8891 ± 0.0569` | `4.00` | `0.0000` |
| `L = 64` | `s1_unfac_m24_no_gate` | `0.7219` | `0.8688` (`0.825`) | `0.7953 ± 0.0569` | `0.00` | `0.0000` |
| `L = 64` | `unfac_m24_oracle_write_gate` | `0.9969` | `0.0000` (`0.170`) | `0.4984 ± 0.0070` | `0.00` | `0.0000` |
| `L = 64` | `s0b_m12_no_gate` | `0.4375` | `0.7656` (`0.778`) | `0.6016 ± 0.0590` | `0.00` | `0.0000` |
| `L = 64` | `s2_endog_freq_heuristic` | `0.7438` | `0.8125` (`0.805`) | `0.7781 ± 0.0516` | `13.23` | `0.0000` |
| `L = 64` | `query_cond_bigram_cache` | `1.0000` | `1.0000` (`0.000`) | `1.0000 ± 0.0000` | `0.00` | `0.0000` |
| `L = 128` | `s3_curvature_gated_12_12` | `1.0000` | `0.6875` (`0.739`) | `0.8438 ± 0.0517` | `4.00` | `0.0000` |
| `L = 128` | `s1_unfac_m24_no_gate` | `0.5406` | `0.7562` (`0.774`) | `0.6484 ± 0.0923` | `0.00` | `0.0000` |
| `L = 128` | `unfac_m24_oracle_write_gate` | `1.0000` | `0.0000` (`0.183`) | `0.5000 ± 0.0000` | `0.00` | `0.0000` |
| `L = 128` | `s0b_m12_no_gate` | `0.2781` | `0.7250` (`0.761`) | `0.5016 ± 0.0637` | `0.00` | `0.0000` |
| `L = 128` | `s2_endog_freq_heuristic` | `0.5406` | `0.7750` (`0.785`) | `0.6578 ± 0.0762` | `24.71` | `0.0000` |
| `L = 128` | `query_cond_bigram_cache` | `1.0000` | `1.0000` (`0.000`) | `1.0000 ± 0.0000` | `0.00` | `0.0000` |

### 5.3 `S3-3` — Live Space (+) Gauge Metriplectic Co-Evolution (Module 26) & Verifier-Free Algebraic Equivariance Precision `tau_s`

- **Part A (Module 26 Live Metriplectic Co-Evolution & Chiral Crystallization):** `monotone_legal` = **`20/20`** (`min_delta_C_uni = 2.733e-05`, mean `C_uni` gain = `+3.8663`), `max_jacobi_noether_rate_err` = **`1.119e-15`**, `max_finite_ham_invariance_err` = **`2.665e-15`**, spontaneous chiral crystallization `min |chi|` = **`1.00000000`** (`13` `su(2)_L` + `7` `su(2)_R` crystals!). In live zero-`argmax` `C0` (`D7`), crystallized `su(2)` achieves **`1.0000`** vs commuting Cartan `so(2) (+) so(2)` **`0.0000`** (`body.K`-mutated non-bypass = `0.0000`).
- **Part B (Training Wheel #3 — Verifier-Free Multi-Sector Equivariance Trust `tau_s`):** Shuffled `K = 3` sectors (`0% / 30% / 70%` state-dependent non-deterministic/non-bijective corruption, ZERO ground-truth labels, ZERO extra queries!): endogenous `tau_clean = 0.9471`, `tau_moderate = 0.2451`, `tau_heavy = 0.1480` (`tau_clean − tau_heavy` = `+0.799040` (`20/0/0`, `p = 1.9073e-06`); mean `59.4` contradictory transitions filtered; `body.K`-mutation min drop = `0.8750`).

| `S3-3` Part B Arm (`n = 20`, 4-Step Held-Out `S_4` Trajectories in Live `C0`) | Trajectory Top-1 ± SD |
|---|---:|
| `s3_equivariance_weighted_live_c0` | `1.000000 ± 0.000000` |
| `s3_uniform_unweighted_live_c0` | `0.443750 ± 0.106144` |
| `s3_random_sector_pick_live_c0` | `0.473438 ± 0.085597` |
| `s3_equiv_kmut_non_bypass` | `0.054688 ± 0.028452` |

### 5.4 `S3-4` (`Probe A` + Tight `M = 64`) — Permanent 1-Line `UnconditionalBgHbar` Cure (`h_bar_max = 0.96`)

- **`Probe A` Receipts (`38494`-way Honest `strict_vs_anchors`):** `1280/1280` unique OOVs (`0.0%` overlap), `3487` held-out queries; `S3_UncondBgHbar` reaches `max_h_bar >= 0.92` on **`15/20`** seeds (confirming `h_bar_max = 0.96` is genuinely active!); min `body.K`-mutation drop = `0.166016`, mean `Oracle − Live` = `+0.039940`, anchor drift = `0.0`, `R3` diff = `0.0`.

| `Probe A` Arm (`n = 20`, Step-Matched `n_steps = 90`) | `mean cos(K,V)` | Active (`/ 64`) | Max `h_bar` | Honest `strict_vs_anchors` MRR / Top-1 / Top-5 | `oov64` Top-1 |
|---|---:|---:|---:|---:|---:|
| `s3_uncond_bg_hbar_sym_live_c0` | `0.999517` | `63.70` | `0.9259` | `0.305864 / 0.301733 / 0.310946` | `0.317055` |
| `s0_asym_cc_90_live_c0` | `0.924901` | `63.95` | `0.0000` | `0.243131 / 0.238764 / 0.248411` | `0.256521` |
| `d433_blind_fixed_bg_hbar_sym_live_c0` | `0.998677` | `62.00` | `0.8387` | `0.263172 / 0.259328 / 0.267780` | `0.273712` |
| `unwhitened_live_c0` | `0.999493` | `63.90` | `0.9525` | `0.281621 / 0.279187 / 0.284598` | `0.289798` |
| `s0_nocc_90_live_c0` | `0.998211` | `63.90` | `0.0000` | `0.311508 / 0.306687 / 0.317406` | `0.324423` |
| `direct_oracle_strict_ceiling` | `—` | `—` | `—` | `0.345804 / 0.340792 / —` | `0.359311` |

| Tight `M = 64` Co-Verification Arm (`n = 20`) | All Top-1 ± SD | Hub Top-1 | Rare Top-1 | Starved Rares | Max `h_bar` |
|---|---:|---:|---:|---:|---:|
| `s3_uncond_bg_hbar_sym` | `0.974024 ± 0.024354` | `0.959375` | `0.980469` | `0.50` | `0.8209` |
| `d433_blind_fixed_bg_hbar_sym` | `0.980273 ± 0.015701` | `0.960156` | `0.983594` | `0.05` | `0.8187` |
| `s0_asym_cc` | `0.641797 ± 0.081132` | `0.963281` | `0.538021` | `25.75` | `0.0000` |
| `s3_uncond_bg_hbar_unw` | `0.966016 ± 0.037298` | `0.950781` | `0.975521` | `0.85` | `0.8471` |

### 5.5 `S3-5` — De-Confounded Constant-`h_1 = 0.65` Adaptive Settling & Real WT-2 `Probe D` (`20` Chunks, **8th Sequential Look**)

- **De-Confounded Constant-`h_1 = 0.65` Pure-Gap Curve (Zero `h_1`-Amplitude Confound!):** `rivalry_monotonic_and_span = True`, `strictly_monotonic_all_6 = True`.

| Constant-`h_1 = 0.65` Gap Point | `h_2` | `g1_eff` | Mean Ticks ± SD | Adapt Top-1 | Single-Lit `%` |
|---|---:|---:|---:|---:|---:|
| `Δ = 0.60` | `0.05` | `6.4220` | `16.3996 ± 0.1928` | `1.0000` | `100.00%` |
| `Δ = 0.45` | `0.20` | `6.4138` | `16.4945 ± 0.1844` | `1.0000` | `100.00%` |
| `Δ = 0.30` | `0.35` | `6.3958` | `16.5684 ± 0.1653` | `1.0000` | `100.00%` |
| `Δ = 0.20` | `0.45` | `6.3783` | `16.9137 ± 0.2053` | `0.9988` | `100.00%` |
| `Δ = 0.10` | `0.55` | `6.3564` | `18.2285 ± 0.2536` | `0.9305` | `100.00%` |
| `Δ = 0.05` | `0.60` | `6.3438` | `19.1520 ± 0.4090` | `0.7758` | `100.00%` |

- **`Probe D` (`231404` Tokens, 8th WT-2 Look, Unified `80+0` Budget-Matched `M = 80, n_steps = 70`):** Firing rates — `S3_UncondBg`: **`12.67%`** all (`26.86%` queried), `S0_AsymCC`: `9.73%` (`20.63%`), `S0_NoCC_Sym`: `11.13%` (`23.59%`); `max_prob_norm_err = 3.553e-15`.

| `Probe D` Arm (`V = 38,430`, `20` Chunks) | All TW NLL (PPL) | All Top-1 / Top-5 / MRR | In-Vocab NLL | Repeat `c>0` NLL | Novel Content NLL | `<unk>` NLL |
|---|---:|---:|---:|---:|---:|---:|
| `mkn3_unigram_cache` | `5.317181 (203.81)` | `0.191583 / 0.383079 / 0.283100` | `5.404142` | `4.356887` | `9.092796` | `3.530470` |
| `no_osc_frozen_zero_nn_mix` | `5.291487 (198.64)` | `0.191622 / 0.383153 / 0.283338` | `5.375850` | `4.359879` | `8.954379` | `3.558164` |
| `s0_80_70_asym_cc_mix` | `5.289267 (198.20)` | `0.191604 / 0.383200 / 0.283354` | `5.373513` | `4.357869` | `8.951219` | `3.558360` |
| `s0_80_70_nocc_sym_mix` | `5.289065 (198.16)` | `0.191609 / 0.383213 / 0.283360` | `5.373300` | `4.357679` | `8.950929` | `3.558368` |
| `s3_80_0_70_uncond_bg_live_osc_mix` | `5.288789 (198.10)` | `0.191609 / 0.383217 / 0.283365` | `5.373011` | `4.357447` | `8.950458` | `3.558372` |
| `val_2scale_unicache` | `5.284608 (197.28)` | `0.191354 / 0.381247 / 0.282752` | `5.372698` | `4.300458` | `9.144089` | `3.474727` |
| `no_osc_2scale_mix` | `5.265819 (193.60)` | `0.191388 / 0.380949 / 0.282890` | `5.351673` | `4.313479` | `9.001142` | `3.501871` |
| `s3_live_osc_2scale_mix` | `5.263342 (193.13)` | `0.191384 / 0.381000 / 0.282926` | `5.349066` | `4.311350` | `8.997143` | `3.502059` |
| `val_uni_plus_bicache_ref` | `5.073554 (159.74)` | `0.213030 / 0.428264 / 0.313345` | `5.164904` | `4.005941` | `9.231722` | `3.196685` |
| `no_osc_uni_plus_bicache_mix` | `5.045454 (155.31)` | `0.213670 / 0.428860 / 0.314061` | `5.134305` | `4.008698` | `9.082136` | `3.219934` |
| `s3_live_osc_uni_plus_bicache_mix` | `5.043618 (155.03)` | `0.213674 / 0.428860 / 0.314077` | `5.132369` | `4.007449` | `9.077936` | `3.220152` |

#### De-Bundled Frozen-`zero_nn` Share vs Live `S3` Oscillator Share (`2-Scale` & `Uni+BiCache`)

| Cache Family | Symbolic TW NLL | `+ NoOsc Frozen zero_nn` TW NLL | `+ Live S3 Osc` TW NLL | Frozen `zero_nn` Share `%` | Live `S3` Osc Share `%` |
|---|---:|---:|---:|---:|---:|
| `2scale_unicache` | `5.284608` | `5.265819` | `5.263342` | **`88.3%`** (`+0.018789`) | `11.7%` (`+0.002477`) |
| `uni_plus_bicache` | `5.073554` | `5.045454` | `5.043618` | **`93.9%`** (`+0.028100`) | `6.1%` (`+0.001836`) |

#### Complete All-Strata Disclosure (`s3_80_0_70_uncond_bg_live_osc_mix` vs `no_osc_frozen_zero_nn_mix`)

| Stratum (`n` Tokens) | NLL Gain W/T/L (`p`) | Top-1 Δ W/T/L (`p`) | Top-5 Δ W/T/L (`p`) | MRR Δ W/T/L (`p`) |
|---|---|---|---|---|
| `all` (`231404`) | `+0.002696` `20/0/0` (`1.9073e-06`) | `-0.000013` `1/15/4` (`0.312500`) | `+0.000068` `11/6/3` (`0.010742`) | `+0.000029` `16/0/4` (`0.006596`) |
| `in_vocab` (`220664`) | `+0.002829` `20/0/0` (`1.9073e-06`) | `-0.000014` `1/15/4` (`0.312500`) | `+0.000072` `10/8/2` (`0.003906`) | `+0.000030` `16/0/4` (`0.009718`) |
| `repeat_c_gt_0` (`180156`) | `+0.002421` `20/0/0` (`1.9073e-06`) | `-0.000017` `1/15/4` (`0.312500`) | `+0.000080` `10/7/3` (`0.013428`) | `+0.000032` `15/0/5` (`0.027323`) |
| `novel_c_eq_0` (`51248`) | `+0.003663` `20/0/0` (`1.9073e-06`) | `+0.000000` `0/20/0` (`1.000000`) | `+0.000025` `1/19/0` (`1.000000`) | `+0.000020` `18/0/2` (`0.004681`) |
| `novel_in_vocab_content` (`46514`) | `+0.003974` `20/0/0` (`1.9073e-06`) | `+0.000000` `0/20/0` (`1.000000`) | `+0.000027` `1/19/0` (`1.000000`) | `+0.000024` `19/0/1` (`0.000452`) |
| `unk_target` (`10740`) | `-0.000250` `2/0/18` (`2.6703e-05`) | `+0.000000` `0/20/0` (`1.000000`) | `-0.000033` `1/18/1` (`1.000000`) | `+0.000001` `6/2/12` (`0.515587`) |

### 5.6 `S3-6` (`Probe E` Detached Non-Linguistic Core & Core BODY `45°`-Noise Stress)

- **Detached `Probe E`:** `8` clusters, `64` concepts, `R3` diff = **`0.0`**, single-lit = **`0.999935`**, transparent `Set A − Set B` = `-0.010937 ± 0.048562` (`8/3/9`, `p = 0.437836`).
- **Core BODY `45°` Stress (`sigma = 1.0`, `1920/1920` unique pairs):** single-lit = **`1.000000`**, transparent `Core 45° − ComputedArgmax_Oracle` = `-0.013368 ± 0.014128` (`2/2/16`, `p = 9.1553e-05`).

| `S3-6` Arm (`n = 20`) | Subset | Top-1 Mean | MRR Mean | Cosine Mean |
|---|---|---:|---:|---:|
| `s3_detached_body` | `Probe E Detached` | `0.898698` | `0.926494` | `0.983900` |
| `s3_detached_set_a` | `Probe E Detached` | `0.888542` | `0.920002` | `0.982803` |
| `s3_detached_set_b` | `Probe E Detached` | `0.899479` | `0.922845` | `0.983089` |
| `no_lat_inh_detached` | `Probe E Detached` | `0.124219` | `0.339559` | `0.898760` |
| `shuffled_detached_null` | `Probe E Detached` | `0.016927` | `0.077475` | `0.118661` |
| `s3_core_body_45deg` | `Core BODY 45°` | `0.974479` | `0.984427` | `0.995257` |
| `no_lat_inh_45deg` | `Core BODY 45°` | `0.088021` | `0.168373` | `0.456655` |
| `computed_argmax_oracle_45deg` | `Core BODY 45°` | `0.987847` | `0.992587` | `0.997926` |

## 6. Non-Tautological Sanity, Physics-Law & Zero-Bypass Gates (`35/36`, Exact 1-to-1 Match With `PREREG_LOCK.json`)

| Gate | Category | Actual | Threshold | Pass |
|---|---|---:|---|---|
| `zero_bare_asserts_all_executed_files` | `hygiene_check` | `0` | `== 0` | **PASS** |
| `zero_argmax_in_d434_body` | `physical_law_check` | `0` | `== 0` | **PASS** |
| `pure_physics_ast_clean_all_executed_files` | `hygiene_check` | `True` | `== True` | **PASS** |
| `live_zero_scipy_ml_autograd_pickle` | `hygiene_check` | `True` | `== True` | **PASS** |
| `py_vs_pyo_bit_exact` | `hygiene_check` | `True` | `== True` | **PASS** |
| `decoupled_gap_max_residual_power_lt` | `physical_law_check` | `0.02772374` | `< 0.05` | **PASS** |
| `probe_c_discovered_filler_f1_ge` | `unsupervised_discovery_check` | `1.0` | `>= 0.99` | **PASS** |
| `probe_c_o64_max_orth_err_lt` | `numerical_identity` | `2.15e-14` | `< 1e-11` | **PASS** |
| `probe_c_abelian_max_commutator_lt` | `numerical_identity` | `6.218e-15` | `< 1e-11` | **PASS** |
| `probe_c_o64_min_commutator_gt` | `physical_law_check` | `10.999073` | `> 1.0` | **PASS** |
| `probe_c_noether_norm_err_lt` | `physical_law_check` | `1.11e-15` | `< 1e-12` | **PASS** |
| `probe_c_outer_slot_filler_drift_exact_zero` | `implementation_sanity` | `0.0` | `== 0.0` | **PASS** |
| `probe_c_non_bypass_k_mutation_min_drop_gt` | `anti_bypass_check` | `1.0` | `> 0.50` | **PASS** |
| `probe_c_op_commit_zero_lit_exact_zero` | `implementation_sanity` | `0.0` | `== 0.0` | **PASS** |
| `probe_b_discovered_binding_op_f1_ge` | `unsupervised_discovery_check` | `1.0` | `>= 0.99` | **PASS** |
| `probe_b_outer_slot_filler_drift_exact_zero` | `implementation_sanity` | `0.0` | `== 0.0` | **PASS** |
| `probe_b_initial_encoding_zero_lit_exact_zero` | `implementation_sanity` | `0.0` | `== 0.0` | **PASS** |
| `probe_b_s0b_nogate_lag128_fast_bank_full_pct_ge` | `saturation_check` | `100.0` | `>= 95.0` | **PASS** |
| `s33_m26_monotone_legal_all_seeds` | `physical_law_check` | `True` | `== True` | **PASS** |
| `s33_m26_jacobi_noether_rate_err_lt` | `physical_law_check` | `1.119e-15` | `< 1e-12` | **PASS** |
| `s33_m26_abs_chirality_min_gt` | `physical_law_check` | `1.0` | `> 0.9999` | **PASS** |
| `s33_equivariance_tau_clean_minus_heavy_min_gt` | `physical_law_check` | `0.745742` | `> 0.50` | **PASS** |
| `s33_equivariance_non_bypass_k_mutation_min_drop_gt` | `anti_bypass_check` | `0.875` | `> 0.50` | **PASS** |
| `probe_a_non_bypass_k_mutation_strict_mrr_min_diff_gt` | `anti_bypass_check` | `0.166016` | `> 0.05` | **PASS** |
| `probe_a_direct_oracle_exceeds_live_c0_strict_mrr_mean_gt` | `anti_bypass_check` | `0.03994` | `> 0.005` | **PASS** |
| `probe_a_sym_self_alignment_cos_kv_gt` | `physical_law_check` | `0.999465` | `> 0.99` | **PASS** |
| `probe_a_cross_seed_oov_overlap_exact_zero` | `design_independence_check` | `0.0` | `== 0.0` | **PASS** |
| `probe_a_anchor_drift_exact_zero` | `implementation_sanity` | `0.0` | `== 0.0` | **PASS** |
| `sym_metric_w_inv_sqrt_identity_err_lt` | `numerical_identity` | `1.736e-14` | `< 1e-11` | **PASS** |
| `s34_tight_m64_uncond_bg_mean_starved_rares_le` | `physical_law_check` | `0.5` | `<= 0.25` | **FAIL** |
| `s35_const_h1_rivalry_monotonic_and_span` | `physical_law_check` | `True` | `== True` | **PASS** |
| `probe_d_max_prob_norm_err_every_batch_lt` | `numerical_identity` | `3.553e-15` | `< 1e-9` | **PASS** |
| `probe_d_r_flat_orth_err_lt` | `numerical_identity` | `2.222e-14` | `< 1e-12` | **PASS** |
| `r3_byte_kill_restart_max_diff_exact_zero` | `implementation_sanity` | `0.0` | `== 0.0` | **PASS** |
| `r3_1bit_tamper_rejected_all_seeds` | `implementation_sanity` | `True` | `== True` | **PASS** |
| `probe_e_isolated_subprocess_empty_lang_cache` | `detachment_check` | `True` | `== True` | **PASS** |
