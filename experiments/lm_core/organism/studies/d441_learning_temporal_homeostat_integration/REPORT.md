# Stage S10 (`d441_learning_temporal_homeostat_integration`) — FRESH Report

- **Timestamp (UTC):** `2026-12-03T08:35:21Z` | **Seeds (`n = 20`):** `44111..44130` | **Wall Time:** `154.494s`
- **Python / NumPy / FoldCoreArchive:** `3.11.2` / `2.3.5` / `0.2.2`
- **Pre-Fresh Lock Verified:** `True` (`16/16`, `lock_sha256 = 18659a74f155e5610f2b0ec35c5898e6d864b59da7f02196637f6657582082f7`)
- **Bit-Exact `python3 == python3 -O` Parity:** `True`
- **Overall Verdict:** **`FAIL`** — Primary Holm `6/6`, Secondary Directional BH-FDR `12/12` (reversals: `0`), Sanity & Physical-Law Gates `25/26`.

## 1. Six Primary Confirmatory Contrasts (Holm-Bonferroni `m = 6`, `alpha = 0.05`)

| Rung | Contrast | Mean Diff | 95% t-CI | W/T/L | Raw Exact Wilcoxon `p` | Holm `p_adj` | Verdict |
|---|---|---:|---:|---:|---:|---:|---|
| `LTH-1` | `LTH_1_HardOffCenteredEP_vs_BestFlawedArm_TestAcc` | `+0.048958` | `[+0.0324, +0.0655]` | `19/1/0` | `3.81e-06` | `1.14e-05` | **CONFIRMED** |
| `LTH-2` | `LTH_2_ProtectedSegregatedEP_vs_BestBaseline_ContinualHarmonicMean` | `+0.152262` | `[+0.1301, +0.1744]` | `20/0/0` | `1.91e-06` | `1.14e-05` | **CONFIRMED** |
| `LTH-3` | `LTH_3_CommitSlotSymForwardElig_vs_PassiveCarryBestDevRho_DelayedAnd2HopAcc` | `+0.260833` | `[+0.2287, +0.2930]` | `20/0/0` | `1.91e-06` | `1.14e-05` | **CONFIRMED** |
| `LTH-4` | `LTH_4_EndogenousMultiphaseHomeostat_vs_BestStaticDevGrid_M256Score` | `+0.330324` | `[+0.3281, +0.3326]` | `20/0/0` | `1.91e-06` | `1.14e-05` | **CONFIRMED** |
| `LTH-5` | `LTH_5_SleepReplayConsolidation_vs_BestEqualBudget72Competitor_NoisyRecallAcc` | `+0.202083` | `[+0.1718, +0.2324]` | `20/0/0` | `1.91e-06` | `1.14e-05` | **CONFIRMED** |
| `LTH-6` | `LTH_6_OnlineEPAdaptedMouth_vs_BestCompetingArm_Continual3DomainAcc` | `+0.527778` | `[+0.5123, +0.5433]` | `20/0/0` | `1.91e-06` | `1.14e-05` | **CONFIRMED** |

## 2. Twelve Secondary Mechanistic Contrasts (Directional BH-FDR `q = 0.05`)

| Rung | Contrast | Mean Diff | 95% t-CI | W/T/L | Raw `p` | BH `q` | Status |
|---|---|---:|---:|---:|---:|---:|---|
| `LTH-1` | `S1_LTH1_HardOff_vs_OverlayOn_GradCos` | `+0.059132` | `[+0.0520, +0.0663]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `LTH-1` | `S2_LTH1_HardOff_vs_HomeostatDrift_GradCos` | `+0.005603` | `[+0.0047, +0.0065]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `LTH-2` | `S3_LTH2_Protected_vs_Unprotected_StageARetention` | `+0.679167` | `[+0.6573, +0.7010]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `LTH-2` | `S4_LTH2_Protected_vs_ReplayOnly_HarmonicMean` | `+0.152262` | `[+0.1301, +0.1744]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `LTH-3` | `S5_LTH3_CommitSlot_vs_OneStepNull_TwoHopAcc` | `+0.611250` | `[+0.5138, +0.7087]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `LTH-3` | `S6_LTH3_CommitSlot_vs_WrongEventShuffled_CombinedAcc` | `+0.739444` | `[+0.6898, +0.7890]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `LTH-4` | `S7_LTH4_Endogenous_vs_BestStatic_M64_Score` | `+0.317361` | `[+0.3142, +0.3205]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `LTH-4` | `S8_LTH4_RegimeSpecialization_MinStaticPeakAdvantage` | `+0.495833` | `[+0.4898, +0.5018]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `LTH-5` | `S9_LTH5_Sleep_vs_WriteThroughArchive_NoisyRecallAcc` | `+0.202083` | `[+0.1718, +0.2324]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `LTH-5` | `S10_LTH5_Sleep_vs_StayAwakeM72_DenoisedValueCos` | `+0.257749` | `[+0.2332, +0.2823]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `LTH-6` | `S11_LTH6_OnlineMouth_vs_UnboundedNoCap_ContinualAcc` | `+0.642500` | `[+0.6178, +0.6672]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `LTH-6` | `S12_LTH6_FixedCmin_IndependentRNG_HardMinusEasy_HaltingTicks` | `+17.937500` | `[+17.6654, +18.2096]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |

