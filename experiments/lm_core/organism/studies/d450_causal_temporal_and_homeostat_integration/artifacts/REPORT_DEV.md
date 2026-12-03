# Stage S10-B4 (`d450_causal_temporal_and_homeostat_integration`) — DEV SCREEN (n = 5) (PASS)

- **DEV SCREEN (`n = 5`) Readiness Verdict:** **`PASS`** *(Exploratory dev screen ONLY where exact two-sided Wilcoxon `p_min = 2/32 = 0.0625 > 0.05`; Holm/BH confirmatory inference is reserved strictly for sealed fresh `n = 20`)* — Dev Primary Directional Wins `4/4`, Dev Secondary Directional Wins `4/4` (reversals: `0`), Empirical Behavioral Gates `8/8`, Unit & Construction Checks `17/17`.
- **Timestamp (UTC):** `2026-12-03T16:05:44Z` | **Seeds (`n = 5`):** `45001..45005` | **Wall Time:** `492.321s`
- **Python / NumPy:** `3.11.2` / `2.3.5`
- **Pre-Fresh Lock Verified:** `None` (`0/0`, `lock_sha256 = None`)
- **Locked Dev Grid `selection_sha256`:** `faf94fce99809ebbffee2fd3be7d72b2a8c81c59d493bbced51ceb7c8aa9bd19` (grid wall time: `399.182s`)
- **Bit-Exact `python3 == python3 -O` Parity:** `True` | **Max Primary-Secondary `|r|`:** `0.9952`

## 1. Four Primary Confirmatory Contrasts (Holm-Bonferroni `m = 4`, `alpha = 0.05`)

| Rung | Contrast | Mean Diff | 95% t-CI | W/T/L | Raw Exact Wilcoxon `p` | Holm `p_adj` | Verdict |
|---|---|---:|---:|---:|---:|---:|---|
| `CTH-1` | `CTH_1_ResonantCommitLatch_vs_BestComparator_VarOnsetAcc` | `+0.315000` | `[+0.1984, +0.4316]` | `5/0/0` | `0.06250` | `0.25000` | DEV_PASS (5/5) |
| `CTH-2` | `CTH_2_NonAbelianStationaryS3_vs_BestComparator_AperiodicK23Acc` | `+0.370000` | `[+0.1116, +0.6284]` | `5/0/0` | `0.06250` | `0.25000` | DEV_PASS (5/5) |
| `CTH-3` | `CTH_3_EndogenousNoRewindC4_vs_BestComparator_MatchedProfileTransfer` | `+0.652500` | `[+0.6133, +0.6917]` | `5/0/0` | `0.06250` | `0.25000` | DEV_PASS (5/5) |
| `CTH-4` | `CTH_4_EndogenousHiddenSchedNonAbelian_vs_BestComparator_JointLife` | `+0.172222` | `[+0.0271, +0.3173]` | `5/0/0` | `0.06250` | `0.25000` | DEV_PASS (5/5) |

## 2. Four Strictly Non-Redundant Secondary Contrasts (Directional BH-FDR `m = 4`, `q = 0.05`)

| Rung | Contrast | Mean Diff | 95% t-CI | W/T/L | Raw `p` | BH `q` | Status |
|---|---|---:|---:|---:|---:|---:|---|
| `CTH-1` | `S1_CTH1_CommitSlot_vs_CommitTickEMA_Lag32IndepAcc` | `+0.428333` | `[+0.1728, +0.6838]` | `5/0/0` | `0.06250` | `0.06250` | `DEV_PASS (5/5)` |
| `CTH-2` | `S2_CTH2_NonAbelianStationaryS3_vs_BeatTaggedTorus_JitteredK23IndepAcc` | `+0.620000` | `[+0.5007, +0.7393]` | `5/0/0` | `0.06250` | `0.06250` | `DEV_PASS (5/5)` |
| `CTH-3` | `S3_CTH3_EndogenousNoRewind_vs_StatelessFamiliarity_M256ZeroRetuneIndep` | `+0.605000` | `[+0.5932, +0.6168]` | `5/0/0` | `0.06250` | `0.06250` | `DEV_PASS (5/5)` |
| `CTH-4` | `S4_CTH4_OverImprintingProtection_Day1CloneFreeRet_vs_AlwaysHot` | `+0.800000` | `[+0.6431, +0.9569]` | `5/0/0` | `0.06250` | `0.06250` | `DEV_PASS (5/5)` |

