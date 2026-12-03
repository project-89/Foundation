# Stage S10-B (`d443_temporal_and_homeostat_integration`) — DEV Report (PASS)

- **Dev Calibration Readiness Verdict:** **`PASS`** *(Exploratory `n = 5` where exact two-sided Wilcoxon `p_min = 2/32 = 0.0625 > 0.05`; Holm/BH confirmatory inference is reserved strictly for sealed fresh `n = 20`)* — Dev Primary Directional Wins `4/4`, Dev Secondary Directional Wins `6/6` (reversals: `0`), Empirical Physical Gates `8/8`, Unit & Construction Checks `12/12`.
- **Timestamp (UTC):** `2026-12-03T11:47:33Z` | **Seeds (`n = 5`):** `44301..44305` | **Wall Time:** `105.28s`
- **Python / NumPy:** `3.11.2` / `2.3.5`
- **Pre-Fresh Lock Verified:** `None` (`0/0`, `lock_sha256 = None`)
- **Locked Dev Grid `selection_sha256`:** `51e7c24efb0cc8ec482ef83ed04050ae56f02bfa7ce000087daedb9b478f4172` (grid wall time: `65.373s`)
- **Bit-Exact `python3 == python3 -O` Parity:** `True`

## 1. Four Primary Confirmatory Contrasts (Holm-Bonferroni `m = 4`, `alpha = 0.05`)

| Rung | Contrast | Mean Diff | 95% t-CI | W/T/L | Raw Exact Wilcoxon `p` | Holm `p_adj` | Verdict |
|---|---|---:|---:|---:|---:|---:|---|
| `TH-1` | `TH_1_CommitSlot_vs_BestBaseline_DelayedCreditAcc` | `+0.369444` | `[+0.1599, +0.5790]` | `5/0/0` | `0.06250` | `0.25000` | DEV_PASS (5/5) |
| `TH-2` | `TH_2_TwoHopCommitSlot_vs_BestBaseline_CompositionalAcc` | `+0.401250` | `[+0.3331, +0.4694]` | `5/0/0` | `0.06250` | `0.25000` | DEV_PASS (5/5) |
| `TH-3` | `TH_3_EndogenousC4_vs_BestStatic_Factorial2x3ScaleTransfer` | `+0.458333` | `[+0.4265, +0.4902]` | `5/0/0` | `0.06250` | `0.25000` | DEV_PASS (5/5) |
| `TH-4` | `TH_4_EndogenousMultiphase_vs_BestStaticPhase_JointLifeScore` | `+0.238542` | `[+0.1877, +0.2893]` | `5/0/0` | `0.06250` | `0.25000` | DEV_PASS (5/5) |

## 2. Six Strictly Non-Duplicate Secondary Mechanistic Contrasts (Directional BH-FDR `m = 6`, `q = 0.05`)

| Rung | Contrast | Mean Diff | 95% t-CI | W/T/L | Raw `p` | BH `q` | Status |
|---|---|---:|---:|---:|---:|---:|---|
| `TH-1` | `S1_TH1_NoisyGateCommitSlot_vs_TrueEMA_Lag32Acc` | `+0.453333` | `[+0.3290, +0.5776]` | `5/0/0` | `0.06250` | `0.06250` | `DEV_PASS (5/5)` |
| `TH-1` | `S2_TH1_CommitSlot_vs_TrueEMA_Lag32Acc` | `+0.433333` | `[+0.2144, +0.6522]` | `5/0/0` | `0.06250` | `0.06250` | `DEV_PASS (5/5)` |
| `TH-2` | `S3_TH2_TwoHopCommitSlot_vs_SingleCueMarginalCeiling050` | `+0.496250` | `[+0.4858, +0.5067]` | `5/0/0` | `0.06250` | `0.06250` | `DEV_PASS (5/5)` |
| `TH-3` | `S4_TH3_EndogenousC4_vs_BestStatic_HeldOutScaleM256` | `+0.441667` | `[+0.4238, +0.4595]` | `5/0/0` | `0.06250` | `0.06250` | `DEV_PASS (5/5)` |
| `TH-3` | `S5_TH3_EndogenousC4_vs_BestStatic_WorstCellMinRegime` | `+0.975000` | `[+0.9534, +0.9966]` | `5/0/0` | `0.06250` | `0.06250` | `DEV_PASS (5/5)` |
| `TH-4` | `S6_TH4_EndogenousMultiphase_vs_AlwaysHot_FinalDay1Retention` | `+0.656250` | `[+0.5653, +0.7472]` | `5/0/0` | `0.06250` | `0.06250` | `DEV_PASS (5/5)` |

## 3. Per-Rung Physical Arm Breakdowns & Locked Dev Hyperparameters

