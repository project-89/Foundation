# Stage S10-B (`d443_temporal_and_homeostat_integration`) — FRESH Report (PASS)

- **Overall Pre-Registered Confirmatory Verdict:** **`PASS`** — Primary Holm `4/4` (`alpha = 0.05`), Secondary Directional BH-FDR `6/6` (`q = 0.05`, reversals: `0`), Empirical Physical Gates `8/8`, Unit & Construction Checks `12/12`.
- **Timestamp (UTC):** `2026-12-03T11:49:50Z` | **Seeds (`n = 20`):** `44311..44330` | **Wall Time:** `54.134s`
- **Python / NumPy:** `3.11.2` / `2.3.5`
- **Pre-Fresh Lock Verified:** `True` (`11/11`, `lock_sha256 = 56f2572af9479ec7aae95301d3248b0c266d01274a3ff581d2537812de391d83`)
- **Locked Dev Grid `selection_sha256`:** `51e7c24efb0cc8ec482ef83ed04050ae56f02bfa7ce000087daedb9b478f4172` (grid wall time: `65.373s`)
- **Bit-Exact `python3 == python3 -O` Parity:** `True`

## 1. Four Primary Confirmatory Contrasts (Holm-Bonferroni `m = 4`, `alpha = 0.05`)

| Rung | Contrast | Mean Diff | 95% t-CI | W/T/L | Raw Exact Wilcoxon `p` | Holm `p_adj` | Verdict |
|---|---|---:|---:|---:|---:|---:|---|
| `TH-1` | `TH_1_CommitSlot_vs_BestBaseline_DelayedCreditAcc` | `+0.384028` | `[+0.3257, +0.4424]` | `20/0/0` | `1.91e-06` | `7.63e-06` | **CONFIRMED** |
| `TH-2` | `TH_2_TwoHopCommitSlot_vs_BestBaseline_CompositionalAcc` | `+0.310312` | `[+0.2565, +0.3641]` | `20/0/0` | `1.91e-06` | `7.63e-06` | **CONFIRMED** |
| `TH-3` | `TH_3_EndogenousC4_vs_BestStatic_Factorial2x3ScaleTransfer` | `+0.452778` | `[+0.4410, +0.4646]` | `20/0/0` | `1.91e-06` | `7.63e-06` | **CONFIRMED** |
| `TH-4` | `TH_4_EndogenousMultiphase_vs_BestStaticPhase_JointLifeScore` | `+0.240885` | `[+0.2316, +0.2502]` | `20/0/0` | `1.91e-06` | `7.63e-06` | **CONFIRMED** |

## 2. Six Strictly Non-Duplicate Secondary Mechanistic Contrasts (Directional BH-FDR `m = 6`, `q = 0.05`)

| Rung | Contrast | Mean Diff | 95% t-CI | W/T/L | Raw `p` | BH `q` | Status |
|---|---|---:|---:|---:|---:|---:|---|
| `TH-1` | `S1_TH1_NoisyGateCommitSlot_vs_TrueEMA_Lag32Acc` | `+0.337917` | `[+0.2490, +0.4269]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `TH-1` | `S2_TH1_CommitSlot_vs_TrueEMA_Lag32Acc` | `+0.394583` | `[+0.3051, +0.4841]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `TH-2` | `S3_TH2_TwoHopCommitSlot_vs_SingleCueMarginalCeiling050` | `+0.450938` | `[+0.4052, +0.4967]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `TH-3` | `S4_TH3_EndogenousC4_vs_BestStatic_HeldOutScaleM256` | `+0.449653` | `[+0.4374, +0.4619]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `TH-3` | `S5_TH3_EndogenousC4_vs_BestStatic_WorstCellMinRegime` | `+0.947917` | `[+0.9336, +0.9622]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `TH-4` | `S6_TH4_EndogenousMultiphase_vs_AlwaysHot_FinalDay1Retention` | `+0.693750` | `[+0.6441, +0.7434]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |

## 3. Per-Rung Physical Arm Breakdowns & Locked Dev Hyperparameters

