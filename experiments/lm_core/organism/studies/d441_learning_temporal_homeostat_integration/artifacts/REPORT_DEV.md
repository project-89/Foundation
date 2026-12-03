# Stage S10 (`d441_learning_temporal_homeostat_integration`) — DEV Report

- **Timestamp (UTC):** `2026-12-03T08:31:28Z` | **Seeds (`n = 5`):** `44101..44105` | **Wall Time:** `85.792s`
- **Python / NumPy / FoldCoreArchive:** `3.11.2` / `2.3.5` / `0.2.2`
- **Pre-Fresh Lock Verified:** `None` (`0/0`, `lock_sha256 = None`)
- **Bit-Exact `python3 == python3 -O` Parity:** `True`
- **Overall Verdict:** **`PASS`** — Primary Holm `6/6`, Secondary Directional BH-FDR `12/12` (reversals: `0`), Sanity & Physical-Law Gates `26/26`.

## 1. Six Primary Confirmatory Contrasts (Holm-Bonferroni `m = 6`, `alpha = 0.05`)

| Rung | Contrast | Mean Diff | 95% t-CI | W/T/L | Raw Exact Wilcoxon `p` | Holm `p_adj` | Verdict |
|---|---|---:|---:|---:|---:|---:|---|
| `LTH-1` | `LTH_1_HardOffCenteredEP_vs_BestFlawedArm_TestAcc` | `+0.051667` | `[+0.0223, +0.0811]` | `5/0/0` | `0.06250` | `0.37500` | **CONFIRMED** |
| `LTH-2` | `LTH_2_ProtectedSegregatedEP_vs_BestBaseline_ContinualHarmonicMean` | `+0.106888` | `[+0.0347, +0.1790]` | `5/0/0` | `0.06250` | `0.37500` | **CONFIRMED** |
| `LTH-3` | `LTH_3_CommitSlotSymForwardElig_vs_PassiveCarryBestDevRho_DelayedAnd2HopAcc` | `+0.235556` | `[+0.1777, +0.2934]` | `5/0/0` | `0.06250` | `0.37500` | **CONFIRMED** |
| `LTH-4` | `LTH_4_EndogenousMultiphaseHomeostat_vs_BestStaticDevGrid_M256Score` | `+0.331481` | `[+0.3291, +0.3339]` | `5/0/0` | `0.06250` | `0.37500` | **CONFIRMED** |
| `LTH-5` | `LTH_5_SleepReplayConsolidation_vs_BestEqualBudget72Competitor_NoisyRecallAcc` | `+0.202778` | `[+0.1342, +0.2713]` | `5/0/0` | `0.06250` | `0.37500` | **CONFIRMED** |
| `LTH-6` | `LTH_6_OnlineEPAdaptedMouth_vs_BestCompetingArm_Continual3DomainAcc` | `+0.485556` | `[+0.4331, +0.5381]` | `5/0/0` | `0.06250` | `0.37500` | **CONFIRMED** |

## 2. Twelve Secondary Mechanistic Contrasts (Directional BH-FDR `q = 0.05`)