### `TH-1` (`TEMPORAL-1/2` — Shared-Ear Endogenous-Gate Commit-Slot Delayed Credit Across Pre- & Post-Distractors)
- All arms share the exact same `64`-D `W_ear` input map (`pre_dist = 8`, cue + action at `t = 0`, `post_dist = L in {8, 16, 32}`, delayed scalar `r_L in {+1, -1}` ONLY at `t = L`).
- Locked Dev Hyperparameters (`60`-pt `(rho, eta)` grid for `TrueEMA_DevGridWinner`): `CommitSlot_Elig_EP: eta=90.0`, `TrueEMA_DevGridWinner: rho=0.999, eta=32.0`, `OneStep_Elig_Null: eta=2.0`, `NullBroadcast_GlobalScalar: eta=90.0`, `ShuffledOutcome_Null: eta=90.0`, `BPTT_Oracle_Ref [reverse-mode ceiling]: eta=90.0`.
- Endogenous Salience Gate (ZERO oracle `write_gate` flag!): Standard stream `prec=0.9902, rec=0.9980, F1=0.9940` | Noisy-Gate Stress (`S1`, `L=32`): `prec=0.8273, rec=0.9040, F1=0.8636`.

| Arm (`TH-1` Shared 64-D Ear) | `L = 8` | `L = 16` | `L = 32` | Mean (`L in {8,16,32}`) |
|---|---:|---:|---:|---:|
| `CommitSlot_Elig_EP` | `1.0000` | `1.0000` | `0.9950` | **`0.9983`** |
| `TrueEMA_DevGridWinner` | `0.6817` | `0.6433` | `0.5617` | **`0.6289`** |
| `OneStep_Elig_Null` | `0.2800` | `0.2950` | `0.3017` | **`0.2922`** |
| `NullBroadcast_GlobalScalar` | `0.2233` | `0.2583` | `0.2333` | **`0.2383`** |
| `ShuffledOutcome_Null` | `0.3017` | `0.3500` | `0.3383` | **`0.3300`** |
| `BPTT_Oracle_Ref` *(non-local reverse-mode ceiling)* | `1.0000` | `1.0000` | `1.0000` | **`1.0000`** |
| `CommitSlot_NoisyGate_L32` *(S1 noisy stream, F1=0.864)* | — | — | **`0.9750`** | — |
| `TrueEMA_NoisyStream_L32` *(S1 matched noisy stream)* | — | — | `0.5217` | — |

### `TH-2` (`TEMPORAL-3` — 2-Hop Non-Abelian XOR Compositional Delayed Credit)
- Episode: `pre_dist=4 -> Cue_1 in {A,B} -> mid_dist=8 -> Cue_2 in {X,Y} -> post_dist=8 -> r_18`. Exact `0.50` single-cue marginal XOR ceiling.
- Locked Dev Hyperparameters (`100`-pt 3D `(rho_s, rho_e, eta)` grid for `TrueEMA_2Hop_DevGridWinner`): `TwoHop_CommitSlot_Elig: eta=10.0`, `TrueEMA_2Hop_DevGridWinner: rho_s=0.99, rho_e=0.96, eta=200.0`, `OneStep_Elig_2Hop: eta=0.5`, `BPTT_2Hop_Oracle_Ref [reverse-mode ceiling]: eta=10.0`.
- Endogenous 2-Hop Gates (`TwoHop_CommitSlot_Elig`): `w1_prec=0.9975, w1_rec=1.0000, w2_prec=0.9988, w2_rec=0.9962`.

| Arm (`TH-2` 2-Hop XOR Delayed Credit) | Held-Out Test Acc | Margin Over `0.50` Ceiling |
|---|---:|---:|
| `TwoHop_CommitSlot_Elig` | **`0.9962`** | `+0.4962` |
| `TrueEMA_2Hop_DevGridWinner` | **`0.5525`** | `+0.0525` |
| `OneStep_Elig_2Hop` | **`0.5112`** | `+0.0112` |
| `OpenLoop_NoCredit_Null` | **`0.4450`** | `-0.0550` |
| `BPTT_2Hop_Oracle_Ref` *(non-local reverse-mode ceiling)* | **`0.9975`** | `+0.4975` |