### `TH-1` (`TEMPORAL-1/2` — Shared-Ear Endogenous-Gate Commit-Slot Delayed Credit Across Pre- & Post-Distractors)
- All arms share the exact same `64`-D `W_ear` input map (`pre_dist = 8`, cue + action at `t = 0`, `post_dist = L in {8, 16, 32}`, delayed scalar `r_L in {+1, -1}` ONLY at `t = L`).
- Locked Dev Hyperparameters (`60`-pt `(rho, eta)` grid for `TrueEMA_DevGridWinner`): `CommitSlot_Elig_EP: eta=90.0`, `TrueEMA_DevGridWinner: rho=0.999, eta=32.0`, `OneStep_Elig_Null: eta=2.0`, `NullBroadcast_GlobalScalar: eta=90.0`, `ShuffledOutcome_Null: eta=90.0`, `BPTT_Oracle_Ref [reverse-mode ceiling]: eta=90.0`.
- Endogenous Salience Gate (ZERO oracle `write_gate` flag!): Standard stream `prec=0.9913, rec=0.9997, F1=0.9955` | Noisy-Gate Stress (`S1`, `L=32`): `prec=0.8016, rec=0.9260, F1=0.8588`.

| Arm (`TH-1` Shared 64-D Ear) | `L = 8` | `L = 16` | `L = 32` | Mean (`L in {8,16,32}`) |
|---|---:|---:|---:|---:|
| `CommitSlot_Elig_EP` | `0.9992` | `0.9942` | `0.9896` | **`0.9943`** |
| `TrueEMA_DevGridWinner` | `0.6804` | `0.5554` | `0.5950` | **`0.6103`** |
| `OneStep_Elig_Null` | `0.2275` | `0.2338` | `0.2458` | **`0.2357`** |
| `NullBroadcast_GlobalScalar` | `0.2712` | `0.2692` | `0.2558` | **`0.2654`** |
| `ShuffledOutcome_Null` | `0.2808` | `0.4329` | `0.2771` | **`0.3303`** |
| `BPTT_Oracle_Ref` *(non-local reverse-mode ceiling)* | `0.9983` | `0.9996` | `0.9900` | **`0.9960`** |
| `CommitSlot_NoisyGate_L32` *(S1 noisy stream, F1=0.859)* | — | — | **`0.9229`** | — |
| `TrueEMA_NoisyStream_L32` *(S1 matched noisy stream)* | — | — | `0.5850` | — |

### `TH-2` (`TEMPORAL-3` — 2-Hop Non-Abelian XOR Compositional Delayed Credit)
- Episode: `pre_dist=4 -> Cue_1 in {A,B} -> mid_dist=8 -> Cue_2 in {X,Y} -> post_dist=8 -> r_18`. Exact `0.50` single-cue marginal XOR ceiling.
- Locked Dev Hyperparameters (`100`-pt 3D `(rho_s, rho_e, eta)` grid for `TrueEMA_2Hop_DevGridWinner`): `TwoHop_CommitSlot_Elig: eta=10.0`, `TrueEMA_2Hop_DevGridWinner: rho_s=0.99, rho_e=0.96, eta=200.0`, `OneStep_Elig_2Hop: eta=0.5`, `BPTT_2Hop_Oracle_Ref [reverse-mode ceiling]: eta=10.0`.
- Endogenous 2-Hop Gates (`TwoHop_CommitSlot_Elig`): `w1_prec=0.9914, w1_rec=0.9991, w2_prec=0.9988, w2_rec=0.9916`.

| Arm (`TH-2` 2-Hop XOR Delayed Credit) | Held-Out Test Acc | Margin Over `0.50` Ceiling |
|---|---:|---:|
| `TwoHop_CommitSlot_Elig` | **`0.9509`** | `+0.4509` |
| `TrueEMA_2Hop_DevGridWinner` | **`0.5909`** | `+0.0909` |
| `OneStep_Elig_2Hop` | **`0.5025`** | `+0.0025` |
| `OpenLoop_NoCredit_Null` | **`0.5416`** | `+0.0416` |
| `BPTT_2Hop_Oracle_Ref` *(non-local reverse-mode ceiling)* | **`0.9578`** | `+0.4578` |

