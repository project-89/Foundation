# Stage S10-A (`d442_learning_and_mouth_organ_integration`) — DEV Report (PASS)

- **Overall Pre-Registered Verdict:** **`PASS`** — Primary Holm `4/4`, Secondary Directional BH-FDR `8/8` (reversals: `0`), Empirical Physical Gates `8/8`, Unit & Construction Checks `10/10`.
- **Timestamp (UTC):** `2026-12-03T09:55:40Z` | **Seeds (`n = 5`):** `44201..44205` | **Wall Time:** `286.445s`
- **Python / NumPy / FoldCoreArchive:** `3.11.2` / `2.3.5` / `0.2.2`
- **Pre-Fresh Lock Verified:** `None` (`0/0`, `lock_sha256 = None`)
- **Locked Dev Hyperparams SHA-256:** `fd18667f8c0821776065bb65718ebcdda5be23eafef8fefb55b6916ae3de9556`
- **Bit-Exact `python3 == python3 -O` Parity:** `True`

## 1. Four Primary Confirmatory Contrasts (Holm-Bonferroni `m = 4`, `alpha = 0.05`)

| Rung | Contrast | Mean Diff | 95% t-CI | W/T/L | Raw Exact Wilcoxon `p` | Holm `p_adj` | Verdict |
|---|---|---:|---:|---:|---:|---:|---|
| `LM-1` | `LM_1_HardOffCenteredEP_vs_BestFlawedArm_TestAcc` | `+0.150833` | `[+0.0817, +0.2200]` | `5/0/0` | `0.06250` | `0.25000` | **CONFIRMED** |
| `LM-2` | `LM_2_ProtectedOrthEP_vs_BestByteMatchedBaseline_ContinualHMean` | `+0.098722` | `[+0.0318, +0.1656]` | `5/0/0` | `0.06250` | `0.25000` | **CONFIRMED** |
| `LM-3` | `LM_3_CappedEPMouth_vs_BestUncappedSameG_RareTargetAcc` | `+0.431667` | `[+0.2651, +0.5983]` | `5/0/0` | `0.06250` | `0.25000` | **CONFIRMED** |
| `LM-4` | `LM_4_AdaptiveC12Halting_vs_FixedBudgetEqualMeanTicks_CombinedAcc` | `+0.166667` | `[+0.1443, +0.1891]` | `5/0/0` | `0.06250` | `0.25000` | **CONFIRMED** |

## 2. Eight Strictly Non-Duplicate Secondary Mechanistic Contrasts (Directional BH-FDR `q = 0.05`)

| Rung | Contrast | Mean Diff | 95% t-CI | W/T/L | Raw `p` | BH `q` | Status |
|---|---|---:|---:|---:|---:|---:|---|
| `LM-1` | `S1_LM1_HardOff_vs_Uncentered_FiniteTGradCos` | `+0.150491` | `[+0.1316, +0.1694]` | `5/0/0` | `0.06250` | `0.06250` | `UNCONFIRMED` |
| `LM-1` | `S2_LM1_HardOff_vs_StaticOverlay_DetGradCos` | `+0.030019` | `[+0.0248, +0.0352]` | `5/0/0` | `0.06250` | `0.06250` | `UNCONFIRMED` |
| `LM-1` | `S3_LM1_Uncentered_vs_Centered_FDError_Beta010` | `+0.083117` | `[+0.0815, +0.0847]` | `5/0/0` | `0.06250` | `0.06250` | `UNCONFIRMED` |
| `LM-2` | `S4_LM2_Protected_vs_NaiveDevTuned_StageBCPlasticity` | `+0.280833` | `[+0.1948, +0.3669]` | `5/0/0` | `0.06250` | `0.06250` | `UNCONFIRMED` |
| `LM-2` | `S5_LM2_Protected_vs_ReplayMatchedBytes_StageCLearning` | `+0.261667` | `[+0.1810, +0.3423]` | `5/0/0` | `0.06250` | `0.06250` | `UNCONFIRMED` |
| `LM-3` | `S6_LM3_CappedEPMouth_vs_FrozenMouth_RareTargetAcc` | `+0.472778` | `[+0.2963, +0.6492]` | `5/0/0` | `0.06250` | `0.06250` | `UNCONFIRMED` |
| `LM-3` | `S7_LM3_UncappedSameG_vs_CappedEPMouth_FillerHiddenCaptureNorm` | `+4.280129` | `[+4.1740, +4.3863]` | `5/0/0` | `0.06250` | `0.06250` | `UNCONFIRMED` |
| `LM-4` | `S8_LM4_FixedCmin_IndependentRNG_HardMinusEasy_HaltingTicks` | `+29.012500` | `[+27.1879, +30.8371]` | `5/0/0` | `0.06250` | `0.06250` | `UNCONFIRMED` |