### `TH-3` (`HOMEOSTAT-2` — True `2x3` Factorial Occupancy × Regime Selector & `M = 64 -> 256` Scale Transfer)
- `select_homeo_point(R, nov)` accepts ONLY `(R, nov)` (ZERO occupancy, ZERO regime argument!). Locked strictly on `DEV_SEEDS` (`M = 64`, `49`-pt `7x7` `(T, h_bar)` grid), applied with ZERO retuning to `M = 256` (`4x` scale transfer)!
- Locked `BestStatic_DevGridWinner`: `(T=0.28, h_bar=0.84)` (dev 6-cell mean `0.5354`).
- Locked `Endogenous_C4_Selector`: `R_thresh=0.5617`, `nov_thresh=0.2480`, `Cold=(0.02, 0.16)`, `Crit=(0.02, 0.72)`, `Hot=(0.45, 0.84)`.
- Endogenous Regime Classification Accuracy (ZERO occupancy input): `M=64: 1.0000` | `M=256 (zero retuning): 1.0000` | Oracle Capture Ratio: **`1.0035`**.

| Arm (`TH-3` 2x3 Factorial) | `M = 64` | `M = 256` (0-retune) | Joint Mean | `occ = 0.25` | `occ = 0.75` | Min 6-Cell (Joint) |
|---|---:|---:|---:|---:|---:|---:|
| `Endogenous_C4_Selector` | `0.9944` | `0.9944` | **`0.9944`** | `0.9972` | `0.9917` | `0.9750` |
| `BestStatic_DevGridWinner` | `0.5194` | `0.5528` | **`0.5361`** | `0.5528` | `0.5194` | `0.0000` |
| `OracleRegime_UpperBound` *(oracle ceiling)* | `0.9847` | `0.9972` | **`0.9910`** | `0.9903` | `0.9917` | `0.9667` |

#### `TH-3` Full 6-Cell Breakdown (`occ in {0.25, 0.75}` × `{Cold, Crit, Hot}` at `M = 64` and `M = 256`)

| Scale | Cell (`occ` × Regime) | `Endogenous_C4` | `BestStatic` | `OracleRegime` | Probe `R` | Probe `nov` |
|---|---|---:|---:|---:|---:|---:|
| `M64` | `occ25_Cold_Consolidation` | **`1.0000`** | `0.0000` | `1.0000` | `0.978` | `0.012` |
| `M64` | `occ25_Critical_Recall` | **`1.0000`** | `0.6833` | `0.9917` | `0.159` | `0.013` |
| `M64` | `occ25_Hot_Exploration` | **`0.9917`** | `0.9250` | `0.9667` | `0.138` | `0.541` |
| `M64` | `occ75_Cold_Consolidation` | **`1.0000`** | `0.0000` | `1.0000` | `0.978` | `0.012` |
| `M64` | `occ75_Critical_Recall` | **`1.0000`** | `0.6583` | `0.9833` | `0.140` | `0.013` |
| `M64` | `occ75_Hot_Exploration` | **`0.9750`** | `0.8500` | `0.9667` | `0.146` | `0.418` |
| `M256` | `occ25_Cold_Consolidation` | **`1.0000`** | `0.0000` | `1.0000` | `0.977` | `0.012` |
| `M256` | `occ25_Critical_Recall` | **`0.9917`** | `0.7083` | `1.0000` | `0.068` | `0.014` |
| `M256` | `occ25_Hot_Exploration` | **`1.0000`** | `1.0000` | `0.9833` | `0.069` | `0.395` |
| `M256` | `occ75_Cold_Consolidation` | **`1.0000`** | `0.0083` | `1.0000` | `0.977` | `0.012` |
| `M256` | `occ75_Critical_Recall` | **`0.9750`** | `0.6667` | `1.0000` | `0.067` | `0.014` |
| `M256` | `occ75_Hot_Exploration` | **`1.0000`** | `0.9333` | `1.0000` | `0.070` | `0.333` |

### `TH-4` (`HOMEOSTAT-3` — Non-Destructive Multiphase Switching Across `Cold -> Crit -> Hot -> Cold` × 2 With Live `SO(64)` Wire & Live Writes)
- Locked Dev-Tuned Static Phase Arms: `AlwaysCold=(0.02, 0.48)`, `AlwaysCritical=(0.02, 0.72)`, `AlwaysHot=(0.45, 0.84)`.
- Live `SO(64)` Wire Verification (`Endogenous_Multiphase_Switching`): `steps = 8.0`, `min ||Q - I||_F = 9.111 > 8.0`, `max I_outer drift = 0.00e+00`, `live Day-2 writes = 12.0`, `max h_bar = 0.8400 <= 0.96`, `max col norm = 1.0000 <= 1.05`.

| Arm (`TH-4` 2-Cycle Live Multiphase Life) | Multiphase Utility | Final Day-1 Retention | Joint Life Score | Live Day-2 Writes |
|---|---:|---:|---:|---:|
| `Endogenous_Multiphase_Switching` | `0.9917` | `1.0000` | **`0.9958`** | `12.0` |
| `AlwaysCold_DevTuned` | `0.5146` | `1.0000` | **`0.7573`** | `0.0` |
| `AlwaysCritical_DevTuned` | `0.2500` | `1.0000` | **`0.6250`** | `0.0` |
| `AlwaysHot_DevTuned` | `0.4125` | `0.3438` | **`0.3781`** | `12.0` |
| `AbruptReset_NoHomeostat_Null` | `0.9917` | `0.2500` | **`0.6208`** | `12.0` |