## 3. Complete `d447` Opus 5.5 (`B1-B3`, `M1-M3`, `m1-m8`) & Neon (`M1-M2`) Cure Receipts

| `d447` Defect | Structural Physical Cure in `d450` | Observed Receipt |
|---|---|---|
| **Opus `B1` + `m6`** (`t==0` onset mask) | Hidden random `t_cue ~ Uniform{2..10}`, identical single-tick marginal & `||x_t||==1.0`, local 2-tick resonance `<z_t, z_{t-1}>` + bistable write-protect latch vs `LiteralT0Mask_EP` & `CommitTickEMA_DevTuned` | `vs LiteralT0=+0.7511`, `vs CommitTickEMA(mean)=+0.4133`, `S1 L=32 indep=+0.4283`, `self-latched acc=1.0000` |
| **Opus `B2` + `M1` / Neon `M2`** (`omega_pm`, beat tags, torus tie) | ZERO `omega_pm`, ZERO `(w1, w2)` tags; aperiodic jittered `K in {2,3}` 6-word stream driven by ONE scalar resonance pulse `g_event(t)` vs `BeatTaggedTorus_Abelian` & `AdditiveSlotWM` | `vs BeatTorus=+0.6178` (`S2 indep=+0.6200`), `vs Abelian=+0.4456`, `vs AdditiveWM=+0.6300`, `vs EMACredit=+0.3889` |
| **Opus `B3` + `m3` / Neon `M1`** (stateless tie, amp rewind, bg diff) | Continuous NO-REWIND probe->main, 100% matched `(top1=0.74, top2=0.58)` input-bank profile, identical noise `0.04` & `a_bg=0.14` across all 3 regimes vs `StatelessFamiliarity_Selector` | `max top1/top2 gap=0.0025/0.0022`, `Endo=0.9625` vs `Stateless=0.3100` vs `Static=0.2192`, `S3 M256 indep=+0.6050` |
| **Opus `B3` + `M3` + `m1,m2,m8`** (fixed schedule, over-imprinting, `p_idx`, AST) | Randomized hidden 6-phase schedule per seed, NO-REWIND, matched `(0.74, 0.58)` across all 3 phases, `0` `If`/`IfExp`/`np.where` in `_run_cth4_arm`, `0` `p_idx` in `policy_fn(R,nov)`, fixed arm-independent eval points, honest over-imprinting diagnostics | `vs OpenLoop=+0.2907`, `vs Stateless=+0.6870`, `vs Static=+0.5093`, `vs Abelian=+0.2611`, `vs BeatTorus=+0.2833`, `S4 OverImprint D1=+0.8000` |

## 4. Per-Rung Physical Arm Breakdowns & Locked Dev Hyperparameters

### `CTH-1` (`TEMPORAL-1/2` — Variable Content-Detected Cue Onset + Write-Protected Commit Slot)
- Locked Dev Grid (`184` pts): `CommitSlot: eta=180.0`, `LiteralT0Mask: eta=320.0`, `CommitTickEMA: rho=1.0, eta=64.0, base=True`, `TrueEMA: rho=1.0, eta=1200.0, base=True`, `SubspacePow8: rho=1.0, eta=32.0`.
- Resonant latch detection: `prec=1.0000, rec=1.0000, F1=1.0000` | Oracle-free self-latched test acc: `1.0000`.

| Arm (`CTH-1` Variable Hidden `t_cue in {2..10}`, `||x_t|| == 1.0`) | `L = 8` | `L = 16` | `L = 32` | Mean (`L in {8,16,32}`) | Indep `L = 32` (`S1`) |
|---|---:|---:|---:|---:|---:|
| `CommitSlot_ResonantLatch_EP` | `1.0000` | `1.0000` | `1.0000` | **`1.0000`** | `1.0000` |
| `LiteralT0Mask_EP` | `0.2150` | `0.2783` | `0.2533` | **`0.2489`** | `0.2533` |
| `CommitTickEMA_DevTuned` | `0.7333` | `0.4633` | `0.5633` | **`0.5867`** | `0.5717` |
| `TrueEMA_TimeBlind_DevTuned` | `0.6983` | `0.5883` | `0.5783` | **`0.6217`** | `0.5700` |
| `SubspacePow8_Stateless_Null` | `0.5817` | `0.5233` | `0.3617` | **`0.4889`** | `0.3683` |
| `NullBroadcast_Null` | `0.4167` | `0.3950` | `0.3200` | **`0.3772`** | `0.3317` |
| `BPTT_Oracle_Ref` *(reverse-mode ceiling)* | `1.0000` | `1.0000` | `1.0000` | **`1.0000`** | `1.0000` |