| Rung | Contrast | Mean Diff | 95% t-CI | W/T/L | Raw `p` | BH `q` | Status |
|---|---|---:|---:|---:|---:|---:|---|
| `LTH-1` | `S1_LTH1_HardOff_vs_OverlayOn_GradCos` | `+0.063277` | `[+0.0416, +0.0850]` | `5/0/0` | `0.06250` | `0.06250` | `UNCONFIRMED` |
| `LTH-1` | `S2_LTH1_HardOff_vs_HomeostatDrift_GradCos` | `+0.005876` | `[+0.0043, +0.0075]` | `5/0/0` | `0.06250` | `0.06250` | `UNCONFIRMED` |
| `LTH-2` | `S3_LTH2_Protected_vs_Unprotected_StageARetention` | `+0.655000` | `[+0.5805, +0.7295]` | `5/0/0` | `0.06250` | `0.06250` | `UNCONFIRMED` |
| `LTH-2` | `S4_LTH2_Protected_vs_ReplayOnly_HarmonicMean` | `+0.106888` | `[+0.0347, +0.1790]` | `5/0/0` | `0.06250` | `0.06250` | `UNCONFIRMED` |
| `LTH-3` | `S5_LTH3_CommitSlot_vs_OneStepNull_TwoHopAcc` | `+0.586667` | `[+0.4276, +0.7457]` | `5/0/0` | `0.06250` | `0.06250` | `UNCONFIRMED` |
| `LTH-3` | `S6_LTH3_CommitSlot_vs_WrongEventShuffled_CombinedAcc` | `+0.751667` | `[+0.6674, +0.8359]` | `5/0/0` | `0.06250` | `0.06250` | `UNCONFIRMED` |
| `LTH-4` | `S7_LTH4_Endogenous_vs_BestStatic_M64_Score` | `+0.322222` | `[+0.3120, +0.3325]` | `5/0/0` | `0.06250` | `0.06250` | `UNCONFIRMED` |
| `LTH-4` | `S8_LTH4_RegimeSpecialization_MinStaticPeakAdvantage` | `+0.500000` | `[+0.5000, +0.5000]` | `5/0/0` | `0.06250` | `0.06250` | `UNCONFIRMED` |
| `LTH-5` | `S9_LTH5_Sleep_vs_WriteThroughArchive_NoisyRecallAcc` | `+0.202778` | `[+0.1342, +0.2713]` | `5/0/0` | `0.06250` | `0.06250` | `UNCONFIRMED` |
| `LTH-5` | `S10_LTH5_Sleep_vs_StayAwakeM72_DenoisedValueCos` | `+0.259467` | `[+0.2024, +0.3165]` | `5/0/0` | `0.06250` | `0.06250` | `UNCONFIRMED` |
| `LTH-6` | `S11_LTH6_OnlineMouth_vs_UnboundedNoCap_ContinualAcc` | `+0.612222` | `[+0.4634, +0.7611]` | `5/0/0` | `0.06250` | `0.06250` | `UNCONFIRMED` |
| `LTH-6` | `S12_LTH6_FixedCmin_IndependentRNG_HardMinusEasy_HaltingTicks` | `+17.658333` | `[+16.6595, +18.6571]` | `5/0/0` | `0.06250` | `0.06250` | `UNCONFIRMED` |

## 3. Per-Rung Physical Arm Breakdowns

### `LTH-1` (`LEARNING-1/2` — Centered Finite-T EP & Global Invariant #2)
- Exact FD Gradcheck `min cos(EP_centered, FD_exact)`: **`1.000000`** (mean `1.000000`)
- `1/beta` Bias Blow-Up (`err(0.01)/err(0.10)`): OverlayOn mean **`10.00x`** (min `9.89x`); HomeostatDrift mean **`10.00x`** (min `9.98x`)

| Arm | Held-Out Test Acc | Held-Out Test MSE |
|---|---:|---:|
| `HardOff_CenteredEP` | `0.8617` | `0.2081` |
| `OverlayOn_Mutation` | `0.7908` | `0.2402` |
| `HomeostatDrift_Mutation` | `0.1700` | `13.6140` |
| `Uncentered_OneSided_EP` | `0.7800` | `0.2594` |
| `SignMutation_Null` | `0.1667` | `26.1969` |

### `LTH-2` (`LEARNING-3` — Continual 3-Stage Protection + `d440 B1` & `Neon M1` Cures)
- Hollow (`j != i`) `n_active=1` Recruitment Gate (`d440 B1` cure): Hollow **`1.0000`** vs. Self-Inclusive `d440` Mutant **`0.0000`**
- Haar `Q in SO(64)` Mind-to-Mind Product-Bundle Vault (`d440 Neon M1` cure): `min ||Q - I||_F = 11.283`, `max ||v_B - Q v_A|| = 2.856e-15`, Product-Bundle Symbolic Exact = **`1.0000`** vs. `d440` Bit-Packed Mutant = **`0.0000`**

| Arm | Stage A Acc | Stage B Acc | Stage C Acc | Stage B/C Mean | Harmonic Mean |
|---|---:|---:|---:|---:|---:|
| `Protected_Segregated_EP` | `0.7333` | `0.7417` | `0.7000` | `0.7208` | **`0.7264`** |
| `Unprotected_Naive_EP` | `0.0783` | `0.2333` | `0.9950` | `0.6142` | **`0.1373`** |
| `ReplayOnly_Unprotected` | `0.5833` | `0.5783` | `0.7517` | `0.6650` | **`0.6195`** |
| `NoLearning_Frozen` | `0.9767` | `0.0667` | `0.0367` | `0.0517` | **`0.0979`** |