### `TH-3` (`HOMEOSTAT-2` — True `2x3` Factorial Occupancy × Regime Selector & `M = 64 -> 256` Scale Transfer)
- `select_homeo_point(R, nov)` accepts ONLY `(R, nov)` (ZERO occupancy, ZERO regime argument!). Locked strictly on `DEV_SEEDS` (`M = 64`, `49`-pt `7x7` `(T, h_bar)` grid), applied with ZERO retuning to `M = 256` (`4x` scale transfer)!
- Locked `BestStatic_DevGridWinner`: `(T=0.28, h_bar=0.84)` (dev 6-cell mean `0.5354`).
- Locked `Endogenous_C4_Selector`: `R_thresh=0.5617`, `nov_thresh=0.2480`, `Cold=(0.02, 0.16)`, `Crit=(0.02, 0.72)`, `Hot=(0.45, 0.84)`.
- Endogenous Regime Classification Accuracy (ZERO occupancy input): `M=64: 1.0000` | `M=256 (zero retuning): 1.0000` | Oracle Capture Ratio: **`1.0011`**.

| Arm (`TH-3` 2x3 Factorial) | `M = 64` | `M = 256` (0-retune) | Joint Mean | `occ = 0.25` | `occ = 0.75` | Min 6-Cell (Joint) |
|---|---:|---:|---:|---:|---:|---:|
| `Endogenous_C4_Selector` | `0.9851` | `0.9941` | **`0.9896`** | `0.9931` | `0.9861` | `0.9490` |
| `BestStatic_DevGridWinner` | `0.5292` | `0.5444` | **`0.5368`** | `0.5653` | `0.5083` | `0.0010` |
| `OracleRegime_UpperBound` *(oracle ceiling)* | `0.9833` | `0.9938` | **`0.9885`** | `0.9910` | `0.9861` | `0.9510` |

#### `TH-3` Full 6-Cell Breakdown (`occ in {0.25, 0.75}` × `{Cold, Crit, Hot}` at `M = 64` and `M = 256`)

| Scale | Cell (`occ` × Regime) | `Endogenous_C4` | `BestStatic` | `OracleRegime` | Probe `R` | Probe `nov` |
|---|---|---:|---:|---:|---:|---:|
| `M64` | `occ25_Cold_Consolidation` | **`1.0000`** | `0.0021` | `1.0000` | `0.978` | `0.012` |
| `M64` | `occ25_Critical_Recall` | **`0.9917`** | `0.7562` | `0.9812` | `0.142` | `0.014` |
| `M64` | `occ25_Hot_Exploration` | **`0.9896`** | `0.9313` | `0.9875` | `0.143` | `0.533` |
| `M64` | `occ75_Cold_Consolidation` | **`1.0000`** | `0.0021` | `1.0000` | `0.977` | `0.012` |
| `M64` | `occ75_Critical_Recall` | **`0.9854`** | `0.6917` | `0.9896` | `0.143` | `0.014` |
| `M64` | `occ75_Hot_Exploration` | **`0.9437`** | `0.7917` | `0.9417` | `0.141` | `0.416` |
| `M256` | `occ25_Cold_Consolidation` | **`1.0000`** | `0.0021` | `1.0000` | `0.977` | `0.012` |
| `M256` | `occ25_Critical_Recall` | **`0.9854`** | `0.7021` | `0.9854` | `0.073` | `0.014` |
| `M256` | `occ25_Hot_Exploration` | **`0.9917`** | `0.9979` | `0.9917` | `0.072` | `0.398` |
| `M256` | `occ75_Cold_Consolidation` | **`1.0000`** | `0.0042` | `1.0000` | `0.977` | `0.012` |
| `M256` | `occ75_Critical_Recall` | **`0.9917`** | `0.6146` | `0.9917` | `0.070` | `0.014` |
| `M256` | `occ75_Hot_Exploration` | **`0.9958`** | `0.9458` | `0.9938` | `0.073` | `0.336` |

### `TH-4` (`HOMEOSTAT-3` — Non-Destructive Multiphase Switching Across `Cold -> Crit -> Hot -> Cold` × 2 With Live `SO(64)` Wire & Live Writes)
- Locked Dev-Tuned Static Phase Arms: `AlwaysCold=(0.02, 0.48)`, `AlwaysCritical=(0.02, 0.72)`, `AlwaysHot=(0.45, 0.84)`.
- Live `SO(64)` Wire Verification (`Endogenous_Multiphase_Switching`): `steps = 8.0`, `min ||Q - I||_F = 8.914 > 8.0`, `max I_outer drift = 0.00e+00`, `live Day-2 writes = 12.0`, `max h_bar = 0.8400 <= 0.96`, `max col norm = 1.0000 <= 1.05`.