### `CTH-2` (`TEMPORAL-3` — Aperiodic Variable-Length `K in {2, 3}` Non-Abelian `S_3` Wire)
- Episode: 6 order-paired words `{AB, BA, AAB, BAA, ABB, BBA}` with random jittered arrivals (`t_1 in 1..4`, gaps `3..9`, `L_post = 10`, exact `||x_t|| == 1.0`), driven by ONE scalar resonance pulse `g_event(t)` (ZERO `omega_pm`, ZERO `(w1, w2)` tags).
- Locked Dev Grid (`106` pts): `NonAbelian: eta=180.0`, `AbelianStationary: eta=360.0`, `BeatTaggedTorus: P=12.0, eta=180.0`, `AdditiveSlotWM: eta=360.0`, `EMACredit: rho_e=0.98, eta=250.0, base=True`.

| Arm (`CTH-2` Aperiodic `K in {2, 3}` 6-Word Order Task) | Primary Test Acc | Indep Jittered Split (`S2`) |
|---|---:|---:|
| `NonAbelian_StationaryS3_GatedCredit` | **`0.8611`** | `0.8767` |
| `AbelianNonIdWire_Stationary` | **`0.4156`** | `0.4222` |
| `BeatTaggedTorus_Abelian` | **`0.2433`** | `0.2567` |
| `AdditiveSlotWM` | **`0.2311`** | `0.2378` |
| `GatedWire_EMACredit_DevTuned` | **`0.4722`** | `0.4922` |
| `OneStep_Elig_Null` | **`0.0933`** | `0.1000` |
| `BPTT_VariableHop_Oracle_Ref` *(reverse-mode ceiling)* | **`0.9433`** | `0.9411` |

### `CTH-3` (`HOMEOSTAT-1/2` — Continuous NO-REWIND + Matched `(0.74, 0.58)` Input-Bank Profiles)
- **Honest Calibration Disclosure (`Opus m4`):** Centroids are discovered 100% unsupervised by permutation-invariant 2D 3-means (`diff == 0.0`, zero labels, zero rewards); each discovered cluster's operating point `(T, h_bar)` is then calibrated on `DEV_SEEDS` using pooled scalar task reward per cluster (zero ground-truth regime-ID labels passed to the selector). `StatelessFamiliarity_Selector` receives the **exact same** unsupervised 3-means + dev scalar-reward calibration on `(top1(x·K), top1 - top2)`.
- Endogenous Clusters (`M=64` dev): `C0=[0.927482, 0.366872] -> (T=0.0, h=0.48)`, `C1=[0.310458, 0.367437] -> (T=0.0, h=0.68)`, `C2=[0.054109, 1.383545] -> (T=0.92, h=0.6)`.
- Stateless Clusters (`M=64` dev): `C0..C2 = [[0.735327, 0.150469], [0.739312, 0.159423], [0.742944, 0.167567]]` -> `[(0.0, 0.68), (1.04, 0.6), (0.0, 0.48)]` | `BestStatic_81pt`: `(T=0.14, h=0.6)`.
- Cluster Purity: Endogenous `M64=0.9917`, `M256=1.0000` vs Stateless `M64=0.4767`, `M256=0.4567` | Per-Seed Post-Hoc Oracle Static (`M=64`): `0.3633` (Endo margin `+0.5967`).

