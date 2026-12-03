# Stage S11 (`d446_thought_n2_archive_language_integration`) — FRESH CONFIRMATORY REPORT (n = 20) — PASS

- **Overall Pre-Registered Confirmatory Verdict:** **`PASS`** — Primary Holm `4/4` (`alpha = 0.05`), Secondary Directional BH-FDR `6/6` (`q = 0.05`, reversals: `0`), Empirical Physical Gates `8/8`, Unit & Construction Checks `14/14`.
- **Wave 22 Lean 4 Realization:** Directly realizes Wave 22 Theorems 1 (`PayloadFiber`, Per-Token PoE + `Z_2` Polarity, 4-Phase Interrogative Completeness), 3 (`IsSymSPD` `loheRHS` Polysemy), and 4 (`PacemakerCycle` Free-Roll Thought, `M = 72` Equal-Capacity Sleep Consolidation).
- **Timestamp (UTC):** `2026-12-03T14:39:21Z` | **Seeds (`n = 20`):** `44611..44630` | **Wall Time:** `56.629s`
- **Python / NumPy:** `3.11.2` / `2.3.5`
- **Pre-Fresh Lock Verified:** `True` (`17/17`, `lock_sha256 = 0828b786bfc05e715dc24e39d900a3164f454770778512e74390febc56bd036a`)
- **Locked Dev Grid `selection_sha256`:** `f12cf244e03053981b404daf416b27108e31ec8b4464c583ab0cadde23557f53` (grid wall time: `36.001s`, all core hyperparams strictly interior: `True`)
- **Bit-Exact `python3 == python3 -O` Parity:** `True`

## 1. Four Primary Confirmatory Contrasts (Holm-Bonferroni `m = 4`, `alpha = 0.05`)

| Rung | Contrast | Mean Diff | 95% t-CI | W/T/L | Raw Exact Wilcoxon `p` | Holm `p_adj` | Verdict |
|---|---|---:|---:|---:|---:|---:|---|
| `TNAL-1` | `TNAL_1_PacemakerFreeRoll_vs_BestComparator_DecisionAcc` | `+0.410625` | `[+0.3844, +0.4368]` | `20/0/0` | `1.91e-06` | `7.63e-06` | **CONFIRMED** |
| `TNAL-2` | `TNAL_2_StrictMinNonAbelianN2_vs_BestComparator_MultiHopAcc` | `+0.267188` | `[+0.2317, +0.3026]` | `20/0/0` | `1.91e-06` | `7.63e-06` | **CONFIRMED** |
| `TNAL-3` | `TNAL_3_SleepOrthArchive_vs_BestEqualCap72Comparator_4DayAcc` | `+0.105278` | `[+0.0977, +0.1129]` | `20/0/0` | `1.91e-06` | `7.63e-06` | **CONFIRMED** |
| `TNAL-4` | `TNAL_4_FullGroundedLang_vs_BestSingleFactorAblation_UnifiedScore` | `+0.118490` | `[+0.1146, +0.1224]` | `20/0/0` | `1.91e-06` | `7.63e-06` | **CONFIRMED** |

## 2. Six Strictly Non-Duplicate Secondary Mechanistic Contrasts (Directional BH-FDR `m = 6`, `q = 0.05`)

| Rung | Contrast | Mean Diff | 95% t-CI | W/T/L | Raw `p` | BH `q` | Status |
|---|---|---:|---:|---:|---:|---:|---|
| `TNAL-1` | `S1_TNAL1_PacemakerFreeRoll_vs_AblateCtxMidRoll_CausalDrop` | `+0.504687` | `[+0.4875, +0.5219]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `TNAL-2` | `S2_TNAL2_NonAbelianN2_vs_AbelianCommuting_DeepHopsL34` | `+0.582812` | `[+0.5118, +0.6538]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `TNAL-3` | `S3_TNAL3_SleepOrth_vs_SleepNoOrth_PureOfflineOrthGain` | `+0.111528` | `[+0.1056, +0.1174]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `TNAL-3` | `S4_TNAL3_SleepOrth_vs_SleepWireFrozen_ActiveSO64WireCausality` | `+0.664861` | `[+0.6547, +0.6751]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `TNAL-4` | `S5_TNAL4_SPDLohe_vs_EuclideanLohe_PolysemyRescue` | `+0.355729` | `[+0.3438, +0.3677]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `TNAL-4` | `S6_TNAL4_PerTokenPoEZ2_vs_SentenceGateNoZ2_GroundingAcc` | `+0.433594` | `[+0.4193, +0.4479]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |

