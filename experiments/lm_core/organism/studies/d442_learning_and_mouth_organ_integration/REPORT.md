# Stage S10-A (`d442_learning_and_mouth_organ_integration`) — FRESH Report (PASS)

- **Overall Pre-Registered Verdict:** **`PASS`** — Primary Holm `4/4`, Secondary Directional BH-FDR `8/8` (reversals: `0`), Empirical Physical Gates `8/8`, Unit & Construction Checks `10/10`.
- **Timestamp (UTC):** `2026-12-03T09:59:32Z` | **Seeds (`n = 20`):** `44211..44230` | **Wall Time:** `170.09s`
- **Python / NumPy / FoldCoreArchive:** `3.11.2` / `2.3.5` / `0.2.2`
- **Pre-Fresh Lock Verified:** `True` (`17/17`, `lock_sha256 = d71126a876a2eebe2099a612948968a9981019abbd9ee9b3c8be7956d5235e43`)
- **Locked Dev Hyperparams SHA-256:** `fd18667f8c0821776065bb65718ebcdda5be23eafef8fefb55b6916ae3de9556`
- **Bit-Exact `python3 == python3 -O` Parity:** `True`

## 1. Four Primary Confirmatory Contrasts (Holm-Bonferroni `m = 4`, `alpha = 0.05`)

| Rung | Contrast | Mean Diff | 95% t-CI | W/T/L | Raw Exact Wilcoxon `p` | Holm `p_adj` | Verdict |
|---|---|---:|---:|---:|---:|---:|---|
| `LM-1` | `LM_1_HardOffCenteredEP_vs_BestFlawedArm_TestAcc` | `+0.121042` | `[+0.0878, +0.1543]` | `19/0/1` | `9.54e-06` | `9.54e-06` | **CONFIRMED** |
| `LM-2` | `LM_2_ProtectedOrthEP_vs_BestByteMatchedBaseline_ContinualHMean` | `+0.081411` | `[+0.0688, +0.0940]` | `20/0/0` | `1.91e-06` | `7.63e-06` | **CONFIRMED** |
| `LM-3` | `LM_3_CappedEPMouth_vs_BestUncappedSameG_RareTargetAcc` | `+0.460833` | `[+0.4140, +0.5077]` | `20/0/0` | `1.91e-06` | `7.63e-06` | **CONFIRMED** |
| `LM-4` | `LM_4_AdaptiveC12Halting_vs_FixedBudgetEqualMeanTicks_CombinedAcc` | `+0.185417` | `[+0.1712, +0.1996]` | `20/0/0` | `1.91e-06` | `7.63e-06` | **CONFIRMED** |

## 2. Eight Strictly Non-Duplicate Secondary Mechanistic Contrasts (Directional BH-FDR `q = 0.05`)

| Rung | Contrast | Mean Diff | 95% t-CI | W/T/L | Raw `p` | BH `q` | Status |
|---|---|---:|---:|---:|---:|---:|---|
| `LM-1` | `S1_LM1_HardOff_vs_Uncentered_FiniteTGradCos` | `+0.153753` | `[+0.1362, +0.1713]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `LM-1` | `S2_LM1_HardOff_vs_StaticOverlay_DetGradCos` | `+0.029470` | `[+0.0267, +0.0322]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `LM-1` | `S3_LM1_Uncentered_vs_Centered_FDError_Beta010` | `+0.082550` | `[+0.0811, +0.0840]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `LM-2` | `S4_LM2_Protected_vs_NaiveDevTuned_StageBCPlasticity` | `+0.271458` | `[+0.2486, +0.2943]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `LM-2` | `S5_LM2_Protected_vs_ReplayMatchedBytes_StageCLearning` | `+0.214583` | `[+0.1877, +0.2415]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `LM-3` | `S6_LM3_CappedEPMouth_vs_FrozenMouth_RareTargetAcc` | `+0.488750` | `[+0.4431, +0.5344]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `LM-3` | `S7_LM3_UncappedSameG_vs_CappedEPMouth_FillerHiddenCaptureNorm` | `+4.286185` | `[+4.2246, +4.3478]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `LM-4` | `S8_LM4_FixedCmin_IndependentRNG_HardMinusEasy_HaltingTicks` | `+28.388542` | `[+27.9505, +28.8266]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |

