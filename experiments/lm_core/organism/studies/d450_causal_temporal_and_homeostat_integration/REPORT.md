# Stage S10-B4 (`d450_causal_temporal_and_homeostat_integration`) — SEALED FRESH Report (PASS)

- **Overall Pre-Registered Confirmatory Verdict:** **`PASS`** — Primary Holm `4/4` (`alpha = 0.05`), Secondary Directional BH-FDR `4/4` (`q = 0.05`, reversals: `0`), Empirical Behavioral Gates `8/8`, Unit & Construction Checks `17/17`.
- **Timestamp (UTC):** `2026-12-03T16:12:41Z` | **Seeds (`n = 20`):** `45011..45030` | **Wall Time:** `202.188s`
- **Python / NumPy:** `3.11.2` / `2.3.5`
- **Pre-Fresh Lock Verified:** `True` (`12/12`, `lock_sha256 = af7f99cedd2d27c16356c2e2ea6c9e91fd483c5496f84627dd168b13af58ee0a`)
- **Locked Dev Grid `selection_sha256`:** `faf94fce99809ebbffee2fd3be7d72b2a8c81c59d493bbced51ceb7c8aa9bd19` (grid wall time: `399.182s`)
- **Bit-Exact `python3 == python3 -O` Parity:** `True` | **Max Primary-Secondary `|r|`:** `0.6001`

## 1. Four Primary Confirmatory Contrasts (Holm-Bonferroni `m = 4`, `alpha = 0.05`)

| Rung | Contrast | Mean Diff | 95% t-CI | W/T/L | Raw Exact Wilcoxon `p` | Holm `p_adj` | Verdict |
|---|---|---:|---:|---:|---:|---:|---|
| `CTH-1` | `CTH_1_ResonantCommitLatch_vs_BestComparator_VarOnsetAcc` | `+0.321944` | `[+0.2867, +0.3572]` | `20/0/0` | `1.91e-06` | `7.63e-06` | **CONFIRMED** |
| `CTH-2` | `CTH_2_NonAbelianStationaryS3_vs_BestComparator_AperiodicK23Acc` | `+0.411944` | `[+0.3549, +0.4690]` | `20/0/0` | `1.91e-06` | `7.63e-06` | **CONFIRMED** |
| `CTH-3` | `CTH_3_EndogenousNoRewindC4_vs_BestComparator_MatchedProfileTransfer` | `+0.655208` | `[+0.6392, +0.6713]` | `20/0/0` | `1.91e-06` | `7.63e-06` | **CONFIRMED** |
| `CTH-4` | `CTH_4_EndogenousHiddenSchedNonAbelian_vs_BestComparator_JointLife` | `+0.256944` | `[+0.2515, +0.2624]` | `20/0/0` | `1.91e-06` | `7.63e-06` | **CONFIRMED** |

## 2. Four Strictly Non-Redundant Secondary Contrasts (Directional BH-FDR `m = 4`, `q = 0.05`)

| Rung | Contrast | Mean Diff | 95% t-CI | W/T/L | Raw `p` | BH `q` | Status |
|---|---|---:|---:|---:|---:|---:|---|
| `CTH-1` | `S1_CTH1_CommitSlot_vs_CommitTickEMA_Lag32IndepAcc` | `+0.482917` | `[+0.4007, +0.5652]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `CTH-2` | `S2_CTH2_NonAbelianStationaryS3_vs_BeatTaggedTorus_JitteredK23IndepAcc` | `+0.688056` | `[+0.6475, +0.7286]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `CTH-3` | `S3_CTH3_EndogenousNoRewind_vs_StatelessFamiliarity_M256ZeroRetuneIndep` | `+0.650417` | `[+0.6322, +0.6686]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `CTH-4` | `S4_CTH4_OverImprintingProtection_Day1CloneFreeRet_vs_AlwaysHot` | `+0.879167` | `[+0.8116, +0.9467]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |

## 3. Complete `d447` Opus 5.5 (`B1-B3`, `M1-M3`, `m1-m8`) & Neon (`M1-M2`) Cure Receipts