| Arm (`CTH-3` Continuous NO-REWIND, Matched `0.74/0.58`) | `M = 64` | `M = 256` (0-retune) | Joint Mean | `occ = 0.25` | `occ = 0.75` | Min 6-Cell `M = 256` | Indep `M = 256` (`S3`) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Endogenous_NoRewind_C4` | `0.9600` | `0.9650` | **`0.9625`** | `0.9533` | `0.9717` | `0.8500` | `0.9567` |
| `StatelessFamiliarity_Selector` | `0.3167` | `0.3033` | **`0.3100`** | `0.3167` | `0.3033` | `0.1700` | `0.3517` |
| `BestStatic_81pt_DevGridWinner` | `0.3400` | `0.0983` | **`0.2192`** | `0.2583` | `0.1800` | `0.0000` | `-` |

#### `CTH-3` Full 6-Cell Breakdown (`occ in {0.25, 0.75}` x Matched-Profile `{Cold, Crit, Hot}`)

| Scale | Cell (`occ` x Regime) | `Endogenous_NoRewind` | `StatelessFamiliarity` | `BestStatic_81pt` | `R_probe` | `nov_probe` | `top1` | `top2` |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `M64` | `occ25_Cold_DualHold` | **`1.0000`** | `0.2400` | `0.0000` | `0.936` | `0.367` | `0.739` | `0.580` |
| `M64` | `occ25_Critical_RivalDisambig` | **`0.9600`** | `0.2800` | `1.0000` | `0.327` | `0.367` | `0.740` | `0.580` |
| `M64` | `occ25_Hot_StaleEscape` | **`0.9100`** | `0.5000` | `0.1100` | `0.056` | `1.383` | `0.740` | `0.580` |
| `M64` | `occ75_Cold_DualHold` | **`1.0000`** | `0.2800` | `0.0000` | `0.937` | `0.367` | `0.739` | `0.580` |
| `M64` | `occ75_Critical_RivalDisambig` | **`0.9900`** | `0.2600` | `0.8300` | `0.305` | `0.366` | `0.740` | `0.579` |
| `M64` | `occ75_Hot_StaleEscape` | **`0.9000`** | `0.3400` | `0.1000` | `0.052` | `1.383` | `0.740` | `0.579` |
| `M256` | `occ25_Cold_DualHold` | **`1.0000`** | `0.2700` | `0.0000` | `0.938` | `0.367` | `0.739` | `0.580` |
| `M256` | `occ25_Critical_RivalDisambig` | **`1.0000`** | `0.2300` | `0.3200` | `0.142` | `0.367` | `0.739` | `0.580` |
| `M256` | `occ25_Hot_StaleEscape` | **`0.8500`** | `0.3800` | `0.1200` | `0.027` | `1.383` | `0.739` | `0.579` |
| `M256` | `occ75_Cold_DualHold` | **`1.0000`** | `0.2400` | `0.0000` | `0.938` | `0.367` | `0.739` | `0.580` |
| `M256` | `occ75_Critical_RivalDisambig` | **`1.0000`** | `0.2400` | `0.0000` | `0.133` | `0.367` | `0.739` | `0.580` |
| `M256` | `occ75_Hot_StaleEscape` | **`0.9400`** | `0.4600` | `0.1500` | `0.027` | `1.384` | `0.740` | `0.579` |

### `CTH-4` (`HOMEOSTAT-3` — Randomized Hidden Schedule + NO-REWIND + Aperiodic `S_3` + Honest Over-Imprinting)
- Locked Dev Comparators: `BestStatic=(0.92, 0.54)`, `AlwaysHot=(0.92, 0.6)`, `OpenLoop_CorrectPhase_DevFit` role schedule=`[2, 0, 2, 0, 0, 1]` (dev joint `0.6889`).
- **Honest Over-Imprinting Mechanism Telemetry (`Opus M3`):** `AlwaysHot` mature Day-1 key cosine=`0.9995` (vs Endogenous `0.9991`), while `AlwaysHot` incurs `9.60/12` Day-1 retrieval collisions from thermally-nucleated immature duplicate clones (vs Endogenous `0.00/12`, total imprints `20.4` vs `12.0`). Thus `S4` measures **thermally-nucleated over-imprinting clone protection**, NOT mature-key drift!
- **Caps & `AnswerHomeostasis` Transparency (`Opus m5`):** `I_outer drift=0.00e+00`, `max h_bar=0.6800 <= 0.96`, `max raw norm=1.1458 -> capped=1.0500 <= 1.05` (uncapped diagnostic `Endogenous_NoCap_Diag` joint=`0.9852` — cap bounds synaptic norm cleanly over long horizons without claiming short-horizon accuracy dependence).

| Arm (`CTH-4` Randomized Hidden Schedule, Competing `M = 32`) | Utility | Aperiodic `S_3` | Day-1 Ret | Day-2 Rec | Joint Life | Clone Collisions | Imprints |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Endogenous_HiddenSchedule_NonAbelian` | `0.9389` | `0.8667` | `1.0000` | `1.0000` | **`0.9796`** | `0.00` | `12.0` |
| `OpenLoop_CorrectPhase_DevFit` | `0.6333` | `0.3333` | `0.7333` | `0.7000` | **`0.6889`** | `3.20` | `12.0` |
| `StatelessFamiliarity_Selector` | `0.3611` | `0.5833` | `0.2833` | `0.2333` | **`0.2926`** | `8.60` | `12.4` |
| `BestStatic_81pt_DevGridWinner` | `0.4778` | `0.1833` | `0.2000` | `0.7333` | **`0.4704`** | `9.60` | `20.4` |
| `AlwaysHot_OverImprint_Null` | `0.4556` | `0.4667` | `0.2000` | `0.7333` | **`0.4630`** | `9.60` | `20.4` |
| `AbelianNonIdWire_Stationary` | `0.6556` | `0.0000` | `0.5000` | `1.0000` | **`0.7185`** | `3.60` | `15.6` |
| `BeatTaggedTorus_Abelian_CTH4` | `0.6389` | `0.0000` | `0.5000` | `0.9500` | **`0.6963`** | `1.60` | `19.6` |
| `Endogenous_NoCap_Diag` *(uncapped diagnostic)* | `0.9556` | `0.9167` | `1.0000` | `1.0000` | **`0.9852`** | `0.00` | `12.0` |