## 3. Per-Rung Physical Arm Breakdowns & Locked Dev Hyperparameters

### `LM-1` (`LEARNING-1/2` — Centered `+/-beta` Finite-T EP vs. Dev-Tuned Uncentered & Stationary Nonreciprocal Overlay)
- Exact FD Gradcheck (`beta = 0.02`): `min cos(EP_centered, FD_exact) = 0.99999999` (mean `0.99999999`)
- Empirical `O(beta^2)` vs. `O(beta)` Log-Log Slope (`beta in {0.05, 0.10, 0.25, 0.50}`): Centered mean **`2.164`** (min `2.030`) vs. Uncentered mean **`0.905`** (max `0.928`); `err_unc(0.10) / err_cent(0.10)` mean **`23.90x`** (min `15.17x`)
- Locked Dev-Selected `(beta, eta)` (identical 25-point grid for all 3 arms; `StaticOverlay_On` strictly stationary `phase_advance = 0`): `HardOff_CenteredEP = (0.5, 0.45)`, `DevTuned_Uncentered_EP = (1.35, 0.8)`, `StaticOverlay_On = (0.5, 1.3)`

| Arm | Held-Out Test Acc | Held-Out Test MSE | Finite-T Grad Cos | Det. Grad Cos (`beta=0.10`) |
|---|---:|---:|---:|---:|
| `HardOff_CenteredEP` | **`0.7517`** | `0.3870` | `0.4933` | `0.999995` |
| `DevTuned_Uncentered_EP` | **`0.6169`** | `0.4483` | `0.3396` | `0.999993` |
| `StaticOverlay_On` | **`0.5398`** | `0.5317` | `0.4642` | `0.970525` |
| `SignMutation_Null` | **`0.1667`** | `10.9332` | — | — |

### `LM-2` (`LEARNING-3` — Parameter-Matched `W_ear`-Only, Exact `2,048`-Byte Continual EP + Subcritical Hollow + Keyed `SO(64)` Vault)
- Locked Dev-Selected `eta` (ALL learning arms update ONLY `W_ear`, ZERO `1.8x` gain boost!): `Protected_Orth_EP: eta=0.55` (`2,048 B`), `Naive_EP_DevTunedEta: eta=0.015` (`0 B`), `ReplayOnly_MatchedBytes: eta=0.04, rf=0.5` (`2,048 B`), `ReplayOnly_UnlimitedFullBuffer [non-primary 48x upper bound]: eta=0.55, rf=0.5` (`98,304 B`)
- Subcritical Hollow (`j != i`) Inhibition Gate (`mu_recall = -0.25 < 0`, `n_steps = 200` > `adaptive_t_max = 180`): Hollow min rate across `n_act in {1, 2, 8}` = **`1.0000`** vs. Self-Inclusive `d440` Mutant max rate = **`0.0000`** (`max mutant power = 1.50e-03 << 0.25`)
- Haar `Q in SO(64)` Product-Bundle Vault (`min ||Q_true - I||_F = 11.200`, `min ||Q_wrong - Q_true||_F = 11.104`): `max ||v_B - Q_true v_A|| = 3.059e-15`, Continuous Geometric-Keyed Symbolic Lookup under `Q_true` = **`1.0000`** vs. Wrong-Frame `Q_wrong` = **`0.1250`** (mean `0.0125`) vs. `d440` Bit-Packed Mutant = **`0.0000`**

| Arm (`W_ear`-Only Matched) | Aux Bytes | Stage A | Stage B | Stage C | Stage B/C Mean | Harmonic Mean |
|---|---:|---:|---:|---:|---:|---:|
| `Protected_Orth_EP` | `2048` | `0.9667` | `0.9546` | `0.6054` | `0.7800` | **`0.8629`** |
| `Naive_EP_DevTunedEta` | `0` | `0.9875` | `0.7183` | `0.2988` | `0.5085` | **`0.6707`** |
| `ReplayOnly_MatchedBytes` | `2048` | `0.9587` | `0.9296` | `0.3908` | `0.6602` | **`0.7815`** |
| `NoLearning_Frozen` | `0` | `1.0000` | `0.0025` | `0.0004` | `0.0015` | **`0.0029`** |
| `ReplayOnly_UnlimitedFullBuffer` *(non-primary upper bound)* | `98304` | `0.9187` | `0.9621` | `0.6408` | `0.8015` | **`0.8553`** |