| `d447` Defect | Structural Physical Cure in `d450` | Observed Receipt |
|---|---|---|
| **Opus `B1` + `m6`** (`t==0` onset mask) | Hidden random `t_cue ~ Uniform{2..10}`, identical single-tick marginal & `||x_t||==1.0`, local 2-tick resonance `<z_t, z_{t-1}>` + bistable write-protect latch vs `LiteralT0Mask_EP` & `CommitTickEMA_DevTuned` | `vs LiteralT0=+0.7746`, `vs CommitTickEMA(mean)=+0.3919`, `S1 L=32 indep=+0.4829`, `self-latched acc=0.9992` |
| **Opus `B2` + `M1` / Neon `M2`** (`omega_pm`, beat tags, torus tie) | ZERO `omega_pm`, ZERO `(w1, w2)` tags; aperiodic jittered `K in {2,3}` 6-word stream driven by ONE scalar resonance pulse `g_event(t)` vs `BeatTaggedTorus_Abelian` & `AdditiveSlotWM` | `vs BeatTorus=+0.6853` (`S2 indep=+0.6881`), `vs Abelian=+0.5044`, `vs AdditiveWM=+0.7022`, `vs EMACredit=+0.4539` |
| **Opus `B3` + `m3` / Neon `M1`** (stateless tie, amp rewind, bg diff) | Continuous NO-REWIND probe->main, 100% matched `(top1=0.74, top2=0.58)` input-bank profile, identical noise `0.04` & `a_bg=0.14` across all 3 regimes vs `StatelessFamiliarity_Selector` | `max top1/top2 gap=0.0026/0.0032`, `Endo=0.9575` vs `Stateless=0.3023` vs `Static=0.2331`, `S3 M256 indep=+0.6504` |
| **Opus `B3` + `M3` + `m1,m2,m8`** (fixed schedule, over-imprinting, `p_idx`, AST) | Randomized hidden 6-phase schedule per seed, NO-REWIND, matched `(0.74, 0.58)` across all 3 phases, `0` `If`/`IfExp`/`np.where` in `_run_cth4_arm`, `0` `p_idx` in `policy_fn(R,nov)`, fixed arm-independent eval points, honest over-imprinting diagnostics | `vs OpenLoop=+0.6065`, `vs Stateless=+0.6000`, `vs Static=+0.6144`, `vs Abelian=+0.2625`, `vs BeatTorus=+0.2681`, `S4 OverImprint D1=+0.8792` |

## 4. Per-Rung Physical Arm Breakdowns & Locked Dev Hyperparameters

### `CTH-1` (`TEMPORAL-1/2` — Variable Content-Detected Cue Onset + Write-Protected Commit Slot)
- Locked Dev Grid (`184` pts): `CommitSlot: eta=180.0`, `LiteralT0Mask: eta=320.0`, `CommitTickEMA: rho=1.0, eta=64.0, base=True`, `TrueEMA: rho=1.0, eta=1200.0, base=True`, `SubspacePow8: rho=1.0, eta=32.0`.
- Resonant latch detection: `prec=1.0000, rec=1.0000, F1=1.0000` | Oracle-free self-latched test acc: `0.9992`.

| Arm (`CTH-1` Variable Hidden `t_cue in {2..10}`, `||x_t|| == 1.0`) | `L = 8` | `L = 16` | `L = 32` | Mean (`L in {8,16,32}`) | Indep `L = 32` (`S1`) |
|---|---:|---:|---:|---:|---:|
| `CommitSlot_ResonantLatch_EP` | `0.9975` | `1.0000` | `1.0000` | **`0.9992`** | `0.9996` |
| `LiteralT0Mask_EP` | `0.1871` | `0.2467` | `0.2400` | **`0.2246`** | `0.2462` |
| `CommitTickEMA_DevTuned` | `0.6729` | `0.6250` | `0.5238` | **`0.6072`** | `0.5167` |
| `TrueEMA_TimeBlind_DevTuned` | `0.6892` | `0.5337` | `0.4938` | **`0.5722`** | `0.4850` |
| `SubspacePow8_Stateless_Null` | `0.6275` | `0.5754` | `0.3942` | **`0.5324`** | `0.3971` |
| `NullBroadcast_Null` | `0.3225` | `0.3346` | `0.3250` | **`0.3274`** | `0.3342` |
| `BPTT_Oracle_Ref` *(reverse-mode ceiling)* | `1.0000` | `1.0000` | `1.0000` | **`1.0000`** | `1.0000` |