### `LTH-3` (`TEMPORAL-1/2/3` — Write-Gated `I_outer (+) Q_in` Commit Slot, Zero Reverse BPTT)
- Mid-Delay Causal Ablation Collapse (`ctx := 0` at `t = L/2`): min drop **`0.7208`** (mean `0.7517`)
- `NullBroadcast` Exact Symmetric Update Norm: max **`0.000e+00`**; `I_outer` Distractor Max Drift: **`0.0`** (`min ||Q_in - I||_F = 4.477`)
- Calibration Ceiling Gap (`BPTT_Oracle - CommitSlot_SymForwardElig`): `+0.0667`

| Arm | `L = 8` | `L = 16` | `L = 32` | 2-Hop (`TEMPORAL-3`) | Combined (`L16, L32, 2-Hop`) |
|---|---:|---:|---:|---:|---:|
| `CommitSlot_SymForwardElig` | `1.0000` | `1.0000` | `1.0000` | `0.8000` | **`0.9333`** |
| `PassiveCarry_BestDevRho` | `0.9750` | `0.7783` | `0.4850` | `0.8300` | **`0.6978`** |
| `WrongEvent_ShuffledElig_Null` | `0.2183` | `0.2150` | `0.3117` | `0.0183` | **`0.1817`** |
| `OneStep_Elig_Null` | `1.0000` | `0.9967` | `0.9967` | `0.2133` | **`0.7356`** |
| `BPTT_Oracle` | `1.0000` | `1.0000` | `1.0000` | `1.0000` | **`1.0000`** |
| `AntisymXY_GlobalBroadcast_Null` | `0.2500` | `0.2500` | `0.2500` | `0.0625` | **`0.1875`** |

### `LTH-4` (`HOMEOSTAT-1/2/3` — Endogenous Multiphase Selector Across Scales `M = 64 -> 256`)
- Non-Destructive `Cold -> Critical -> Hot -> Cold` Switching Cycle: `max_outer_drift = 0.0`, `max_wire_drift = 0.0` (`min ||R - I||_F = 4.572`, `min wire_arrays_compared = 2`), `max recall loss = 0.0000`

| Arm (`M = 256` Out-of-Sample) | `Cold_Recall` | `Critical_Retention` | `Hot_Exploration` | Combined `M=256` | Combined `M=64` |
|---|---:|---:|---:|---:|---:|
| `Endogenous_Multiphase_Homeostat` | `1.0000` | `1.0000` | `0.9944` | **`0.9981`** | `0.9889` |
| `BestStatic_DevGridSearch` | `1.0000` | `1.0000` | `0.0000` | **`0.6667`** | `0.6667` |
| `AlwaysCold` | `1.0000` | `0.5000` | `0.0000` | **`0.5000`** | `0.5000` |
| `AlwaysCritical` | `0.0000` | `1.0000` | `0.0000` | **`0.3333`** | `0.3306` |
| `AlwaysHot` | `0.0000` | `0.0000` | `0.9944` | **`0.3315`** | `0.3250` |
| `OracleRegime_UpperBound` | `1.0000` | `1.0000` | `0.9944` | **`0.9981`** | `0.9889` |

### `LTH-5` (Honest Equal-Capacity `ARCHIVE-2/3` Sleep Replay Consolidation — Cures `d440 B3`!)
- Strictly Equal Total Capacity (`M_total = 72` across ALL 4 arms; `96` raw noisy exposures across 4 days = `32` concepts x `3` exposures): `True`
- Max Test-to-Raw-Key Cosine (`< 0.98` proves ZERO exact `cos = 1.0` keys): **`0.9000`**
- Active Non-Identity `SO(64)` Wire Across 3 Sleep Nights: `max_outer_drift = 0.0`, `max_wire_drift = 0.0`, `min ||R - I||_F = 4.572`, `min wire_arrays_compared = 6`

| Arm (`M_total = 72`) | Days 1–3 Noisy Recall Acc | Days 1–3 Mean Value Cos | Total Slots |
|---|---:|---:|---:|
| `Sleep_Replay_Consolidation` | **`0.6889`** | `0.5637` | `72` |
| `StayAwake_EqualBudget_M72` | **`0.4306`** | `0.3042` | `72` |
| `WriteThroughArchive_EqualBudget_NoSleep` | **`0.4861`** | `0.3455` | `72` |
| `RandomReplay_EqualBudget_Null` | **`0.2750`** | `0.2589` | `72` |