## 3. Per-Rung Physical Arm Breakdowns, Causality Kill-Tests & Locked Dev Hyperparameters

### `TNAL-1` (`THOUGHT-1/2/3`: `PacemakerCycle`-Gated Observation-Off Free-Roll Thought & Counterfactual Branching)
- Real continuous-time `PacemakerOscillator` (`quintic_bistable` RK4, `rho_- = 0.25, rho_+ = 0.75, T = 2pi`) commits context into `I_outer` ONLY at `t = 0` onset (`max I_outer drift = 0.00e+00`, `inter-onset gate opens = 0.0`). External observations strictly OFF (`x_t = 0`) for `K_free = 8` ticks; Branch 0 `(AB)^4` vs Branch 1 `(BA)^4` (exact same multiset, uncancelled non-Abelian `SO(48)` wire, `||[T_A, T_B]||_F = 9.57`).
- Locked Dev Hyperparameters: `Pacemaker_Counterfactual_FreeRoll: lam_goal=1.0`, `SinglePath_Myopic_Null: lam_goal=0.25, value_sign=-1.0`, `RandomDrive_FreeRoll_Null: lam_goal=4.0`.
- Causality Kill-Tests: `WireFrozen_Identity_Ablation` drop = **`+0.5047`** | `AblateCtx_MidRoll_Null` (`S1`) drop = **`+0.5047`**.

| Arm (`TNAL-1` Observation-Off Counterfactual Free-Roll) | Decision Acc | Deceptive-Trial Acc | Mean Wire `||Q - I||_F` |
|---|---:|---:|---:|
| `Pacemaker_Counterfactual_FreeRoll` | **`0.9944`** | `0.9958` | `9.84` |
| `SinglePath_Myopic_Null` | **`0.5697`** | `0.9842` | `10.32` |
| `AblateCtx_MidRoll_Null` | **`0.4897`** | `0.4802` | `9.84` |
| `UndrivenSettle_Null` | **`0.4897`** | `0.4802` | `0.00` |
| `RandomDrive_FreeRoll_Null` | **`0.4884`** | `0.4857` | `9.76` |
| `WireFrozen_Identity_Ablation` | **`0.4897`** | `0.4802` | `0.00` |
| `AbelianCommutingWire_Diag` | **`0.5238`** | `0.5148` | `8.35` |

### `TNAL-2` (`N2-3/4`: Certified Strict-Minimum Multi-Hop Non-Abelian `D_4` Predictive Steering)
- Coupled-oscillator strict-minimum potential on `(S^1)^3` (`M_roots = 8`, exact `lambda_min(H) = 2.0 >= 0.5 > 0`, ZERO saddles/transients) coupled to 6-copy `D_4` regular representation in `SO(48)` (`||[R_r, R_f]||_F = 9.80`, learned `||[R_hat_r, R_hat_f]||_F = 9.36`, `AbelianCommutingWire_Null` `||[R_ab_r, R_ab_f]||_F = 5.01e-15 <= 1e-13`, `||R_ab - I||_F = 6.61 > 4.0`).
- Locked Dev Hyperparameters: `StrictMin_NonAbelian_N2_Steerer: lam_trans=10.0`, `OneStepLookup_Null: lam_trans=2.0`, `AbelianCommutingWire_Null: lam_trans=10.0`, `CycleCut_MechanismAblation: lam_trans=10.0`.
- Causality Kill-Tests: `WireFrozen_Identity_Ablation` drop = **`+0.5958`** | Deep-Hop `L = 3,4` Non-Abelian vs Abelian (`S2`) = **`+0.5828`**.