### `CTH-2` (`TEMPORAL-3` — Aperiodic Variable-Length `K in {2, 3}` Non-Abelian `S_3` Wire)
- Episode: 6 order-paired words `{AB, BA, AAB, BAA, ABB, BBA}` with random jittered arrivals (`t_1 in 1..4`, gaps `3..9`, `L_post = 10`, exact `||x_t|| == 1.0`), driven by ONE scalar resonance pulse `g_event(t)` (ZERO `omega_pm`, ZERO `(w1, w2)` tags).
- Locked Dev Grid (`106` pts): `NonAbelian: eta=180.0`, `AbelianStationary: eta=360.0`, `BeatTaggedTorus: P=12.0, eta=180.0`, `AdditiveSlotWM: eta=360.0`, `EMACredit: rho_e=0.98, eta=250.0, base=True`.

| Arm (`CTH-2` Aperiodic `K in {2, 3}` 6-Word Order Task) | Primary Test Acc | Indep Jittered Split (`S2`) |
|---|---:|---:|
| `NonAbelian_StationaryS3_GatedCredit` | **`0.9436`** | `0.9406` |
| `AbelianNonIdWire_Stationary` | **`0.4392`** | `0.4303` |
| `BeatTaggedTorus_Abelian` | **`0.2583`** | `0.2525` |
| `AdditiveSlotWM` | **`0.2414`** | `0.2392` |
| `GatedWire_EMACredit_DevTuned` | **`0.4897`** | `0.4950` |
| `OneStep_Elig_Null` | **`0.1872`** | `0.1842` |
| `BPTT_VariableHop_Oracle_Ref` *(reverse-mode ceiling)* | **`0.9369`** | `0.9314` |

### `CTH-3` (`HOMEOSTAT-1/2` — Continuous NO-REWIND + Matched `(0.74, 0.58)` Input-Bank Profiles)
- **Honest Calibration Disclosure (`Opus m4`):** Centroids are discovered 100% unsupervised by permutation-invariant 2D 3-means (`diff == 0.0`, zero labels, zero rewards); each discovered cluster's operating point `(T, h_bar)` is then calibrated on `DEV_SEEDS` using pooled scalar task reward per cluster (zero ground-truth regime-ID labels passed to the selector). `StatelessFamiliarity_Selector` receives the **exact same** unsupervised 3-means + dev scalar-reward calibration on `(top1(x·K), top1 - top2)`.
- Endogenous Clusters (`M=64` dev): `C0=[0.927482, 0.366872] -> (T=0.0, h=0.48)`, `C1=[0.310458, 0.367437] -> (T=0.0, h=0.68)`, `C2=[0.054109, 1.383545] -> (T=0.92, h=0.6)`.
- Stateless Clusters (`M=64` dev): `C0..C2 = [[0.735327, 0.150469], [0.739312, 0.159423], [0.742944, 0.167567]]` -> `[(0.0, 0.68), (1.04, 0.6), (0.0, 0.48)]` | `BestStatic_81pt`: `(T=0.14, h=0.6)`.
- Cluster Purity: Endogenous `M64=0.9933`, `M256=1.0000` vs Stateless `M64=0.4575`, `M256=0.4758` | Per-Seed Post-Hoc Oracle Static (`M=64`): `0.3754` (Endo margin `+0.5779`).