### `LM-3` (`MOUTH-1/3` — EP-Legal Physical Mouth Under Zipfian `5x` Recurring-Filler Capture Pressure)
- Exact Mouth FD Gradcheck (`FiniteNudge`, `beta = 0.02`, `g_test = 1.00`): `min cos = 0.99999979`, `SignMutation max cos = -0.99999979`
- Locked Dev-Selected `eta` at `g_test = 1.00` (STRICTLY IDENTICAL `FiniteNudge` weight decay `wd = 1/12` across Capped & Uncapped!): `Capped_EP_Mouth: eta=0.025`, `Uncapped_SameG_IndepTunedEta: eta=0.008`, `DeltaRule_Readout_DevTuned [non-EP supervised ref]: eta=0.07`
- Physical Bounds (`AnswerHomeostasis` `||J[:,k]|| <= 0.36`, `FillerLoop` `g_loop < 0.95`): Capped all satisfied = `True` (`max col = 0.3600`, `max g_loop = 0.8500`), Uncapped (`same g_test`, `same eta`) `min g_loop = 11.12` (mean `13.03 > 1.0`!)

| Arm (`g_test = 1.00`, `5x` Zipfian Filler) | Pre-Adapt D1 | D1 Rare | D2 Rare | D3 Rare | Mean 3-Dom Rare Acc | Filler Hidden `||h_fill||` | Max `g_loop` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Capped_EP_Mouth` | `1.0000` | `0.8971` | `0.7600` | `0.8092` | **`0.8221`** | `0.675` | `0.85` |
| `Uncapped_SameG_MatchedEta` | `1.0000` | `0.5325` | `0.1567` | `0.1875` | **`0.2922`** | `4.961` | `13.03` |
| `Uncapped_SameG_IndepTunedEta` | `1.0000` | `0.9421` | `0.0254` | `0.1154` | **`0.3610`** | `2.541` | `4.50` |
| `Frozen_Mouth` | `1.0000` | `1.0000` | `0.0000` | `0.0000` | **`0.3333`** | `0.487` | `0.26` |
| `PhaseShuffle_Null` | `1.0000` | `0.8117` | `0.0000` | `0.0000` | **`0.2706`** | `0.619` | `0.85` |
| `DeltaRule_Readout_DevTuned` *(non-EP supervised ref)* | `1.0000` | `0.9983` | `0.9979` | `0.9979` | **`0.9981`** | `0.488` | `0.31` |

#### `LM-3` Explicit Matched-`g`, Matched-`eta` Dose-Response Sweep (`g_mouth in {0.36, 0.65, 1.00, 1.40, 1.85}`)

| `g_mouth` | Matched `eta` | Pre-Adapt D1 | Capped Rare Acc | Uncapped Rare Acc | Capped `||h_fill||` | Uncapped `||h_fill||` | Capped `g_loop` | Uncapped `g_loop` |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `0.36` | `0.600` | `1.0000` | **`0.9508`** | `0.4764` | `0.420` | `2.090` | `0.13` | `2.65` |
| `0.65` | `0.070` | `1.0000` | **`0.8489`** | `0.3011` | `0.501` | `4.198` | `0.72` | `7.70` |
| `1.00` | `0.025` | `1.0000` | **`0.8221`** | `0.2922` | `0.675` | `4.961` | `0.85` | `13.03` |
| `1.40` | `0.025` | `1.0000` | **`0.7983`** | `0.2321` | `0.767` | `6.613` | `0.85` | `27.36` |
| `1.85` | `0.008` | `1.0000` | **`0.8228`** | `0.2669` | `0.780` | `5.807` | `0.85` | `21.30` |

### `LM-4` (Equal-Compute-Budget Adaptive Settling Speed-Accuracy Law — Unified 16-Memory Bank)
- Fixed `c_min = 0.80`, strictly independent RNG streams, subcritical `mu_recall = -0.25`, locked dev equal-budget horizon `t_fixed_dev = 63` ticks (`dev mean adaptive = 62.71`)
- Observed Halting Depth: `mean t_easy = 48.27`, `mean t_hard = 76.66`, `min(t_hard - t_easy) = +27.25` ticks (positive on **`20/20`** seeds!), `mean t_adaptive = 62.47` vs. `t_fixed_dev = 63`

| Arm (Unified 16-Memory Bank, 50/50 Easy+Hard) | Easy Acc | Hard Acc | Combined Acc | Mean Ticks |
|---|---:|---:|---:|---:|
| `Adaptive_C12_Halting` | `1.0000` | `1.0000` | **`1.0000`** | `62.47` |
| `FixedBudget_EqualMeanTicks` | `1.0000` | `0.6292` | **`0.8146`** | `63.00` |
| `FixedBudget_ExactSeedMatchedTicks` | `1.0000` | `0.6448` | **`0.8224`** | `62.90` |
| `FixedBudget_tMax_UpperBound` *(2.8x compute upper bound)* | `1.0000` | `0.9969` | **`0.9984`** | `180.00` |

## 4. Empirical Physical-Law Gates (Strictly Falsifiable Physical Checks)

| Empirical Gate | Category | Rule | Observed | Status |
|---|---|---|---|---|
| `lm1_exact_fd_gradcheck_cos_gt_09999` | `ep_physics_check` | `> 0.9999` | `0.99999999` | PASS |
| `lm1_obeta2_vs_obeta_empirical_scaling` | `ep_physics_check` | `slope_c>=1.85 & slope_u<=1.15 & ratio>5` | `sc=2.03,su=0.93,r10=15.2x` | PASS |
| `lm1_sign_mutation_null_fails` | `negative_control` | `max_acc < 0.25` | `0.1667` | PASS |
| `lm2_subcritical_hollow_inhibition_n200_cure` | `hollow_physics_check` | `hollow==1.0 all n & mut==0.0 & p<0.01` | `hol=1.00,mut=0.00,p=1.50e-03` | PASS |
| `lm2_haar_so64_vault_equivariance_and_wrong_frame_control` | `vault_equivariance_check` | `err<1e-12 & Q_true==1.0 & Q_wrong<=0.25 & mut==0.0` | `err=3.06e-15,Qt=1.00,Qw=0.12,mut=0.00` | PASS |
| `lm3_mouth_exact_fd_gradcheck_cos_gt_09999` | `mouth_physics_check` | `cos>0.9999 & sign<-0.999` | `cos=0.99999979,sign=-1.000000` | PASS |
| `lm3_capped_mouth_bounds_and_uncapped_runaway` | `mouth_capture_check` | `cap_ok & cap_gl<0.95 & uncap_gl>1.0` | `ok=True,cap_gl=0.85,unc_min_gl=11.12` | PASS |
| `lm4_adaptive_c12_hard_gt_easy_all_seeds_and_budget_matched` | `adaptive_settling_check` | `min_dt>5 & hard>=0.80 & easy>=0.90 & mean_t<=t_fix+2` | `min_dt=27.25,H=1.000,E=1.000,t=62.47/63` | PASS |

## 5. Deterministic Unit, Construction & Hygiene Checks (Kept Separate from Empirical Gates)

| Unit Check | Category | Rule | Observed | Status |
|---|---|---|---|---|
| `zero_bare_asserts_all_executed_files` | `hygiene` | `== 0` | `0` | PASS |
| `zero_argmax_sort_svd_ast_and_text_in_d442_body` | `body_purity` | `ast==0 & text_argmax==0` | `ast=0,txt=0` | PASS |
| `pure_physics_ast_clean_all_executed_files` | `hygiene` | `== True` | `True` | PASS |
| `live_zero_scipy_ml_autograd_pickle` | `hygiene` | `== True` | `True` | PASS |
| `seed_disjointness_clean` | `custody` | `== True` | `True` | PASS |
| `py_vs_pyo_bit_exact` | `determinism` | `== True` | `True` | PASS |
| `dp_wilcoxon_unit_check_verified` | `numerical_identity` | `== True` | `True` | PASS |
| `body_wire_and_serialization_unit_checks` | `construction` | `== True` | `True` | PASS |
| `lm2_byte_budget_exact_2048_match` | `fairness_invariant` | `prot<=2048 & rep==2048` | `prot=2048,rep_ok=True` | PASS |
| `dev_selected_hyperparams_verified` | `custody` | `== True` | `fd18667f8c08` | PASS |