## 3. Per-Rung Physical Arm Breakdowns

### `LTH-1` (`LEARNING-1/2` — Centered Finite-T EP & Global Invariant #2)
- Exact FD Gradcheck `min cos(EP_centered, FD_exact)`: **`1.000000`** (mean `1.000000`)
- `1/beta` Bias Blow-Up (`err(0.01)/err(0.10)`): OverlayOn mean **`10.01x`** (min `9.88x`); HomeostatDrift mean **`9.99x`** (min `9.94x`)

| Arm | Held-Out Test Acc | Held-Out Test MSE |
|---|---:|---:|
| `HardOff_CenteredEP` | `0.8698` | `0.2034` |
| `OverlayOn_Mutation` | `0.7985` | `0.2326` |
| `HomeostatDrift_Mutation` | `0.1644` | `12.5140` |
| `Uncentered_OneSided_EP` | `0.8106` | `0.2516` |
| `SignMutation_Null` | `0.1667` | `26.2034` |

### `LTH-2` (`LEARNING-3` — Continual 3-Stage Protection + `d440 B1` & `Neon M1` Cures)
- Hollow (`j != i`) `n_active=1` Recruitment Gate (`d440 B1` cure): Hollow **`1.0000`** vs. Self-Inclusive `d440` Mutant **`0.0833`**
- Haar `Q in SO(64)` Mind-to-Mind Product-Bundle Vault (`d440 Neon M1` cure): `min ||Q - I||_F = 11.134`, `max ||v_B - Q v_A|| = 3.648e-15`, Product-Bundle Symbolic Exact = **`1.0000`** vs. `d440` Bit-Packed Mutant = **`0.0000`**

| Arm | Stage A Acc | Stage B Acc | Stage C Acc | Stage B/C Mean | Harmonic Mean |
|---|---:|---:|---:|---:|---:|
| `Protected_Segregated_EP` | `0.7608` | `0.7163` | `0.7142` | `0.7152` | **`0.7362`** |
| `Unprotected_Naive_EP` | `0.0817` | `0.2517` | `0.9904` | `0.6210` | **`0.1421`** |
| `ReplayOnly_Unprotected` | `0.5721` | `0.5408` | `0.6608` | `0.6008` | **`0.5839`** |
| `NoLearning_Frozen` | `0.9804` | `0.0533` | `0.0529` | `0.0531` | **`0.1000`** |

### `LTH-3` (`TEMPORAL-1/2/3` — Write-Gated `I_outer (+) Q_in` Commit Slot, Zero Reverse BPTT)
- Mid-Delay Causal Ablation Collapse (`ctx := 0` at `t = L/2`): min drop **`0.6375`** (mean `0.7448`)
- `NullBroadcast` Exact Symmetric Update Norm: max **`0.000e+00`**; `I_outer` Distractor Max Drift: **`0.0`** (`min ||Q_in - I||_F = 4.477`)
- Calibration Ceiling Gap (`BPTT_Oracle - CommitSlot_SymForwardElig`): `+0.0556`

| Arm | `L = 8` | `L = 16` | `L = 32` | 2-Hop (`TEMPORAL-3`) | Combined (`L16, L32, 2-Hop`) |
|---|---:|---:|---:|---:|---:|
| `CommitSlot_SymForwardElig` | `0.9975` | `0.9929` | `0.9917` | `0.8488` | **`0.9444`** |
| `PassiveCarry_BestDevRho` | `0.9550` | `0.7837` | `0.4346` | `0.8325` | **`0.6836`** |
| `WrongEvent_ShuffledElig_Null` | `0.2621` | `0.3079` | `0.2292` | `0.0779` | **`0.2050`** |
| `OneStep_Elig_Null` | `0.9983` | `0.9979` | `0.9900` | `0.2375` | **`0.7418`** |
| `BPTT_Oracle` | `1.0000` | `1.0000` | `1.0000` | `1.0000` | **`1.0000`** |
| `AntisymXY_GlobalBroadcast_Null` | `0.2500` | `0.2500` | `0.2500` | `0.0625` | **`0.1875`** |