| Arm (`CTH-3` Continuous NO-REWIND, Matched `0.74/0.58`) | `M = 64` | `M = 256` (0-retune) | Joint Mean | `occ = 0.25` | `occ = 0.75` | Min 6-Cell `M = 256` | Indep `M = 256` (`S3`) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Endogenous_NoRewind_C4` | `0.9533` | `0.9617` | **`0.9575`** | `0.9583` | `0.9567` | `0.8400` | `0.9654` |
| `StatelessFamiliarity_Selector` | `0.3125` | `0.2921` | **`0.3023`** | `0.3025` | `0.3021` | `0.1600` | `0.3150` |
| `BestStatic_81pt_DevGridWinner` | `0.3546` | `0.1117` | **`0.2331`** | `0.2775` | `0.1888` | `0.0000` | `-` |

#### `CTH-3` Full 6-Cell Breakdown (`occ in {0.25, 0.75}` x Matched-Profile `{Cold, Crit, Hot}`)

| Scale | Cell (`occ` x Regime) | `Endogenous_NoRewind` | `StatelessFamiliarity` | `BestStatic_81pt` | `R_probe` | `nov_probe` | `top1` | `top2` |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `M64` | `occ25_Cold_DualHold` | **`1.0000`** | `0.3125` | `0.0000` | `0.936` | `0.367` | `0.739` | `0.580` |
| `M64` | `occ25_Critical_RivalDisambig` | **`0.9675`** | `0.2300` | `1.0000` | `0.317` | `0.366` | `0.739` | `0.579` |
| `M64` | `occ25_Hot_StaleEscape` | **`0.8700`** | `0.3825` | `0.1450` | `0.054` | `1.383` | `0.739` | `0.579` |
| `M64` | `occ75_Cold_DualHold` | **`1.0000`** | `0.3325` | `0.0000` | `0.936` | `0.367` | `0.740` | `0.579` |
| `M64` | `occ75_Critical_RivalDisambig` | **`0.9925`** | `0.2350` | `0.8425` | `0.287` | `0.367` | `0.739` | `0.579` |
| `M64` | `occ75_Hot_StaleEscape` | **`0.8900`** | `0.3825` | `0.1400` | `0.056` | `1.384` | `0.740` | `0.580` |
| `M256` | `occ25_Cold_DualHold` | **`1.0000`** | `0.2500` | `0.0000` | `0.938` | `0.367` | `0.739` | `0.580` |
| `M256` | `occ25_Critical_RivalDisambig` | **`1.0000`** | `0.2125` | `0.3525` | `0.149` | `0.367` | `0.740` | `0.579` |
| `M256` | `occ25_Hot_StaleEscape` | **`0.9125`** | `0.4275` | `0.1675` | `0.027` | `1.383` | `0.739` | `0.580` |
| `M256` | `occ75_Cold_DualHold` | **`1.0000`** | `0.2725` | `0.0000` | `0.938` | `0.367` | `0.739` | `0.580` |
| `M256` | `occ75_Critical_RivalDisambig` | **`1.0000`** | `0.2425` | `0.0000` | `0.125` | `0.367` | `0.739` | `0.580` |
| `M256` | `occ75_Hot_StaleEscape` | **`0.8575`** | `0.3475` | `0.1500` | `0.027` | `1.384` | `0.740` | `0.580` |

### `CTH-4` (`HOMEOSTAT-3` — Randomized Hidden Schedule + NO-REWIND + Aperiodic `S_3` + Honest Over-Imprinting)
- Locked Dev Comparators: `BestStatic=(0.92, 0.54)`, `AlwaysHot=(0.92, 0.6)`, `OpenLoop_CorrectPhase_DevFit` role schedule=`[2, 0, 2, 0, 0, 1]` (dev joint `0.6889`).
- **Honest Over-Imprinting Mechanism Telemetry (`Opus M3`):** `AlwaysHot` mature Day-1 key cosine=`0.9995` (vs Endogenous `0.9991`), while `AlwaysHot` incurs `10.55/12` Day-1 retrieval collisions from thermally-nucleated immature duplicate clones (vs Endogenous `0.00/12`, total imprints `20.3` vs `11.6`). Thus `S4` measures **thermally-nucleated over-imprinting clone protection**, NOT mature-key drift!
- **Caps & `AnswerHomeostasis` Transparency (`Opus m5`):** `I_outer drift=0.00e+00`, `max h_bar=0.6800 <= 0.96`, `max raw norm=1.1460 -> capped=1.0500 <= 1.05` (uncapped diagnostic `Endogenous_NoCap_Diag` joint=`0.9644` — cap bounds synaptic norm cleanly over long horizons without claiming short-horizon accuracy dependence).

| Arm (`CTH-4` Randomized Hidden Schedule, Competing `M = 32`) | Utility | Aperiodic `S_3` | Day-1 Ret | Day-2 Rec | Joint Life | Clone Collisions | Imprints |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Endogenous_HiddenSchedule_NonAbelian` | `0.9431` | `0.9083` | `1.0000` | `0.9417` | **`0.9616`** | `0.00` | `11.6` |
| `OpenLoop_CorrectPhase_DevFit` | `0.3778` | `0.3333` | `0.3833` | `0.3042` | **`0.3551`** | `7.35` | `11.8` |
| `StatelessFamiliarity_Selector` | `0.3972` | `0.5583` | `0.3833` | `0.3042` | **`0.3616`** | `7.40` | `12.2` |
| `BestStatic_81pt_DevGridWinner` | `0.4375` | `0.1667` | `0.1167` | `0.4875` | **`0.3472`** | `10.60` | `20.4` |
| `AlwaysHot_OverImprint_Null` | `0.4236` | `0.4292` | `0.1208` | `0.4875` | **`0.3440`** | `10.55` | `20.3` |
| `AbelianNonIdWire_Stationary` | `0.6556` | `0.0083` | `0.5000` | `0.9417` | **`0.6991`** | `2.90` | `14.6` |
| `BeatTaggedTorus_Abelian_CTH4` | `0.6597` | `0.0208` | `0.5167` | `0.9042` | **`0.6935`** | `1.75` | `19.2` |
| `Endogenous_NoCap_Diag` *(uncapped diagnostic)* | `0.9514` | `0.9333` | `1.0000` | `0.9417` | **`0.9644`** | `0.00` | `11.6` |