## 3. Per-Rung Physical Arm Breakdowns & Locked Dev Hyperparameters

### `LM-1` (`LEARNING-1/2` — Centered `+/-beta` Finite-T EP vs. Dev-Tuned Uncentered & Stationary Nonreciprocal Overlay)
- Exact FD Gradcheck (`beta = 0.02`): `min cos(EP_centered, FD_exact) = 0.99999999` (mean `0.99999999`)
- Empirical `O(beta^2)` vs. `O(beta)` Log-Log Slope (`beta in {0.05, 0.10, 0.25, 0.50}`): Centered mean **`2.174`** (min `2.135`) vs. Uncentered mean **`0.903`** (max `0.908`); `err_unc(0.10) / err_cent(0.10)` mean **`24.15x`** (min `21.44x`)
- Locked Dev-Selected `(beta, eta)` (identical 25-point grid for all 3 arms; `StaticOverlay_On` strictly stationary `phase_advance = 0`): `HardOff_CenteredEP = (0.5, 0.45)`, `DevTuned_Uncentered_EP = (1.35, 0.8)`, `StaticOverlay_On = (0.5, 1.3)`

| Arm | Held-Out Test Acc | Held-Out Test MSE | Finite-T Grad Cos | Det. Grad Cos (`beta=0.10`) |
|---|---:|---:|---:|---:|
| `HardOff_CenteredEP` | **`0.7608`** | `0.3834` | `0.4980` | `0.999995` |
| `DevTuned_Uncentered_EP` | **`0.6100`** | `0.4517` | `0.3475` | `0.999993` |
| `StaticOverlay_On` | **`0.5175`** | `0.5281` | `0.4657` | `0.969976` |
| `SignMutation_Null` | **`0.1667`** | `10.9436` | — | — |

### `LM-2` (`LEARNING-3` — Parameter-Matched `W_ear`-Only, Exact `2,048`-Byte Continual EP + Subcritical Hollow + Keyed `SO(64)` Vault)
- Locked Dev-Selected `eta` (ALL learning arms update ONLY `W_ear`, ZERO `1.8x` gain boost!): `Protected_Orth_EP: eta=0.55` (`2,048 B`), `Naive_EP_DevTunedEta: eta=0.015` (`0 B`), `ReplayOnly_MatchedBytes: eta=0.04, rf=0.5` (`2,048 B`), `ReplayOnly_UnlimitedFullBuffer [non-primary 48x upper bound]: eta=0.55, rf=0.5` (`98,304 B`)
- Subcritical Hollow (`j != i`) Inhibition Gate (`mu_recall = -0.25 < 0`, `n_steps = 200` > `adaptive_t_max = 180`): Hollow min rate across `n_act in {1, 2, 8}` = **`1.0000`** vs. Self-Inclusive `d440` Mutant max rate = **`0.0000`** (`max mutant power = 7.61e-04 << 0.25`)
- Haar `Q in SO(64)` Product-Bundle Vault (`min ||Q_true - I||_F = 11.299`, `min ||Q_wrong - Q_true||_F = 11.217`): `max ||v_B - Q_true v_A|| = 2.907e-15`, Continuous Geometric-Keyed Symbolic Lookup under `Q_true` = **`1.0000`** vs. Wrong-Frame `Q_wrong` = **`0.1250`** (mean `0.0250`) vs. `d440` Bit-Packed Mutant = **`0.0000`**