### `LTH-4` (`HOMEOSTAT-1/2/3` — Endogenous Multiphase Selector Across Scales `M = 64 -> 256`)
- Non-Destructive `Cold -> Critical -> Hot -> Cold` Switching Cycle: `max_outer_drift = 0.0`, `max_wire_drift = 0.0` (`min ||R - I||_F = 4.391`, `min wire_arrays_compared = 2`), `max recall loss = 0.0000`

| Arm (`M = 256` Out-of-Sample) | `Cold_Recall` | `Critical_Retention` | `Hot_Exploration` | Combined `M=256` | Combined `M=64` |
|---|---:|---:|---:|---:|---:|
| `Endogenous_Multiphase_Homeostat` | `1.0000` | `0.9958` | `0.9951` | **`0.9970`** | `0.9840` |
| `BestStatic_DevGridSearch` | `1.0000` | `1.0000` | `0.0000` | **`0.6667`** | `0.6667` |
| `AlwaysCold` | `1.0000` | `0.5000` | `0.0000` | **`0.5000`** | `0.5000` |
| `AlwaysCritical` | `0.0000` | `0.9958` | `0.0000` | **`0.3319`** | `0.3292` |
| `AlwaysHot` | `0.0000` | `0.0000` | `0.9951` | **`0.3317`** | `0.3215` |
| `OracleRegime_UpperBound` | `1.0000` | `0.9958` | `0.9951` | **`0.9970`** | `0.9840` |

### `LTH-5` (Honest Equal-Capacity `ARCHIVE-2/3` Sleep Replay Consolidation — Cures `d440 B3`!)
- Strictly Equal Total Capacity (`M_total = 72` across ALL 4 arms; `96` raw noisy exposures across 4 days = `32` concepts x `3` exposures): `True`
- Max Test-to-Raw-Key Cosine (`< 0.98` proves ZERO exact `cos = 1.0` keys): **`0.9300`**
- Active Non-Identity `SO(64)` Wire Across 3 Sleep Nights: `max_outer_drift = 0.0`, `max_wire_drift = 0.0`, `min ||R - I||_F = 4.391`, `min wire_arrays_compared = 6`

| Arm (`M_total = 72`) | Days 1–3 Noisy Recall Acc | Days 1–3 Mean Value Cos | Total Slots |
|---|---:|---:|---:|
| `Sleep_Replay_Consolidation` | **`0.6646`** | `0.5410` | `72` |
| `StayAwake_EqualBudget_M72` | **`0.3986`** | `0.2832` | `72` |
| `WriteThroughArchive_EqualBudget_NoSleep` | **`0.4625`** | `0.3319` | `72` |
| `RandomReplay_EqualBudget_Null` | **`0.2465`** | `0.2440` | `72` |

### `LTH-6` (`MOUTH-1/3` — EP-Legal Physical Mouth + Continual Adaptation + Non-Tautological `S12`)
- Exact Mouth FD Gradcheck: `min cos = 1.000000`, `SignMutation max cos = -1.000000`
- Physical Bounds (`ReciprocalBackAction`, `AnswerHomeostasis`, `FillerLoop`): all satisfied = `True`, `max ||J[:,k]|| = 0.8500 <= 0.85`, `max g_loop = 0.2649 < 0.95`
- Non-Tautological `S12` Difficulty-Scaling Halting (fixed `c_min = 0.80`, independent RNG): `mean t_easy = 40.50` (`acc = 1.0000`), `mean t_hard = 58.44` (`acc = 1.0000` vs. fixed-early cutoff `0.8938`)

| Arm | Domain 1 Acc | Domain 2 Acc | Domain 3 Acc | Mean 3-Domain Acc | Final Loop Gain |
|---|---:|---:|---:|---:|---:|
| `Online_EP_Adapted_Mouth` | `0.9642` | `0.9546` | `0.9446` | **`0.9544`** | `0.2083` |
| `Frozen_Mouth_NoLearning` | `0.9642` | `0.0088` | `0.0117` | **`0.3282`** | `0.0730` |
| `Unbounded_NoCap_Mouth` | `0.5883` | `0.1963` | `0.1512` | **`0.3119`** | `74266.1470` |
| `PhaseShuffle_Null` | `0.9642` | `0.1654` | `0.1504` | **`0.4267`** | `0.0044` |
| `SignMutation_Null` | `0.9642` | `0.1667` | `0.1663` | **`0.4324`** | `1.1480` |