| Arm (`TNAL-2` Strict-Minimum Multi-Hop Steering) | Overall (`L=2,3,4`) | `L = 2` | `L = 3` | `L = 4` | Deep (`L = 3,4`) |
|---|---:|---:|---:|---:|---:|
| `StrictMin_NonAbelian_N2_Steerer` | **`0.8286`** | `0.6219` | `0.9141` | `0.9500` | `0.9320` |
| `CycleCut_MechanismAblation` | **`0.5359`** | `0.5766` | `0.5391` | `0.4922` | `0.5156` |
| `AbelianCommutingWire_Null` | **`0.3375`** | `0.3141` | `0.3750` | `0.3234` | `0.3492` |
| `OneStepLookup_Null` | **`0.5005`** | `0.5062` | `0.4906` | `0.5047` | `0.4977` |
| `UntrainedWire_Null` | **`0.2042`** | `0.1859` | `0.1969` | `0.2297` | `0.2133` |
| `WireFrozen_Identity_Ablation` | **`0.2328`** | `0.2281` | `0.2188` | `0.2516` | `0.2352` |

### `TNAL-3` (`ARCHIVE-2/3`: Honest No-Eviction Equal-Capacity `M_total = 72` 4-Day Sleep Consolidation)
- Strictly equal capacity `M_total = 72` slots (`36,864` key bytes, ZERO Day-1 FIFO eviction) across ALL equal-capacity arms (`Sleep_OrthDenoise_Archive` = `18` hot Day-4 + `54` cold `ProductBundleFoldCoreArchive` Days 1..3 = `72` exact for 100% 4-day page symmetry; Wave 22 `M = 72 = 24 + 48` `equiangularBank` algebra verified in `unit_checks`). Exact symmetric 4-day evaluation (`18` concepts/day × `5` noisy queries = `90`/day = `360` queries/seed). Mean within-day overlapping pairwise cosine = `0.315`. ZERO `Q^T Q` self-inverse wire tricks: live forward non-Abelian day-sequence wire (`AB, BA, AA, BB`) routes pages!
- Locked Dev Hyperparameters: `Sleep_OrthDenoise_Archive: lam_orth=0.04`, `AwakeOnlineMerge_EqualCap72: w_ctx=0.25`, `StayAwake_EqualCap72_NoEvict: w_ctx=0.25`.
- Causality Kill-Tests: Pure Offline Orthogonalization (`S3`) = **`+0.1115`** | Active `SO(64)` Wire Frozen (`S4`) drop = **`+0.6649`** | Non-Identity Commuting Wire Drop (`Sleep_AbelianWire_Diag`, `AB` vs `BA` collision) = **`+0.4938`**.