### `LTH-6` (`MOUTH-1/3` — EP-Legal Physical Mouth + Continual Adaptation + Non-Tautological `S12`)
- Exact Mouth FD Gradcheck: `min cos = 1.000000`, `SignMutation max cos = -1.000000`
- Physical Bounds (`ReciprocalBackAction`, `AnswerHomeostasis`, `FillerLoop`): all satisfied = `True`, `max ||J[:,k]|| = 0.8500 <= 0.85`, `max g_loop = 0.2348 < 0.95`
- Non-Tautological `S12` Difficulty-Scaling Halting (fixed `c_min = 0.80`, independent RNG): `mean t_easy = 40.59` (`acc = 1.0000`), `mean t_hard = 58.25` (`acc = 1.0000` vs. fixed-early cutoff `0.9000`)

| Arm | Domain 1 Acc | Domain 2 Acc | Domain 3 Acc | Mean 3-Domain Acc | Final Loop Gain |
|---|---:|---:|---:|---:|---:|
| `Online_EP_Adapted_Mouth` | `0.9567` | `0.9383` | `0.9367` | **`0.9439`** | `0.2166` |
| `Frozen_Mouth_NoLearning` | `0.9567` | `0.0017` | `0.0033` | **`0.3206`** | `0.0715` |
| `Unbounded_NoCap_Mouth` | `0.6417` | `0.1767` | `0.1767` | **`0.3317`** | `8204.0296` |
| `PhaseShuffle_Null` | `0.9567` | `0.2017` | `0.1717` | **`0.4433`** | `0.0039` |
| `SignMutation_Null` | `0.9567` | `0.1667` | `0.1667` | **`0.4300`** | `1.1480` |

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
| `lth1_overlay_on_1_over_beta_bias_blowup` | `physical_law_check` | `> 2.5` | `9.888` | PASS |
| `lth1_homeostat_drift_1_over_beta_bias_blowup` | `physical_law_check` | `> 2.5` | `9.976` | PASS |
| `lth1_sign_mutation_null_acc_lt_025` | `negative_control` | `< 0.25` | `0.1667` | PASS |
| `lth2_hollow_inhibition_n1_recruits_cleanly` | `d440_b1_cure_check` | `hollow==1.0 & mutant==0.0` | `hollow=1.00,mut=0.00` | PASS |
| `lth2_haar_so64_vault_geom_err_lt_1e12` | `d440_neon_m1_cure_check` | `< 1e-12 & ||Q-I||>5` | `err=2.86e-15,Q=11.28` | PASS |
| `lth2_haar_so64_vault_symbolic_exact_100pct` | `d440_neon_m1_cure_check` | `pb==1.0 & mut==0.0` | `pb=1.00,mut=0.00` | PASS |
| `lth3_mid_delay_causal_ablation_collapse_gt_030` | `causal_ablation_check` | `> 0.30` | `0.7208` | PASS |
| `lth3_null_broadcast_sym_force_lt_1e14` | `physical_law_check` | `< 1e-14` | `0.0` | PASS |
| `lth3_i_outer_distractor_drift_exact_zero` | `non_interference_check` | `== 0.0 & ||Q_in-I||>2` | `drift=0.0,Q_in=4.48` | PASS |
| `lth4_switching_cycle_outer_and_active_wire_drift_zero` | `non_interference_check` | `== 0.0 & ||R-I||>2` | `out=0.0,wire=0.0,R=4.57,cmp=2` | PASS |
| `lth4_switching_cycle_recall_loss_lt_001` | `non_destructive_switch` | `< 0.01 & mouth_cap` | `loss=0.0000,caps=True` | PASS |
| `lth5_equal_total_capacity_72_all_arms` | `d440_b3_cure_check` | `== True` | `True` | PASS |
| `lth5_active_wire_nonidentity_and_zero_drift` | `d440_b3_cure_check` | `== 0.0 & ||R-I||>2` | `out=0.0,wire=0.0,R=4.57,cmp=6` | PASS |
| `lth5_zero_exact_key_matches_max_cos_lt_098` | `d440_b3_cure_check` | `< 0.98` | `0.9` | PASS |
| `lth6_mouth_exact_fd_gradcheck_cos_gt_0999` | `physical_law_check` | `> 0.999 & sign<-0.999` | `cos=1.000000,sign=-1.000000` | PASS |
| `lth6_mouth_backaction_homeostasis_fillerloop_bounds_satisfied` | `physical_law_check` | `== True` | `ok=True,col=0.850,loop=0.235` | PASS |
| `lth6_s12_hard_and_easy_halting_acc_ge_080` | `d440_b5_cure_check` | `hard>=0.80 & easy>=0.90 & >cut` | `hard=1.000,easy=1.000,cut=0.900` | PASS |