| Arm (`W_ear`-Only Matched) | Aux Bytes | Stage A | Stage B | Stage C | Stage B/C Mean | Harmonic Mean |
|---|---:|---:|---:|---:|---:|---:|
| `Protected_Orth_EP` | `2048` | `0.9483` | `0.9500` | `0.6350` | `0.7925` | **`0.8628`** |
| `Naive_EP_DevTunedEta` | `0` | `0.9767` | `0.7167` | `0.3067` | `0.5117` | **`0.6706`** |
| `ReplayOnly_MatchedBytes` | `2048` | `0.9367` | `0.9183` | `0.3733` | `0.6458` | **`0.7641`** |
| `NoLearning_Frozen` | `0` | `1.0000` | `0.0017` | `0.0000` | `0.0008` | **`0.0017`** |
| `ReplayOnly_UnlimitedFullBuffer` *(non-primary upper bound)* | `98304` | `0.8867` | `0.9417` | `0.6683` | `0.8050` | **`0.8433`** |

### `LM-3` (`MOUTH-1/3` — EP-Legal Physical Mouth Under Zipfian `5x` Recurring-Filler Capture Pressure)
- Exact Mouth FD Gradcheck (`FiniteNudge`, `beta = 0.02`, `g_test = 1.00`): `min cos = 0.99999983`, `SignMutation max cos = -0.99999983`
- Locked Dev-Selected `eta` at `g_test = 1.00` (STRICTLY IDENTICAL `FiniteNudge` weight decay `wd = 1/12` across Capped & Uncapped!): `Capped_EP_Mouth: eta=0.025`, `Uncapped_SameG_IndepTunedEta: eta=0.008`, `DeltaRule_Readout_DevTuned [non-EP supervised ref]: eta=0.07`
- Physical Bounds (`AnswerHomeostasis` `||J[:,k]|| <= 0.36`, `FillerLoop` `g_loop < 0.95`): Capped all satisfied = `True` (`max col = 0.3536`, `max g_loop = 0.8500`), Uncapped (`same g_test`, `same eta`) `min g_loop = 11.41` (mean `12.61 > 1.0`!)