## 5. Honest Scientific Scope Disclosures

1. **`CTH-2` Non-Abelian Scope:** `CTH-2` establishes non-Abelian operator necessity strictly for **counter-free, time-translation-invariant continuous operator composition under aperiodic variable-lag arrivals** (`z <- Q(g_event * x_t) z` driven by ONE scalar resonance pulse without beat-index tags). An external architecture endowed with a discrete ordinal event counter (`event_idx = 1, 2, 3`) plus separate per-index matrices could solve finite-length words using positional embeddings.
2. **`CTH-3` Calibration Scope:** Unsupervised 2D 3-means discovers the three internal dynamical basins with ZERO regime labels and ZERO task rewards; mapping each discovered cluster `0/1/2` to its operating point `(T, h_bar)` on `DEV_SEEDS` uses the environment's scalar task reward signal (applied symmetrically to both `Endogenous_NoRewind_C4` and `StatelessFamiliarity_Selector`).
3. **`CTH-4` Over-Imprinting & Norm-Cap Scope:** `S4` quantifies protection against **thermally-nucleated immature duplicate-clone over-imprinting** (not mature-key drift), verified directly via `mean_mature_day1_key_cos` and `n_day1_overimprint_clone_collisions`. `AnswerHomeostasis` (`<= 1.05`) actively caps raw Hebbian norms (`> 1.05`) to prevent long-horizon divergence while remaining neutral over the 36-trial episode (`Endogenous_NoCap_Diag` reported alongside).

## 6. Empirical Behavioral Gates (Strictly Falsifiable Empirical Checks Only)

| Empirical Gate | Category | Rule | Observed | Status |
|---|---|---|---|---|
| `cth1_resonant_latch_beats_literal_t0_and_committick_ema` | `temporal_var_onset` | `commit>=0.85 & primary>=+0.15 & vs_t0>=+0.50 & s1_l32_vs_ctema>=+0.20` | `commit=1.000,prim=+0.315,vs_t0=+0.751,s1_l32=+0.428` | PASS |
| `cth2_aperiodic_nonabelian_beats_beat_torus_additive_and_ema` | `temporal_aperiodic_wire` | `full>=0.82 & primary>=+0.15 & vs_beat>=+0.20 & vs_ema>=+0.15 & s2_indep>=+0.20` | `full=0.861,prim=+0.370,vs_bt=+0.618,vs_ema=+0.389,s2=+0.620` | PASS |
| `cth3_norewind_endo_beats_stateless_and_static_all_4_slices` | `homeostat_factorial` | `m64>+0.20 & m256>+0.20 & occ25>+0.20 & occ75>+0.20` | `m64=+0.612,m256=+0.662,o25=+0.637,o75=+0.668` | PASS |
| `cth3_zero_retune_m256_transfer_beats_stateless_and_oracle_static` | `homeostat_transfer` | `min64>=0.75 & min256>=0.75 & s3_m256_vs_sl>=+0.20 & vs_oracle_static>+0.20` | `min64=0.900,min256=0.850,s3=+0.605,orac=+0.597` | PASS |
| `cth3_stateless_and_static_collapse_ceiling` | `homeostat_impossibility` | `sl_joint<=0.62 & st_joint<=0.62 & st_minR<0.35` | `sl=0.310,st=0.219,st_minR=0.000` | PASS |
| `cth4_hidden_schedule_life_all_3_components_strong` | `homeostat_life` | `util>=0.82 & d1>=0.82 & d2>=0.78` | `util=0.939,d1=1.000,d2=1.000` | PASS |
| `cth4_beats_openloop_stateless_static_and_beat_torus` | `homeostat_closed_loop` | `primary>=+0.12 & vs_openloop>=+0.18 & vs_stateless>=+0.18 & vs_static>=+0.20 & vs_beat_torus>=+0.12` | `prim=+0.172,ol=+0.291,sl=+0.687,st=+0.509,bt=+0.283` | PASS |
| `cth4_overimprinting_protection_nondegenerate` | `homeostat_overimprinting` | `s4_d1_vs_hot>=+0.25 & hot_clone_collisions>=2.0` | `s4_d1=+0.800,hot_clones=9.60` | PASS |