## 4. Non-Tautological Sanity & Physical-Law Gates

| Gate | Category | Rule | Observed | Status |
|---|---|---|---|---|
| `zero_bare_asserts_all_executed_files` | `hygiene_check` | `== 0` | `0` | PASS |
| `zero_argmax_sort_or_svd_in_d441_body` | `physical_law_check` | `== 0` | `0` | PASS |
| `pure_physics_ast_clean_all_executed_files` | `hygiene_check` | `== True` | `True` | PASS |
| `live_zero_scipy_ml_autograd_pickle` | `hygiene_check` | `== True` | `True` | PASS |
| `seed_disjointness_clean` | `hygiene_check` | `== True` | `True` | PASS |
| `py_vs_pyo_bit_exact` | `hygiene_check` | `== True` | `True` | PASS |
| `dp_wilcoxon_unit_check_verified` | `numerical_identity` | `== True` | `True` | PASS |
| `s10_body_unit_invariants_passed` | `physical_law_check` | `== True` | `True` | PASS |
| `lth1_exact_fd_gradcheck_cos_gt_0999` | `physical_law_check` | `> 0.999` | `1.0` | PASS |
| `lth1_overlay_on_1_over_beta_bias_blowup` | `physical_law_check` | `> 2.5` | `9.884` | PASS |
| `lth1_homeostat_drift_1_over_beta_bias_blowup` | `physical_law_check` | `> 2.5` | `9.943` | PASS |
| `lth1_sign_mutation_null_acc_lt_025` | `negative_control` | `< 0.25` | `0.1667` | PASS |
| `lth2_hollow_inhibition_n1_recruits_cleanly` | `d440_b1_cure_check` | `hollow==1.0 & mutant==0.0` | `hollow=1.00,mut=0.08` | **FAIL** |
| `lth2_haar_so64_vault_geom_err_lt_1e12` | `d440_neon_m1_cure_check` | `< 1e-12 & ||Q-I||>5` | `err=3.65e-15,Q=11.13` | PASS |
| `lth2_haar_so64_vault_symbolic_exact_100pct` | `d440_neon_m1_cure_check` | `pb==1.0 & mut==0.0` | `pb=1.00,mut=0.00` | PASS |
| `lth3_mid_delay_causal_ablation_collapse_gt_030` | `causal_ablation_check` | `> 0.30` | `0.6375` | PASS |
| `lth3_null_broadcast_sym_force_lt_1e14` | `physical_law_check` | `< 1e-14` | `0.0` | PASS |
| `lth3_i_outer_distractor_drift_exact_zero` | `non_interference_check` | `== 0.0 & ||Q_in-I||>2` | `drift=0.0,Q_in=4.48` | PASS |
| `lth4_switching_cycle_outer_and_active_wire_drift_zero` | `non_interference_check` | `== 0.0 & ||R-I||>2` | `out=0.0,wire=0.0,R=4.39,cmp=2` | PASS |
| `lth4_switching_cycle_recall_loss_lt_001` | `non_destructive_switch` | `< 0.01 & mouth_cap` | `loss=0.0000,caps=True` | PASS |
| `lth5_equal_total_capacity_72_all_arms` | `d440_b3_cure_check` | `== True` | `True` | PASS |
| `lth5_active_wire_nonidentity_and_zero_drift` | `d440_b3_cure_check` | `== 0.0 & ||R-I||>2` | `out=0.0,wire=0.0,R=4.39,cmp=6` | PASS |
| `lth5_zero_exact_key_matches_max_cos_lt_098` | `d440_b3_cure_check` | `< 0.98` | `0.93` | PASS |
| `lth6_mouth_exact_fd_gradcheck_cos_gt_0999` | `physical_law_check` | `> 0.999 & sign<-0.999` | `cos=1.000000,sign=-1.000000` | PASS |
| `lth6_mouth_backaction_homeostasis_fillerloop_bounds_satisfied` | `physical_law_check` | `== True` | `ok=True,col=0.850,loop=0.265` | PASS |
| `lth6_s12_hard_and_easy_halting_acc_ge_080` | `d440_b5_cure_check` | `hard>=0.80 & easy>=0.90 & >cut` | `hard=1.000,easy=1.000,cut=0.894` | PASS |