## 5. Honest Scientific Scope Disclosures

1. **`CTH-2` Non-Abelian Scope:** `CTH-2` establishes non-Abelian operator necessity strictly for **counter-free, time-translation-invariant continuous operator composition under aperiodic variable-lag arrivals** (`z <- Q(g_event * x_t) z` driven by ONE scalar resonance pulse without beat-index tags). An external architecture endowed with a discrete ordinal event counter (`event_idx = 1, 2, 3`) plus separate per-index matrices could solve finite-length words using positional embeddings.
2. **`CTH-3` Calibration Scope:** Unsupervised 2D 3-means discovers the three internal dynamical basins with ZERO regime labels and ZERO task rewards; mapping each discovered cluster `0/1/2` to its operating point `(T, h_bar)` on `DEV_SEEDS` uses the environment's scalar task reward signal (applied symmetrically to both `Endogenous_NoRewind_C4` and `StatelessFamiliarity_Selector`).
3. **`CTH-4` Over-Imprinting & Norm-Cap Scope:** `S4` quantifies protection against **thermally-nucleated immature duplicate-clone over-imprinting** (not mature-key drift), verified directly via `mean_mature_day1_key_cos` and `n_day1_overimprint_clone_collisions`. `AnswerHomeostasis` (`<= 1.05`) actively caps raw Hebbian norms (`> 1.05`) to prevent long-horizon divergence while remaining neutral over the 36-trial episode (`Endogenous_NoCap_Diag` reported alongside).

## 6. Empirical Behavioral Gates (Strictly Falsifiable Empirical Checks Only)

| Empirical Gate | Category | Rule | Observed | Status |
|---|---|---|---|---|
| `cth1_resonant_latch_beats_literal_t0_and_committick_ema` | `temporal_var_onset` | `commit>=0.85 & primary>=+0.15 & vs_t0>=+0.50 & s1_l32_vs_ctema>=+0.20` | `commit=0.999,prim=+0.322,vs_t0=+0.775,s1_l32=+0.483` | PASS |
| `cth2_aperiodic_nonabelian_beats_beat_torus_additive_and_ema` | `temporal_aperiodic_wire` | `full>=0.82 & primary>=+0.15 & vs_beat>=+0.20 & vs_ema>=+0.15 & s2_indep>=+0.20` | `full=0.944,prim=+0.412,vs_bt=+0.685,vs_ema=+0.454,s2=+0.688` | PASS |
| `cth3_norewind_endo_beats_stateless_and_static_all_4_slices` | `homeostat_factorial` | `m64>+0.20 & m256>+0.20 & occ25>+0.20 & occ75>+0.20` | `m64=+0.594,m256=+0.670,o25=+0.648,o75=+0.655` | PASS |
| `cth3_zero_retune_m256_transfer_beats_stateless_and_oracle_static` | `homeostat_transfer` | `min64>=0.75 & min256>=0.75 & s3_m256_vs_sl>=+0.20 & vs_oracle_static>+0.20` | `min64=0.870,min256=0.858,s3=+0.650,orac=+0.578` | PASS |
| `cth3_stateless_and_static_collapse_ceiling` | `homeostat_impossibility` | `sl_joint<=0.62 & st_joint<=0.62 & st_minR<0.35` | `sl=0.302,st=0.233,st_minR=0.000` | PASS |
| `cth4_hidden_schedule_life_all_3_components_strong` | `homeostat_life` | `util>=0.82 & d1>=0.82 & d2>=0.78` | `util=0.943,d1=1.000,d2=0.942` | PASS |
| `cth4_beats_openloop_stateless_static_and_beat_torus` | `homeostat_closed_loop` | `primary>=+0.12 & vs_openloop>=+0.18 & vs_stateless>=+0.18 & vs_static>=+0.20 & vs_beat_torus>=+0.12` | `prim=+0.257,ol=+0.606,sl=+0.600,st=+0.614,bt=+0.268` | PASS |
| `cth4_overimprinting_protection_nondegenerate` | `homeostat_overimprinting` | `s4_d1_vs_hot>=+0.25 & hot_clone_collisions>=2.0` | `s4_d1=+0.879,hot_clones=10.55` | PASS |