## 4. Empirical Physical-Law Gates (Strictly Falsifiable Empirical Checks)

| Empirical Gate | Category | Rule | Observed | Status |
|---|---|---|---|---|
| `th1_endogenous_gate_and_delayed_credit_vs_nulls` | `temporal_credit` | `prec>=0.90 & rec>=0.90 & commit>=0.80 & nulls<=0.38` | `p=0.990,r=0.998,c=0.998,null=0.330` | PASS |
| `th1_noisy_gate_imperfect_f1_still_beats_true_ema` | `temporal_robustness` | `f1<0.97 & mean_diff>0.15 & wins>=0.90*n` | `f1=0.864,diff=+0.453,wins=5/5` | PASS |
| `th2_twohop_xor_escapes_marginal_ceiling_and_nulls` | `temporal_2hop` | `twohop>=0.80 & onestep<=0.58 & openloop<=0.58` | `2h=0.996,1s=0.511,ol=0.445` | PASS |
| `th3_endogenous_beats_beststatic_all_4_occ_and_scale_slices` | `homeostat_factorial` | `occ25>+0.20 & occ75>+0.20 & M64>+0.20 & M256>+0.20` | `o25=+0.444,o75=+0.472,m64=+0.475,m256=+0.442` | PASS |
| `th3_endogenous_no_cell_collapse_and_near_oracle` | `homeostat_transfer` | `min6_M64>=0.75 & min6_M256>=0.75 & oracle_ratio>=0.92` | `min64=0.975,min256=0.975,orac=1.004` | PASS |
| `th3_beststatic_demonstrates_3way_tradeoff_ceiling` | `homeostat_impossibility` | `min_reg<0.30 & max_reg>=0.75 & mean<=0.62` | `minR=0.000,maxR=0.887,mean=0.536` | PASS |
| `th4_live_multiphase_utility_retention_and_abrupt_null` | `homeostat_switching` | `util>=0.85 & ret>=0.80 & abrupt_ret<=0.48` | `util=0.992,ret=1.000,abr=0.250` | PASS |
| `th4_endogenous_beats_all_3_static_phases_and_hot_erodes` | `homeostat_switching` | `min_margin>+0.10 & hot_ret<endo_ret-0.15` | `minM=+0.239,hotDrop=+0.656` | PASS |

## 5. Deterministic Unit, Construction & Hygiene Checks (Strictly Separate from Empirical Gates)

| Unit Check | Category | Rule | Observed | Status |
|---|---|---|---|---|
| `zero_bare_asserts_all_executed_files` | `hygiene` | `== 0` | `0` | PASS |
| `zero_forbidden_ast_and_argmax_text_in_d443_body` | `body_purity` | `ast==0 & text_argmax==0` | `ast=0,txt=0` | PASS |
| `pure_physics_ast_clean_all_executed_files` | `hygiene` | `== True` | `True` | PASS |
| `live_evaluate_single_seed_zero_pickle_and_banned` | `hygiene` | `== True` | `True` | PASS |
| `seed_disjointness_clean_d400_to_d442` | `custody` | `== True` | `True` | PASS |
| `py_vs_pyo_bit_exact` | `determinism` | `== True` | `True` | PASS |
| `dp_wilcoxon_unit_check_verified` | `numerical_identity` | `== True` | `True` | PASS |
| `so64_wire_givens_householder_orth_det_and_i_outer_inv` | `construction` | `orth<1e-12 & |det-1|<1e-12 & nonid>8 & drift==0` | `orth=1.1e-14,det=1.000000000000,nid=9.11,drift=0.0e+00` | PASS |
| `temporal1_single_step_ep_fd_gradcheck_cos_ge_0999999` | `analytic_ep` | `ep_cos>=0.999999 & bptt_cos>=0.999999` | `ep=1.000000000,bptt=1.000000000,rel=1.54e-08` | PASS |
| `c4_selector_zero_occupancy_and_regime_signature` | `construction` | `params==(R,nov,selector_params)` | `R,nov,selector_params` | PASS |
| `answer_homeostasis_and_satcap_bounds_invariant` | `construction` | `col<=1.05 & hbar<=0.96` | `col=1.0000,hbar=0.8400` | PASS |
| `dev_selected_hyperparams_selection_sha256_verified` | `custody` | `recomputed_sha256 == selection_sha256` | `51e7c24efb0c==51e7c24efb0c` | PASS |