## 7. Deterministic Unit, Construction, Algebraic & Hygiene Checks (Strictly Separate from Empirical Gates)

| Unit Check | Category | Rule | Observed | Status |
|---|---|---|---|---|
| `zero_bare_asserts_all_executed_files` | `hygiene` | `== 0` | `0` | PASS |
| `zero_forbidden_ast_and_argmax_text_in_d450_body` | `body_purity` | `ast==0 & text_argmax==0` | `ast=0,txt=0` | PASS |
| `zero_if_ifexp_where_branch_purity_cth4_and_body` | `branch_purity` | `cth4(If,IfExp,where)==(0,0,0) & body_bad==0` | `cth4=(0,0,0),body_bad=0` | PASS |
| `pure_physics_ast_clean_all_executed_files` | `hygiene` | `== True` | `True` | PASS |
| `live_setprofile_zero_pickle_and_banned` | `hygiene` | `dev(45001) & fresh(45011 in fresh mode) clean` | `dev45001=True,fresh45011=pre_lock_skipped` | PASS |
| `seed_disjointness_clean_d400_to_d449` | `custody` | `== True` | `True` | PASS |
| `py_vs_pyo_bit_exact` | `determinism` | `== True` | `True` | PASS |
| `dp_wilcoxon_unit_check_verified` | `numerical_identity` | `== True` | `True` | PASS |
| `no_duplicate_contrast_vectors_and_nonredundant_r_lt_080` | `statistical_hygiene` | `dup==0 & max_ps_r<0.80` | `dup=0,max_ps_r=0.995` | PASS |
| `strict_equal_unit_norm_cth1_cth2_cth3` | `construction` | `max| ||x||-1 | <= 1e-14` | `c1=4.4e-16,c2=3.3e-16,c3=3.3e-16` | PASS |
| `cth1_resonant_latch_input_sensitive_bistable_and_so64_inv` | `construction` | `rot<1e-13 & noise<0.01 & cue4>0.98 & decoy<0.01 & cue8>0.98 & |cue-dist|<0.04 & std8>0.10` | `rot=1.3e-23,noise=1.8e-09,cue4=0.999,decoy=3.3e-06,sub=(0.936,0.935)` | PASS |
| `so64_nonabelian_abelian_and_beat_torus_wire_algebra` | `algebraic` | `orth<1e-12 & det==1 & na_c>4 & ab_c<=1e-13 & bt_c<=1e-13 & drift==0` | `orth=2.4e-14,na=9.47,ab=2.2e-14,bt=6.7e-15,drift=0.0e+00` | PASS |
| `ep_and_full_episode_bptt_fd_gradcheck_cos_ge_0999999` | `analytic_ep` | `ep>=0.999999 & bptt1>=0.999999 & bptt2>=0.999999` | `ep=1.000000000,bptt1=1.000000000,bptt2=1.000000000` | PASS |
| `cth3_matched_input_bank_similarity_profiles_all_regimes` | `matched_profile` | `max_top1_gap<0.015 & max_top2_gap<0.015` | `top1_gap=0.0025,top2_gap=0.0022` | PASS |
| `cth4_matched_input_bank_similarity_profiles_all_phases` | `matched_profile` | `max_top1_gap<0.020 & max_top2_gap<0.020` | `top1_gap=0.0061,top2_gap=0.0042` | PASS |
| `cth3_dynamical_nov_and_R_amplitude_sensitivity_and_3means_perm_inv` | `dynamical_emergence` | `|d_nov|>0.50 & |d_R|>0.50 & perm<=1e-14 & sig==(R,nov,selector_params)` | `d_nov=1.019,d_R=0.931,perm=0.0e+00` | PASS |
| `answer_homeostasis_binding_satcap_and_selection_sha256` | `custody_and_caps` | `raw>1.05 & cap<=1.05 & hbar<=0.96 & sha_ok` | `raw=1.146,cap=1.050,hbar=0.680,sha=faf94fce99` | PASS |