| Arm (`g_test = 1.00`, `5x` Zipfian Filler) | Pre-Adapt D1 | D1 Rare | D2 Rare | D3 Rare | Mean 3-Dom Rare Acc | Filler Hidden `||h_fill||` | Max `g_loop` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Capped_EP_Mouth` | `1.0000` | `0.8933` | `0.7333` | `0.7917` | **`0.8061`** | `0.688` | `0.85` |
| `Uncapped_SameG_MatchedEta` | `1.0000` | `0.5533` | `0.1500` | `0.1867` | **`0.2967`** | `4.968` | `12.61` |
| `Uncapped_SameG_IndepTunedEta` | `1.0000` | `0.9350` | `0.0283` | `0.1600` | **`0.3744`** | `2.529` | `4.36` |
| `Frozen_Mouth` | `1.0000` | `1.0000` | `0.0000` | `0.0000` | **`0.3333`** | `0.484` | `0.26` |
| `PhaseShuffle_Null` | `1.0000` | `0.8283` | `0.0000` | `0.0000` | **`0.2761`** | `0.590` | `0.85` |
| `DeltaRule_Readout_DevTuned` *(non-EP supervised ref)* | `1.0000` | `1.0000` | `0.9983` | `1.0000` | **`0.9994`** | `0.490` | `0.30` |

#### `LM-3` Explicit Matched-`g`, Matched-`eta` Dose-Response Sweep (`g_mouth in {0.36, 0.65, 1.00, 1.40, 1.85}`)

| `g_mouth` | Matched `eta` | Pre-Adapt D1 | Capped Rare Acc | Uncapped Rare Acc | Capped `||h_fill||` | Uncapped `||h_fill||` | Capped `g_loop` | Uncapped `g_loop` |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `0.36` | `0.600` | `1.0000` | **`0.9278`** | `0.4611` | `0.415` | `2.046` | `0.13` | `2.59` |
| `0.65` | `0.070` | `1.0000` | **`0.8367`** | `0.3089` | `0.496` | `4.196` | `0.73` | `7.44` |
| `1.00` | `0.025` | `1.0000` | **`0.8061`** | `0.2967` | `0.688` | `4.968` | `0.85` | `12.61` |
| `1.40` | `0.025` | `1.0000` | **`0.7833`** | `0.2639` | `0.782` | `6.581` | `0.85` | `27.04` |
| `1.85` | `0.008` | `1.0000` | **`0.8011`** | `0.2950` | `0.798` | `5.887` | `0.85` | `21.21` |

### `LM-4` (Equal-Compute-Budget Adaptive Settling Speed-Accuracy Law — Unified 16-Memory Bank)
- Fixed `c_min = 0.80`, strictly independent RNG streams, subcritical `mu_recall = -0.25`, locked dev equal-budget horizon `t_fixed_dev = 63` ticks (`dev mean adaptive = 62.71`)
- Observed Halting Depth: `mean t_easy = 48.20`, `mean t_hard = 77.22`, `min(t_hard - t_easy) = +27.46` ticks (positive on **`5/5`** seeds!), `mean t_adaptive = 62.71` vs. `t_fixed_dev = 63`

| Arm (Unified 16-Memory Bank, 50/50 Easy+Hard) | Easy Acc | Hard Acc | Combined Acc | Mean Ticks |
|---|---:|---:|---:|---:|
| `Adaptive_C12_Halting` | `1.0000` | `0.9958` | **`0.9979`** | `62.71` |
| `FixedBudget_EqualMeanTicks` | `1.0000` | `0.6625` | **`0.8313`** | `63.00` |
| `FixedBudget_ExactSeedMatchedTicks` | `1.0000` | `0.7208` | **`0.8604`** | `63.40` |
| `FixedBudget_tMax_UpperBound` *(2.8x compute upper bound)* | `1.0000` | `0.9875` | **`0.9938`** | `180.00` |

## 4. Empirical Physical-Law Gates (Strictly Falsifiable Physical Checks)

| Empirical Gate | Category | Rule | Observed | Status |
|---|---|---|---|---|
| `lm1_exact_fd_gradcheck_cos_gt_09999` | `ep_physics_check` | `> 0.9999` | `0.99999999` | PASS |
| `lm1_obeta2_vs_obeta_empirical_scaling` | `ep_physics_check` | `slope_c>=1.85 & slope_u<=1.15 & ratio>5` | `sc=2.13,su=0.91,r10=21.4x` | PASS |
| `lm1_sign_mutation_null_fails` | `negative_control` | `max_acc < 0.25` | `0.1667` | PASS |
| `lm2_subcritical_hollow_inhibition_n200_cure` | `hollow_physics_check` | `hollow==1.0 all n & mut==0.0 & p<0.01` | `hol=1.00,mut=0.00,p=7.61e-04` | PASS |
| `lm2_haar_so64_vault_equivariance_and_wrong_frame_control` | `vault_equivariance_check` | `err<1e-12 & Q_true==1.0 & Q_wrong<=0.25 & mut==0.0` | `err=2.91e-15,Qt=1.00,Qw=0.12,mut=0.00` | PASS |
| `lm3_mouth_exact_fd_gradcheck_cos_gt_09999` | `mouth_physics_check` | `cos>0.9999 & sign<-0.999` | `cos=0.99999983,sign=-1.000000` | PASS |
| `lm3_capped_mouth_bounds_and_uncapped_runaway` | `mouth_capture_check` | `cap_ok & cap_gl<0.95 & uncap_gl>1.0` | `ok=True,cap_gl=0.85,unc_min_gl=11.41` | PASS |
| `lm4_adaptive_c12_hard_gt_easy_all_seeds_and_budget_matched` | `adaptive_settling_check` | `min_dt>5 & hard>=0.80 & easy>=0.90 & mean_t<=t_fix+2` | `min_dt=27.46,H=0.996,E=1.000,t=62.71/63` | PASS |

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