| Arm (`TNAL-3` Symmetric 4-Day Recall, `M_total = 72`) | 4-Day Mean | Day 1 | Day 2 | Day 3 | Day 4 | Total Slots (Hot/Cold) | Evictions |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Sleep_OrthDenoise_Archive` | **`0.8932`** | `0.8861` | `0.8878` | `0.9017` | `0.8972` | `72 (18/54)` | `0` |
| `Sleep_NoOrth_Ablation` | **`0.7817`** | `0.7694` | `0.7717` | `0.7850` | `0.8006` | `72 (18/54)` | `0` |
| `AwakeOnlineMerge_EqualCap72` | **`0.7843`** | `0.7772` | `0.7800` | `0.7828` | `0.7972` | `72 (72/0)` | `0` |
| `StayAwake_EqualCap72_NoEvict` | **`0.5672`** | `0.5744` | `0.5700` | `0.5533` | `0.5711` | `72 (72/0)` | `0` |
| `Sleep_WireFrozen_Ablation` | **`0.2283`** | `0.2500` | `0.2261` | `0.2272` | `0.2100` | `72 (18/54)` | `0` |
| `RecentOnly_NoArchive_Null` | **`0.1999`** | `0.0000` | `0.0000` | `0.0000` | `0.7994` | `18 (18/0)` | `54` |
| `Sleep_AbelianWire_Diag` | **`0.3994`** | `0.2044` | `0.1944` | `0.8411` | `0.3578` | `72 (18/54)` | `0` |

### `TNAL-4` (`LANGUAGE-1/2/3`: Grounded Per-Token PoE + `Z_2` Polarity + `IsSymSPD` `loheRHS` Polysemy + 4-Phase Interrogative Completeness)
- Unified grounded language score = `(1/3) * polysemy_acc + (1/3) * poe_z2_factual_acc + (1/3) * interrogative_completeness_acc` (ZERO literal canned string fallback!).
- Locked Dev Hyperparameters: `polysemy_spd: lam_spd=0.05`, `sentence_gate_noz2: sg_temp=0.6, sg_theta=0.88, er_thresh=0.5`, `interrog_unconstrained: unconst_av_bias=0.45`.
- Sub-Mechanism Breakdown: SPD vs Euclidean Polysemy (`S5`): **`0.9467` vs `0.5910`** (`+0.3557`) | Per-Token PoE Factual Acc / Ungrounded Leak / `Z_2` Polarity Acc: **`1.0000` / `0.0000` / `0.9961`** vs `SentenceGate_NoZ2`: **`0.6289` / `0.0000` / `0.5000`** (`S6 = +0.4336`) | 4-Phase Interrogative Syntax / Grounded Acc: **`1.0000` / `1.0000`** vs Unconstrained **`0.3146`** & `d440` BannedMainVerb **`0.0000`**.

| Arm (`TNAL-4` Unified Grounded Language & Single-Factor Ablations) | Polysemy (4A) | PoE+`Z_2` (4B) | 4-Phase Interrog (4C) | Unified Score |
|---|---:|---:|---:|---:|
| `Full_Grounded_PoE_Z2_SPD_4Phase` | `0.9467` | `0.9980` | `1.0000` | **`0.9816`** |
| `Ablate_EuclideanPolysemy_Only` | `0.5910` | `0.9980` | `1.0000` | **`0.8630`** |
| `Ablate_SentenceGateAndNoZ2_Only` | `0.9467` | `0.5645` | `1.0000` | **`0.8371`** |
| `Ablate_UnconstrainedNo4Phase_Only` | `0.9467` | `0.9980` | `0.3146` | **`0.7531`** |
| `Ablate_BannedMainVerb_Only` | `0.9467` | `0.9980` | `0.0000` | **`0.6483`** |
| `Euclidean_SentenceGate_NoZ2_No4Phase` | `0.5910` | `0.5645` | `0.0000` | **`0.3852`** |

## 4. Empirical Physical-Law Gates (Strictly Falsifiable Empirical Checks)

| Empirical Gate | Category | Rule | Observed | Status |
|---|---|---|---|---|
| `tnal1_freeroll_acc_and_wire_ablate_causality` | `thought_freeroll` | `acc>=0.85 & wireDrop>=0.30 & ablateDrop>=0.30 & vsMyopic>=0.25` | `acc=0.994,wDrop=+0.505,aDrop=+0.505,vsMyo=+0.425` | PASS |
| `tnal1_non_myopic_beats_all_5_comparators` | `thought_counterfactual` | `margin>=0.25 & wins>=0.90*n` | `margin=+0.411,wins=20/20` | PASS |
| `tnal2_multihop_n2_steering_and_wire_causality` | `n2_steering` | `acc>=0.82 & wireDrop>=0.30 & vsCycleCut>=0.20` | `acc=0.829,wDrop=+0.596,vsCC=+0.293` | PASS |
| `tnal2_nonabelian_deep_hop_separation` | `n2_nonabelian` | `L34_vs_Abelian>=0.30 & L34_vs_OneStep>=0.35` | `L34_vs_Ab=+0.583,L34_vs_1S=+0.434` | PASS |
| `tnal3_sleep_orth_beats_equalcap72_awake_all_4_days` | `archive_consolidation` | `acc>=0.85 & vsAwakeMerge>=0.08 & vsStayAwake>=0.20 & minDay>=0.80` | `acc=0.893,vsMerge=+0.109,vsStay=+0.326,minDay=0.886` | PASS |
| `tnal3_offline_orth_and_active_so64_wire_causality` | `archive_causality` | `orthGain>=0.08 & wireDrop>=0.30` | `orthGain=+0.112,wireDrop=+0.665` | PASS |
| `tnal4_unified_lang_beats_all_single_factor_ablations` | `language_integration` | `full>=0.88 & minAblMargin>=0.08` | `full=0.982,minAblM=+0.119` | PASS |
| `tnal4_spd_polysemy_and_poe_z2_empirical_rescue` | `language_grounding` | `spd>=0.88 & vsEuc>=0.25 & poeZ2>=0.88 & vsSG>=0.25` | `spd=0.947,vsEuc=+0.356,poeZ2=0.998,vsSG=+0.434` | PASS |

## 5. Deterministic Unit, Analytic, Construction & Custody Checks (Strictly Separate from Empirical Gates)

| Unit Check | Category | Rule | Observed | Status |
|---|---|---|---|---|
| `zero_bare_asserts_all_executed_files` | `hygiene` | `== 0` | `0` | PASS |
| `zero_forbidden_ast_argmax_and_linalg_in_d446_body` | `body_purity` | `ast==0 & argmax==0 & linalg==0` | `ast=0,argmax=0,linalg=0` | PASS |
| `pure_physics_ast_clean_all_executed_files` | `hygiene` | `== True` | `True` | PASS |
| `live_evaluate_single_seed_zero_pickle_and_banned` | `hygiene` | `== True` | `True` | PASS |
| `seed_disjointness_clean_d400_to_d445` | `custody` | `== True` | `True` | PASS |
| `py_vs_pyo_bit_exact` | `determinism` | `== True` | `True` | PASS |
| `dp_wilcoxon_unit_check_verified` | `numerical_identity` | `== True` | `True` | PASS |
| `pacemaker_quintic_bistable_exact_roots_slopes_period` | `analytic_pacemaker` | `roots/slopes/period & onsetGate exact` | `roots=0.0e+00,per=7.6e-08,inter=0` | PASS |
| `n2_strict_minimum_hessian_positive_definite` | `analytic_n2` | `8 roots & grad<1e-14 & lam_min>=0.5` | `n=8,grad=4.5e-16,lam_min=2.000` | PASS |
| `so64_wire_orth_det_noncommutativity_i_outer_zero_drift` | `construction` | `orth<1e-12 & det==1 & comm>4 & drift==0 & ns<1e-11` | `orth=1.8e-14,det=1.000000000000,comm=9.34,drift=0.0e+00,ns=3.4e-15` | PASS |
| `haar_so64_payload_fiber_vault_invariance` | `construction` | `geom_err<1e-11 & sym==100% & bitpack_fail` | `geom=3.2e-14,sym=True,m1_fail=True` | PASS |
| `tnal3_equal_capacity_m72_exact_byte_receipt` | `construction` | `M=72 & 36864B & 0 evict & sym 4-day & W22 M72` | `m72_all=True,w22_m72=True` | PASS |
| `tnal4_is_sym_spd_z2_poe_and_4phase_automaton_regex` | `analytic_language` | `IsSymSPD & Z2 equiv & PoE veto & 4-phase regex` | `spd=True,z2=0.0e+00,poe=True,auto=True,re=True` | PASS |
| `dev_selected_hyperparams_sha256_interiority_nondup` | `custody` | `sha match & all core interior & 0 dup contrasts` | `f12cf244e0,int=True,dups=0` | PASS |