## 7. Deterministic Unit, Construction, Algebraic & Hygiene Checks (Strictly Separate from Empirical Gates)

| Unit Check | Category | Rule | Observed | Status |
|---|---|---|---|---|
| `zero_bare_asserts_all_executed_files` | `hygiene` | `== 0` | `0` | PASS |
| `zero_forbidden_ast_and_argmax_text_in_d450_body` | `body_purity` | `ast==0 & text_argmax==0` | `ast=0,txt=0` | PASS |
| `zero_if_ifexp_where_branch_purity_cth4_and_body` | `branch_purity` | `cth4(If,IfExp,where)==(0,0,0) & body_bad==0` | `cth4=(0,0,0),body_bad=0` | PASS |
| `pure_physics_ast_clean_all_executed_files` | `hygiene` | `== True` | `True` | PASS |
| `live_setprofile_zero_pickle_and_banned` | `hygiene` | `dev(45001) & fresh(45011 in fresh mode) clean` | `dev45001=True,fresh45011=True` | PASS |
| `seed_disjointness_clean_d400_to_d449` | `custody` | `== True` | `True` | PASS |
| `py_vs_pyo_bit_exact` | `determinism` | `== True` | `True` | PASS |
| `dp_wilcoxon_unit_check_verified` | `numerical_identity` | `== True` | `True` | PASS |
| `no_duplicate_contrast_vectors_and_nonredundant_r_lt_080` | `statistical_hygiene` | `dup==0 & max_ps_r<0.80` | `dup=0,max_ps_r=0.600` | PASS |
| `strict_equal_unit_norm_cth1_cth2_cth3` | `construction` | `max| ||x||-1 | <= 1e-14` | `c1=4.4e-16,c2=3.3e-16,c3=3.3e-16` | PASS |
| `cth1_resonant_latch_input_sensitive_bistable_and_so64_inv` | `construction` | `rot<1e-13 & noise<0.01 & cue4>0.98 & decoy<0.01 & cue8>0.98 & |cue-dist|<0.04 & std8>0.10` | `rot=6.4e-24,noise=1.8e-09,cue4=0.999,decoy=3.3e-06,sub=(0.936,0.936)` | PASS |
| `so64_nonabelian_abelian_and_beat_torus_wire_algebra` | `algebraic` | `orth<1e-12 & det==1 & na_c>4 & ab_c<=1e-13 & bt_c<=1e-13 & drift==0` | `orth=2.5e-14,na=9.65,ab=2.3e-14,bt=7.5e-15,drift=0.0e+00` | PASS |
| `ep_and_full_episode_bptt_fd_gradcheck_cos_ge_0999999` | `analytic_ep` | `ep>=0.999999 & bptt1>=0.999999 & bptt2>=0.999999` | `ep=1.000000000,bptt1=1.000000000,bptt2=1.000000000` | PASS |
| `cth3_matched_input_bank_similarity_profiles_all_regimes` | `matched_profile` | `max_top1_gap<0.015 & max_top2_gap<0.015` | `top1_gap=0.0026,top2_gap=0.0032` | PASS |
| `cth4_matched_input_bank_similarity_profiles_all_phases` | `matched_profile` | `max_top1_gap<0.020 & max_top2_gap<0.020` | `top1_gap=0.0093,top2_gap=0.0046` | PASS |
| `cth3_dynamical_nov_and_R_amplitude_sensitivity_and_3means_perm_inv` | `dynamical_emergence` | `|d_nov|>0.50 & |d_R|>0.50 & perm<=1e-14 & sig==(R,nov,selector_params)` | `d_nov=1.019,d_R=0.901,perm=0.0e+00` | PASS |
| `answer_homeostasis_binding_satcap_and_selection_sha256` | `custody_and_caps` | `raw>1.05 & cap<=1.05 & hbar<=0.96 & sha_ok` | `raw=1.146,cap=1.050,hbar=0.680,sha=faf94fce99` | PASS |