| Arm (`TH-4` 2-Cycle Live Multiphase Life) | Multiphase Utility | Final Day-1 Retention | Joint Life Score | Live Day-2 Writes |
|---|---:|---:|---:|---:|
| `Endogenous_Multiphase_Switching` | `0.9911` | `0.9859` | **`0.9885`** | `12.0` |
| `AlwaysCold_DevTuned` | `0.5094` | `0.9859` | **`0.7477`** | `0.0` |
| `AlwaysCritical_DevTuned` | `0.2464` | `0.9859` | **`0.6161`** | `0.0` |
| `AlwaysHot_DevTuned` | `0.4130` | `0.2922` | **`0.3526`** | `12.0` |
| `AbruptReset_NoHomeostat_Null` | `0.9911` | `0.2469` | **`0.6190`** | `12.0` |

## 4. Empirical Physical-Law Gates (Strictly Falsifiable Empirical Checks)

| Empirical Gate | Category | Rule | Observed | Status |
|---|---|---|---|---|
| `th1_endogenous_gate_and_delayed_credit_vs_nulls` | `temporal_credit` | `prec>=0.90 & rec>=0.90 & commit>=0.80 & nulls<=0.38` | `p=0.991,r=1.000,c=0.994,null=0.330` | PASS |
| `th1_noisy_gate_imperfect_f1_still_beats_true_ema` | `temporal_robustness` | `f1<0.97 & mean_diff>0.15 & wins>=0.90*n` | `f1=0.859,diff=+0.338,wins=20/20` | PASS |
| `th2_twohop_xor_escapes_marginal_ceiling_and_nulls` | `temporal_2hop` | `twohop>=0.80 & onestep<=0.58 & openloop<=0.58` | `2h=0.951,1s=0.502,ol=0.542` | PASS |
| `th3_endogenous_beats_beststatic_all_4_occ_and_scale_slices` | `homeostat_factorial` | `occ25>+0.20 & occ75>+0.20 & M64>+0.20 & M256>+0.20` | `o25=+0.428,o75=+0.478,m64=+0.456,m256=+0.450` | PASS |
| `th3_endogenous_no_cell_collapse_and_near_oracle` | `homeostat_transfer` | `min6_M64>=0.75 & min6_M256>=0.75 & oracle_ratio>=0.92` | `min64=0.944,min256=0.985,orac=1.001` | PASS |
| `th3_beststatic_demonstrates_3way_tradeoff_ceiling` | `homeostat_impossibility` | `min_reg<0.30 & max_reg>=0.75 & mean<=0.62` | `minR=0.002,maxR=0.861,mean=0.537` | PASS |
| `th4_live_multiphase_utility_retention_and_abrupt_null` | `homeostat_switching` | `util>=0.85 & ret>=0.80 & abrupt_ret<=0.48` | `util=0.991,ret=0.986,abr=0.247` | PASS |
| `th4_endogenous_beats_all_3_static_phases_and_hot_erodes` | `homeostat_switching` | `min_margin>+0.10 & hot_ret<endo_ret-0.15` | `minM=+0.241,hotDrop=+0.694` | PASS |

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
| `so64_wire_givens_householder_orth_det_and_i_outer_inv` | `construction` | `orth<1e-12 & |det-1|<1e-12 & nonid>8 & drift==0` | `orth=1.1e-14,det=1.000000000000,nid=8.91,drift=0.0e+00` | PASS |
| `temporal1_single_step_ep_fd_gradcheck_cos_ge_0999999` | `analytic_ep` | `ep_cos>=0.999999 & bptt_cos>=0.999999` | `ep=1.000000000,bptt=1.000000000,rel=1.41e-08` | PASS |
| `c4_selector_zero_occupancy_and_regime_signature` | `construction` | `params==(R,nov,selector_params)` | `R,nov,selector_params` | PASS |
| `answer_homeostasis_and_satcap_bounds_invariant` | `construction` | `col<=1.05 & hbar<=0.96` | `col=1.0000,hbar=0.8400` | PASS |
| `dev_selected_hyperparams_selection_sha256_verified` | `custody` | `recomputed_sha256 == selection_sha256` | `51e7c24efb0c==51e7c24efb0c` | PASS |
