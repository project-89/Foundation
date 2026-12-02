# Stage S6: Wave 20 True Online Living Mind (`d437_stage_s6_wave20_true_online_living_mind`)

**Confirmatory Verdict:** **`PARTIAL / GATE-FLAGGED OUTCOME (6/6 PRIMARY HOLM CONFIRMED, 63/66 SANITY GATES)`** | Holm-Bonferroni `m = 6` (`alpha = 0.05`, exact `2^20` DP Wilcoxon on `n = 20` fresh disjoint seeds `43711-43730`) | Directional Secondary BH-FDR (`q = 0.05`): **`15/15` positive confirmations** (`0` significant reversals) | Non-Tautological Implementation, Anti-Passive-Metadata, Causality & Physics-Law Gates: **`63/66`** | `d436` Closure Tally: **`2/4` Major (`M1-M4`) CLOSED**, **`3/3` Minor (`m1, m3, m4`) CLOSED**.

> **ATTENTION — Failed Sanity Gates (`3`):** `s61_m26_pure_curvature_growth_all_seeds` (actual=`False`, threshold=`== True`), `s61_online_monotonic_learning_curve_all_seeds` (actual=`False`, threshold=`== True`), `s62_byz_anchor_m4_rescued_all_seeds` (actual=`False`, threshold=`== True`).

> **Scope, Purity & Conditional Accounting Notice:** Pure physics, mathematics, and analytical geometry strictly on Python stdlib + NumPy + read-only `zero_nn` (`nematic_lohe.py`, `causal_nematic.py`). **`d437_body.py` audit:** `0` explicit, disguised, or manual `argmax`/sorting hits (`d437_discovery.py` holds all offline statistics). **Explicit `RestingGap` Credit:** Inter-cue gap relaxation uses the continuous radial resting-ring attractor `RestingGap` (`r_gap_rest = 0.025, sigma_gap = 0.01, lambda_gap = 6.0, gap_steps = 24`), gap-matched on EVERY `Probe A` and `Probe D-PTB` comparator and directly attributed via `RestingGap - OldGap` (`old_gap_sigma = 0.12`). **`Probe D-PTB` Sequential Look Disclosure:** Penn Treebank `ptb.test.txt` (`78574` tokens) is explicitly disclosed as **3rd sequential confirmatory look** (`test_parsed_at_load = False` in dev/lock); WT-2 `Probe D` (11th sequential look) is strictly non-primary. Every number, hyperparameter, and closure badge in this report is computed programmatically from `audit_extract.json`.

## 1. Pre-Fresh Cryptographic Lock, Purity & Determinism Receipts

- **Pre-Fresh `PREREG_LOCK.json`:** `verified = True` (**`47/47 ALL MATCH`**, `8` `d437` scripts + `19` external read-only modules/references + `16` frozen datasets + `4` dev artifacts; SHA-256 `f6f42c3dfc45d3b5aada68ce8c9bef290f17d2afd0230c709a621d950c9bb496`, locked at `2026-12-02T18:26:00Z`, `fresh_files_present_at_lock = []`, `test_parsed_at_load = False`).
- **Seed Disjointness, Expanded AST & Docstring Parity Audit:** `clean = True` (`self = True`, `d431 = True`, `d432 = True`, `d433 = True`, `d434 = True`, `d435 = True`, `d436 = True`, `0` overlaps across `18075` external `.json` and `0` across `2167` external `.py` files; `0` bare `ast.Assert`s, `0` forbidden imports/symbols across `26` audited `.py` files; `0` `argmax`/sort hits in `d437_body.py`; docstring/signature parity `clean = True` across `57` docstring citations and `15` signature defaults).
- **Live Subprocess `sys.modules` + `sys.setprofile` Purity:** `strict_banned_sys_modules_hits = []`, `pickle_added_by_d437_imports = []`, `pickle_runtime_calls_traced = 0`, `non_stdlib_top_level_modules = ['check_seed_disjointness', 'cython_runtime', 'd425_data', 'd430_data', 'd431_body', 'd431_data', 'd432_data', 'd433_data', 'd434_body', 'd434_data', 'd435_data', 'd436_body', 'd436_data', 'd436_discovery', 'd437_body', 'd437_data', 'd437_discovery', 'd437_probes', 'numpy', 'run_d437']`.
- **Bit-Exact `python3 == python3 -O` Parity (Fresh Seed `43711`):** `identical = True`, `pooled_vs_parity_exact = True`, SHA-256 = `ab9117770bb41e5e6d692c1552b56a6bc2e732ea0209bf1917a710f1e13c8aba`.
- **Isolated Fresh-Subprocess `Probe E` Detachment (Fresh Seed `43711`):** `passed = True`, `wt2_cache_empty = True`, `ptb_cache_empty = True`, `exact_match_pooled = True`, `r3_diff = 0.0`, `r3_tamper_rejected = True`.
- **Confirmatory Runtime:** `1298.358 s` across `n = 20` fresh seeds (`43711-43730`), `4` workers (`OMP/OPENBLAS/MKL/NUMBA/VECLIB = 1`).

## 2. Honest `LEDGER.md` Mechanism Classification, 5-of-5 Organ Matrix & Conditional `d436` Closure Accounting

| Mechanism | Code Location | Honest `LEDGER.md` Category | Exact Programmatic Parameters & Stability Guards |
|---|---|---|---|
| Stuart-Landau + lit-only lateral-inhibition ODE (`C0`, `_integrate_c0_ode`) | `d437_body.py` | **PHYSICS (with numerical stability clamps)** | `dt = 0.05`, `n_steps = 90`, `g_drive = 8.0`, `gamma_inh = 4.0`, `theta_lit = 0.25`, `sigma_noise = 0.008`; explicitly discloses `amp_max = 4.0` radial clamp & `[-20, 2]` exponent clip; `0` `argmax`/sort hits in `d437_body.py`. |
| Continuous decoupled inter-cue gap ODE (`_run_decoupled_gap_ode`, `use_resting_gap`) | `d437_body.py` | **PHYSICS / BROADCAST (radial resting-ring attractor + stability guards)** | **`RestingGap`** (`r_gap_rest = 0.025`, `sigma_gap = 0.01`, `lambda_gap = 6.0`, `gap_steps = 24`, `mag <= 1e-12` zero-div guard, `amp_max = 4.0` clamp) vs **`OldGap`** (`r = 0.0`, `old_gap_sigma = 0.12`). |
| Wave 20 Theorem 2 Continuous-Time Homeostatic Oscillator (`cont_hbar_osc_sat_cap_step`) | `d437_body.py` | **BROADCAST / QUALIFIED BORDERLINE COMPUTED** (`LEDGER.md` §3) | `h_bar_kappa = 0.18`, `h_bar_base = 0.78`, `h_bar_crowd_gain = 1.4`, `h_bar_min = 0.72`, `h_bar_max = 0.96`, `h_cap_uncrowded = 0.88`, `h_cap_crowd_max = 0.85`, `h_cap_min = 0.85`, `h_occ_rho_lo = 0.45`, `h_occ_rho_hi = 0.65`, `h_tgt_eps = 0.004`, `h_match_delta_safe = 0.11`, `h_match_ema_beta = 0.35`. |
| Wave 16-A Adaptive `loheRHS` Settling (`adaptive_settle=True`) | `d437_body.py` | **PHYSICS / BROADCAST** | Global scalar order-parameter halting (`theta_settle = 1.0`, `dom_frac = 0.98`, `k_hold = 4`) tested under exact constant `g1_eff` (`h1_ref = 0.72`, `delta_grid = [0.45, 0.35, 0.25, 0.15, 0.1, 0.05]`). |
| Local lit-only leaky Hebbian trace update (`C1`) & maturity branch | `d437_body.py` | **PHYSICS + QUALIFIED COMPUTED CONTROL FLOW** | `trace_leak = 0.3`, `spare_recruit_mu = 0.9`, `birth_trace_norm = 0.05`, `in_use_norm_thresh = 0.2` (explicit Python boolean mask & novelty branch; de-confounded at `trace_leak = 0.00` in `D10`). |
| True In-Episode Streaming Sensory Riemannian `dexp^-1` + Fiber-Local Module 26 Chiral Ascent (`step_online_gauge_observation`) | `d437_body.py` | **PHYSICS (Continuous Causal Lie-Algebra Flow Inside ONE Persistent Episode)** | `SO(4)^16` (`fiber_block_size = 4`), `eta_sens = 0.4`, `eta_m26 = 0.22`, `ridge_frac = 0.25`, `m26_max_step_norm = 0.35`, `update_stride = 3`; ZERO `body_adapt`, ZERO `enable_live_module26=False`; `wire.live_om_a` starts at `0` at `t = 0`. |
| Active Live-`so(D)` Gauge Wire (`MetriplecticGaugeWireS6`) & Strictly Causal 1-Token Processor (`step_causal_token`) | `d437_body.py` | **REVERSIBLE ISOMETRIC FIBER + STRICTLY CAUSAL 1-TOKEN DISPATCH** | Evaluates `expm_skew_so_d(self.live_om_a[tid][s])` directly (tamper-reactive byte cache); `step_causal_token` accepts strictly 1 `tok_id: int` (prefix-invariance max diff = `0.0`). Discloses dict lookup & external `z_work`/`u_depth` buffers. |
| Distribution-Free Multi-Scale Discovery Guard (`discover_gauge_operators_from_stream_s6`) | `d437_discovery.py` | **OFFLINE CAUSAL ANALYTICAL GEOMETRY** | Strictly outside `d437_body.py`; lower-bulk null-normalized order-statistic jump detector (`bg_min_frac = 0.55`, `g_oob_abs_floor = 0.004`, `g_oob_z_thresh = 3.0`, `jump_abs_min = 0.006`, `jump_z_thresh = 4.5`, `gap_vs_inner_min = 2.2`). |
| Wave 20 Theorem 1(b1) Linear Gram-Lockstep Repulsion + Soft-Gated Hybrid & Theorem 1(b2) Grounded Anchors | `d437_discovery.py` | **OFFLINE CAUSAL ALGEBRAIC GEOMETRY + LIVE `C0` SUPERPOSITION** | `tau_gate = 0.33`, `gate_width = 0.08`, `p_soft = 0.5`, `gamma_lock = 0.22`, `lock_width = 0.12` on `exp_next_15` & `D6` (`tau_gate = 0.65`, `gate_width = 0.08`, `p_soft = 1.0` in `S6-1`). |
| Train-only pullback `W = G^(-1/2)` (`r_dom = 10, kappa = 1.8`), Frozen Zero-NN WT-2 & PTB Ear/Mouth | `d437_data.py` | **OFFLINE CAUSAL GEOMETRY / FIXED LINEAR EAR** | Strictly train-only (`test_parsed_at_load = False` in dev/lock); PTB explicitly disclosed as 3rd sequential confirmatory look, WT-2 `Probe D` as 11th non-primary look. |

### 2.1 Honest 5-of-5 Organ-Coupling Matrix (`S6-1..S6-6`)

| Rung / Probe | Organ 1: True In-Episode Online Sensory + Module 26 `Om_dot_a` | Organ 2: `d437_discovery` (Multi-Scale Guard) | Organ 3: Wave 20 Lockstep / Soft-Gated `tau_s` | Organ 4: Live `wire.transport_step` | Organ 5: `I_outer (+) Q_in` Live `C0/C1` | Coupled Inside ONE Episode? |
|---|---|---|---|---|---|---|
| **`S6-1`** (True Online Mind) | **ACTIVE IN-EPISODE** (`t = 0` unlearned -> `40+` causal online steps; zeroing `live_om_a` drops comp by min `0.8958`) | **Active** (90% anonymous WT-2 fillers) | **Active** (verifier-free `K = 3` soft-gated) | **Active** (`expm(live_om_a)`, min `448` live steps/seed) | **Active** (`12+12`, `0.0` outer drift) | **YES — ALL 5 OF 5 ORGANS IN ONE EPISODE!** |
| **`S6-2`** (`exp_next_15` + Byz) | Inactive | Inactive (per-sector Procrustes) | **Active** (`Wave20Lockstep` clean + Byz sweep + grounded anchors) | Inactive (sector mats routed to `C0`) | **Active** (`32+0` / `48+0`, live `C0`) | Modular (`Wave20Lockstep -> C0`) |
| **`S6-3`** (Gap-Matched `Probe A` / `M = 64`) | Inactive | Inactive | Inactive | Inactive (`wire = None`) | **Active** (`128+0` / `64+0`, Wave 20 `ContHbarOsc`) | Core Memory Spine |
| **`S6-4`** (Causal Stream `Probe B`) | Inactive | **Active** (warmup binding-op discovery) | Inactive (single clean sector) | **Active** (`8.0` strictly causal steps/ep, min `384`/seed) | **Active** (`12+12`, `0.0` prefix diff) | Organs 2, 4, 5 YES (Zero Lookahead) |
| **`S6-5`** (Gap-Matched PTB & Clean `D13`) | Inactive | Inactive | Inactive | Inactive (`wire = None`, `80+0` fast bank) | **Active** (`80+0` PTB / `64+0` `D13`) | Core Language Fast Bank |
| **`S6-6`** (`Probe E`, `45°`, 25-Regime Guard) | Inactive | **Active** (25-regime multi-scale discovery guard) | Inactive | Inactive (`wire = None`) | **Active** (`128+0` / `192+0`, `OldGap` + `RestingGap`) | Core Detached Spine |

### 2.2 Machine-Evaluated `d436` Major (`M1-M4`) & Minor (`m1, m3, m4`) Closure Accounting

| `d436` Finding | Target Cure | Computed Status | Measured Confirmatory Evidence (`audit_extract.json`) |
|---|---|---|---|
| **`d436 M1`** | True in-episode streaming sensory-coupled gauge + Module 26 chiral adaptation (no `body_adapt` split) | **`PARTIAL`** | Primary `S6-1` (`FullOnline_tEnd - PartialOnline_tMid`) = `+0.3266` (`p_holm = 1.1444e-05`, confirmed=`True`); `D1` (`WithM26 - NoM26`) = `+0.0849` (`q = 2.6009e-06`, status=`CONFIRMED_DIRECTIONAL`); monotonic `t0 < tmid < tend` on `17/20` seeds; `op_fro` `1.9972 -> 1.4258` (`L8_cos` `0.5934 -> 0.8333`); live-`Om` mutation min drop = `0.8958`. |
| **`d436 M2`** | Wave 20 linear Gram-lockstep repulsion against correlated-bias Byzantine attacks + grounded anchor majority | **`PARTIAL`** | Clean `S6-2` (`Wave20 - BestSingle`) = `+0.1500` (`p_holm = 0.001022`, confirmed=`True`, clean `Wave20 = 0.7167`, `min g_lock = 1.0000`); `bias_prob = 0.60`: `Wave20 = 0.7167` vs `D436_Soft = 0.1722` (`D4` status=`CONFIRMED_DIRECTIONAL`) vs `D435_P4 = 0.5444` (`D5` status=`CONFIRMED_DIRECTIONAL`); `D6` (`m = 4 vs m = 2` under S6 Wave 20 gating) status=`CONFIRMED_DIRECTIONAL`; `b = 0.85` gate=`True`; Wave 20 Thm 1(b1) `b = 1.00` converse & Thm 1(b2) `eps = 0.70` `m = 5 vs m = 4` verified (`True`). |
| **`d436 M3`** | Wave 20 Theorem 2 `ContHbarOsc_SatCap` curing `d436`'s `OldGap Probe E` collapse while preserving `43428` dual-gap & Tight `M = 64` | **`CLOSED`** | `S6 OldGap Probe E` = `0.8979` (`n_act = 62.70`) vs `d436 SmoothDamped OldGap` = `0.8557` (`n_act = 60.20`, gate `>= 0.86` passed=`True`); `43428` dual-gap `7 -> 0` passed=`True`; Tight `M = 64` mean starved = `0.000`; `S6-3` confirmed=`True`, `S6-6` confirmed=`True`. |
| **`d436 M4`** | Distribution-free multi-scale discovery guard (`0` clean FPs + heterogeneous SPREAD/MIXED/moderate-drift recall) | **`CLOSED`** | `D15` (`S6 - d436` on SPREAD `[0.25..1.25]` + `fill0.25_op0.80`) = `+0.8500` (`1.0000` vs `0.1500`, status=`CONFIRMED_DIRECTIONAL`); `clean_n0` total FPs across all 13 regimes x `20` seeds = `0`; `bimodal 50/50` FPs = `0`; `SPREAD = 1.0000`, `MIXED = 1.0000`, `fill0.25_op0.50 = 1.0000`, `fill0.25_op0.80 = 1.0000` (boundary disclosures: `theta = 0.20` = `0.9000`, `30@0.10+10@0.60` FPs = `200`). |
| **`d436 m1`** | Clean zero-positive-background-dump quadratic exact-constant-`g1_eff` `D13` adaptive settling | **`CLOSED`** | `max |delta g1_eff| = 7.105e-15` (`< 1e-12`), `strictly_monotonic_all_6 = True`, span `delta 0.05 - 0.45` = `+3.1895` ticks (`D13` status=`CONFIRMED_DIRECTIONAL`). |
| **`d436 m3`** | Strictly causal zero-lookahead `Probe B` with 4 distinct entities (`replace=False`) & explicit `z_swapped` decoy | **`CLOSED`** | `S6-4` confirmed=`True`, `D10` status=`CONFIRMED_DIRECTIONAL`, `D11` status=`CONFIRMED_DIRECTIONAL`, prefix invariance max diff = `0.0`, `L = 128` swap error = `0.00%`. |
| **`d436 m4`** | Automated docstring/signature-vs-config hyperparameter parity CI gate & unified S6 Wave 20 gating in `D6` | **`CLOSED`** | Docstring/signature parity gate passed=`True` (`57` docstring citations + `15` signature defaults verified, `0` mismatches); `D6` gating rule = `S6_Wave20_SoftHybrid_Lockstep` (status=`CONFIRMED_DIRECTIONAL`). |

## 3. Primary Confirmatory Family (`S6-1..S6-6`, Holm-Bonferroni `m = 6`, Exact `2^20` DP Wilcoxon)

| Rung | Primary Contrast | Mean Δ ± SD (`n = 20`) | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` | Holm Adj `p` | Verdict |
|---|---|---:|---|---:|---:|---:|---|
| **`S6-1`** | `S6_1_TrueOnlineInEpisode_FullOnlineTEnd_vs_PartialOnlineTMid_DualTaskJoint` | `+0.326563 ± 0.103301` | `[+0.278216, +0.374909]` | `20/0/0` | `1.9073e-06` | `1.1444e-05` | **CONFIRMED** |
| **`S6-2`** | `S6_2_RealExpNext15_Wave20LockstepHybridLiveC0_vs_PerFoldOracleBestSingle_Acc` | `+0.150000 ± 0.162322` | `[+0.074031, +0.225969]` | `15/3/2` | `0.001022` | `0.001022` | **CONFIRMED** |
| **`S6-3`** | `S6_3_ProbeA_GapMatched_RestingGapContHbarOscSym_vs_RestingGapS0AsymCC90_StrictAnchorsMRR` | `+0.069791 ± 0.037022` | `[+0.052464, +0.087117]` | `20/0/0` | `1.9073e-06` | `1.1444e-05` | **CONFIRMED** |
| **`S6-4`** | `S6_4_ProbeB_Lag128_StrictCausalStreamLiveTransport12_12_vs_UnfacM24NoGate_DualTaskJoint` | `+0.234375 ± 0.086922` | `[+0.193694, +0.275056]` | `20/0/0` | `1.9073e-06` | `1.1444e-05` | **CONFIRMED** |
| **`S6-5`** | `S6_5_ProbeD_PTB_3rdLook_RestingGapContHbarOscLiveOsc_vs_NoOscFrozenZeroNN_AllNLL` | `+0.001285 ± 0.000467` | `[+0.001066, +0.001503]` | `20/0/0` | `1.9073e-06` | `1.1444e-05` | **CONFIRMED** |
| **`S6-6`** | `S6_6_ProbeE_DetachedS6ContHbarOsc_vs_NoLatInh_Top1` | `+0.888542 ± 0.021534` | `[+0.878463, +0.898620]` | `20/0/0` | `1.9073e-06` | `1.1444e-05` | **CONFIRMED** |

## 4. Mechanistic Secondary Family (`D1..D15`, Directional BH-FDR `q = 0.05`)

| Secondary Contrast | Rung | Mean Δ ± SD | W / T / L | Exact Wilcoxon `p` | BH `q` | Dir OK | Status |
|---|---|---:|---:|---:|---:|---|---|
| `D1_S61_TrueOnlineInEpisode_FullWithM26_vs_OnlineRiemannianOnlyNoM26_DualTaskJoint` | `S6-1` | `+0.084896 ± 0.026455` | `20/0/0` | `1.9073e-06` | `2.6009e-06` | `True` | **`CONFIRMED_DIRECTIONAL`** |
| `D2_S61_TrueOnlineInEpisode_Full5Organ_vs_LesionUniformSectorNoTau_DualTaskJoint` | `S6-1` | `+0.203125 ± 0.063182` | `20/0/0` | `1.9073e-06` | `2.6009e-06` | `True` | **`CONFIRMED_DIRECTIONAL`** |
| `D3_S61_TrueOnlineInEpisode_Full5Organ_vs_LesionNoFillerSnapRawUngated_DualTaskJoint` | `S6-1` | `+0.216667 ± 0.034399` | `20/0/0` | `1.9073e-06` | `2.6009e-06` | `True` | **`CONFIRMED_DIRECTIONAL`** |
| `D4_S62_CorrelatedByz6_Bias060_Wave20LockstepHybrid_vs_D436SoftHybrid_Acc` | `S6-2` | `+0.544445 ± 0.200389` | `20/0/0` | `1.9073e-06` | `2.6009e-06` | `True` | **`CONFIRMED_DIRECTIONAL`** |
| `D5_S62_CorrelatedByz6_Bias060_Wave20LockstepHybrid_vs_D435PowerP4_Acc` | `S6-2` | `+0.172222 ± 0.154949` | `14/5/1` | `0.000305` | `0.000327` | `True` | **`CONFIRMED_DIRECTIONAL`** |
| `D6_S62_Wave20Thm1b2_GroundedAnchorLockstep_M4vsM2_TrajTop1` | `S6-2` | `+0.895312 ± 0.062726` | `20/0/0` | `1.9073e-06` | `2.6009e-06` | `True` | **`CONFIRMED_DIRECTIONAL`** |
| `D7_S63_ProbeA_GapMatched_ContHbarOsc_vs_BlindFixedBg_StrictAnchorsMRR` | `S6-3` | `+0.045718 ± 0.092904` | `13/5/2` | `0.004272` | `0.004272` | `True` | **`CONFIRMED_DIRECTIONAL`** |
| `D8_S63_ProbeA_Wave19Thm1_RestingGapContHbarOsc_vs_OldGapContHbarOsc_StrictAnchorsMRR` | `S6-3` | `+0.045530 ± 0.030383` | `20/0/0` | `1.9073e-06` | `2.6009e-06` | `True` | **`CONFIRMED_DIRECTIONAL`** |
| `D9_S63_TightM64_ContHbarOscSym_vs_S0AsymCC_AllTop1` | `S6-3` | `+0.308398 ± 0.112791` | `19/1/0` | `3.8147e-06` | `4.7684e-06` | `True` | **`CONFIRMED_DIRECTIONAL`** |
| `D10_S64_ProbeB_Lag128_MatchedLeak0_CausalStream12_12_vs_UnfacM24Leak0_DualTaskJoint` | `S6-4` | `+0.175000 ± 0.085070` | `20/0/0` | `1.9073e-06` | `2.6009e-06` | `True` | **`CONFIRMED_DIRECTIONAL`** |
| `D11_S64_ProbeB_Lag128_CausalStream12_12_vs_UnfacM24OracleWriteGate_DualTaskJoint` | `S6-4` | `+0.351562 ± 0.059010` | `20/0/0` | `1.9073e-06` | `2.6009e-06` | `True` | **`CONFIRMED_DIRECTIONAL`** |
| `D12_S65_ProbeD_PTB_GapMatched_ContHbarOsc_vs_RestingGapS0NoCCSym_AllNLL` | `S6-5` | `+0.000215 ± 0.000225` | `19/0/1` | `0.000248` | `0.000286` | `True` | **`CONFIRMED_DIRECTIONAL`** |
| `D13_S65_AdaptiveSettling_CleanExactConstG1_Delta005_minus_Delta045_Ticks` | `S6-5` | `+3.189460 ± 0.085005` | `20/0/0` | `1.9073e-06` | `2.6009e-06` | `True` | **`CONFIRMED_DIRECTIONAL`** |
| `D14_S66_CoreBody45degNoise_S6Body_vs_NoLatInh_Top1` | `S6-6` | `+0.898785 ± 0.017206` | `20/0/0` | `1.9073e-06` | `2.6009e-06` | `True` | **`CONFIRMED_DIRECTIONAL`** |
| `D15_S66_MultiScaleDiscoveryGuard_SpreadAndModDrift_S6Guard_vs_D436Guard_MeanOpF1` | `S6-6` | `+0.850000 ± 0.235081` | `20/0/0` | `1.9073e-06` | `2.6009e-06` | `True` | **`CONFIRMED_DIRECTIONAL`** |

## 5. Detailed Rung Results & Permanent Stage S6 Ledger (`stage_s6_baseline_ledger.json`)

### 5.1 `S6-1` — True In-Episode Streaming Sensory-Coupled Gauge & Module 26 Adaptation (`d436 M1`: **`PARTIAL`**)

- **In-Episode Online Trajectory (ONE Persistent `LivingMindS6Body`, ZERO `body_adapt`):** `108.0` causal sensory transitions/episode (`>= 40` live gauge steps/episode), strictly monotonic `t0 < tmid < tend` on **`17/20`** seeds. Clean-sector operator Frobenius error drops `4.5077 (t0) -> 2.7441 (tmid) -> 1.4258 (tend, WithM26)` vs `1.9972 (tend, NoM26)` (paired `NoM26 - WithM26` reduction = `+0.5714` (`20/0/0`, `p = 1.9073e-06`); `L = 8` cosine `0.5934 -> 0.8333`, gain = `+0.2399` (`20/0/0`, `p = 1.9073e-06`); mean fiber `|chirality|` `0.8018 -> 0.9355`).
- **Separate Curvature & Anti-Passive-Metadata Receipts:** Standalone pure Module 26 `so(4)` RK4 (`F_m26_only`): `0.0036 -> 2.5740` (`monotone_legal = 20/20`, `max Jacobi-Noether = 7.418e-16`, `max finite Ham = 2.665e-15`); online in-episode `F_online`: `0.0000 (t0) -> 24.1291 (tmid) -> 86.7168 (WithM26)` vs `69.4521 (NoM26)`. Unsupervised discovery `op_F1 = 1.000000`, `filler_F1 = 1.000000`, `tau_clean = 0.9600` vs `tau_heavy = 0.0032`. Direct `wire.live_om_a` zero-mutation comp = `0.0000` (min drop = `0.8958`, min `||Δy_out||_2 = 1.1762`); `body.K`-mut comp = `0.0000` (min drop = `0.8958`).

| Depth `L` | `FullOnline_WithM26` Comp / `Q_in` / **Dual** | `PartialOnline_tMid` Comp / Dual | `FrozenInit_t0` Comp / Dual | `NoM26_RiemOnly` Comp / Dual | `UniformSector` Comp / Dual | `NoFillerSnap` Comp / Dual | `LiveOmMut` Comp |
|---|---:|---:|---:|---:|---:|---:|---:|
| `L = 2` (`20`) | `0.9969` / `0.9250` / **`0.9609`** | `0.6344` / `0.7797` | `0.0000` / `0.4625` | `0.9875` / `0.9563` | `0.9187` / `0.9219` | `0.8781` / `0.9016` | `0.0000` |
| `L = 4` (`40`) | `0.9781` / `0.7531` / **`0.8656`** | `0.1875` / `0.4703` | `0.0000` / `0.3766` | `0.8438` / `0.7984` | `0.5281` / `0.6406` | `0.5344` / `0.6438` | `0.0000` |
| `L = 8` (`80`) | `0.9156` / `0.5906` / **`0.7531`** | `0.1094` / `0.3500` | `0.0000` / `0.2953` | `0.5500` / `0.5703` | `0.2250` / `0.4078` | `0.1781` / `0.3844` | `0.0000` |
| **Mean `L = 2, 4, 8`** | `0.9635` / `0.7562` / **`0.8599`** | `0.3104` / `0.5333` | `0.0000` / `0.3781` | `0.7937` / `0.7750` | `0.5573` / `0.6568` | `0.5302` / `0.6432` | `0.0000` |

### 5.2 `S6-2` — Wave 20 Linear Gram-Lockstep Repulsion + Grounded Anchor Majority (`d436 M2`: **`PARTIAL`**)

- **Part A (Clean Real 3-Company `exp_next_15`, `test`, `180` Problems; `tau_gate = 0.33, gate_width = 0.08, p_soft = 0.5, gamma_lock = 0.22, lock_width = 0.12`):** **`S6_Wave20Lockstep_LiveC0 = 0.7167 ± 0.1507`** vs `D436_SoftHybrid = 0.7167`, `EqualPooled = 0.7167`, `D435_PowerP4 = 0.6833`, `PerFoldOracle_BestSingle = 0.5667` (`Qwen3-4B = 0.4556`, `Phi-4-mini = 0.4833`, `Gemma-3-4B = 0.4167`); clean `min g_lock = 1.0000`, `max L_excess = 0.1050`; `Wave20 - EqualPooled` = `+0.000000` (`0/20/0`, `p = 1.000000`); `body.K`-mut drop = `0.5889`.

| Correlated-Bias Byzantine 6-Donor Sweep (`3` Real + `3` Colluding Byz, `n = 20` Folds) | `S6_Wave20Lockstep` | `D436_SoftHybrid` | `D435_PowerP4` | `EqualPooled` | Byz Zeroed Folds | Max Hon `L_ex` / Min Byz `L_ex` |
|---|---:|---:|---:|---:|---:|---:|
| `bias_prob = 0.35` | **`0.7167`** | `0.7167` | `0.6944` | `0.1889` | `20/20` | `0.1373` / `0.6543` |
| `bias_prob = 0.60` | **`0.7167`** | `0.1722` | `0.5444` | `0.1278` | `20/20` | `0.1273` / `0.8045` |
| `bias_prob = 0.70` | **`0.7167`** | `0.1278` | `0.4500` | `0.1278` | `20/20` | `0.1219` / `0.7240` |
| `bias_prob = 0.85` | **`0.7167`** | `0.1278` | `0.1722` | `0.1278` | `20/20` | `0.1118` / `0.3805` |
| `bias_prob = 1.00` *(Wave 20 Thm 1(b1) `eps=0` symmetry converse)* | **`0.1278`** | `0.1278` | `0.1278` | `0.1278` | `0/20` | `0.0987` / `0.0007` |

- **Part C (Wave 20 Thm 1(b2) Grounded Anchor Majority, `gating_rule = S6_Wave20_SoftHybrid_Lockstep`, `D6`):** `m_anchor = 4 (1/4 Byz)` = **`0.9891`** vs `m_anchor = 2 (1/2 Byz)` = `0.0938` vs `SingleSector_AlgOnly` = `0.0766` (`tau_m4_clean = 0.8660` vs `tau_m4_wrong_max = 0.1061`). Parametric `eps = 0.70` (`gamma_anc = 0.22`) check: `m = 4` margin = `-0.4667`, `m = 5` margin = `+0.0667` (`m4_fails_and_m5_rescues = True`).

### 5.3 `S6-3` — 100% Gap-Matched `Probe A`, Wave 20 `ContHbarOsc_SatCap` & Dual-Gap `43428` (`d436 M3`: **`CLOSED`**)

- **Gap-Matched `Probe A` Receipts (`38494`-way Honest `strict_vs_anchors`):** `1280/1280` unique OOVs (`0.0%` overlap), `3556` queries; gap-matched `S6 - RestingGap_S0_NoCC_90` = `-0.009361` (`9/2/9`, `p = 1.000000`); gap-matched `S6 - RestingGap_Unwhitened` = `+0.037153` (`19/0/1`, `p = 5.7220e-06`).
- **Historical `43428` Dual-Gap Check (`h_bar_kappa = 0.18, h_cap_uncrowded = 0.88, h_cap_crowd_max = 0.85, h_cap_min = 0.85`):** `d434 OldGap Uncond` = `7` starved (`Top-1 = 0.9023`) -> `d437 OldGap ContHbarOsc` = `0` starved (`Top-1 = 0.9961`) AND `d437 RestingGap ContHbarOsc` = `0` starved (`Top-1 = 1.0000`, `cured_7_to_0_both_gaps = True`).

| `Probe A` Arm (`n = 20`, Step-Matched `n_steps = 90`) | `cos(K,V)` | Active | Max `h_bar` | Honest `strict_vs_anchors` MRR / Top-1 / Top-5 | `oov64` Top-1 |
|---|---:|---:|---:|---:|---:|
| `s6_resting_gap_cont_osc_sym_live_c0` | `0.999545` | `63.75` | `0.8762` | `0.338124 / 0.333822 / 0.342855` | `0.347922` |
| `resting_gap_s0_asym_cc_90_live_c0` | `0.923659` | `63.95` | `0.0000` | `0.268334 / 0.263453 / 0.273737` | `0.282255` |
| `resting_gap_s0_nocc_90_live_c0` | `0.997837` | `64.00` | `0.0000` | `0.347486 / 0.342412 / 0.353023` | `0.359194` |
| `resting_gap_blind_fixed_bg_sym_live_c0` | `0.999552` | `62.50` | `0.8313` | `0.292407 / 0.289548 / 0.295456` | `0.299271` |
| `resting_gap_unwhitened_live_c0` | `0.999536` | `63.50` | `0.8796` | `0.300972 / 0.298335 / 0.304124` | `0.306895` |
| `old_gap_s6_cont_osc_sym_live_c0` | `0.999496` | `63.60` | `0.8762` | `0.292594 / 0.289029 / 0.297026` | `0.301112` |
| `direct_oracle_strict_ceiling` | `—` | `—` | `—` | `0.354334 / 0.349971 / —` | `0.364577` |

| Tight `M = 64` Arm (`n = 20`) | All Top-1 ± SD | Hub Top-1 | Rare Top-1 | Starved Mean (`0`-Starved) | Max `h_bar` |
|---|---:|---:|---:|---:|---:|
| `s6_resting_gap_cont_osc_sym` | `0.986719 ± 0.016880` | `0.956250` | `0.997135` | `0.000` (`20/20`) | `0.8202` |
| `s6_old_gap_cont_osc_sym` | `0.977734 ± 0.017702` | `0.951562` | `0.988021` | `0.250` (`16/20`) | `0.8215` |
| `resting_gap_blind_fixed_bg_sym` | `0.979688 ± 0.032819` | `0.956250` | `0.987760` | `0.500` (`19/20`) | `0.8195` |
| `resting_gap_s0_asym_cc` | `0.678320 ± 0.108781` | `0.966406` | `0.581510` | `21.250` (`1/20`) | `0.0000` |

### 5.4 `S6-4` — Strictly Causal Zero-Lookahead Single-Token Streaming `Probe B` (`d436 m3`: **`CLOSED`**)

- **Strict Causality & Distinct-Entity Order-Swap Receipts:** `discovered_binding_op_F1 = 1.000000`, `min total_live_transport_steps = 384`, `strict_causal_prefix_invariance_max_diff = 0.0` (across 12 prefix cuts with `+50` mutated future tokens), `max I_outer filler drift = 0.0`.

| Lag `L` | Arm (`n = 20`) | 2-Hop Fact Top-1 | Swap Err `%` | `Q_in` Top-1 | Dual-Task Joint ± SD | Live `TransSteps` |
|---|---|---:|---:|---:|---:|---:|
| `L = 16` | `s6_causal_stream_live_transport_12_12` | `0.9938` | `0.00%` | `0.9750` | `0.9844 ± 0.0160` | `8.0` |
| `L = 16` | `s6_causal_stream_unfac_m24_no_gate` | `0.9938` | `0.00%` | `1.0000` | `0.9969 ± 0.0096` | `8.0` |
| `L = 16` | `s6_causal_stream_no_transport_12_12` | `0.0000` | `0.00%` | `0.9781` | `0.4891 ± 0.0153` | `0.0` |
| `L = 16` | `unfac_m24_oracle_write_gate` | `0.9938` | `0.00%` | `0.0156` | `0.5047 ± 0.0183` | `8.0` |
| `L = 64` | `s6_causal_stream_live_transport_12_12` | `0.9969` | `0.00%` | `0.7406` | `0.8688 ± 0.0542` | `8.0` |
| `L = 64` | `s6_causal_stream_unfac_m24_no_gate` | `0.7063` | `0.00%` | `0.8500` | `0.7781 ± 0.0656` | `8.0` |
| `L = 64` | `s6_causal_stream_no_transport_12_12` | `0.0000` | `0.00%` | `0.7406` | `0.3703 ± 0.0530` | `0.0` |
| `L = 64` | `unfac_m24_oracle_write_gate` | `0.9969` | `0.00%` | `0.0156` | `0.5062 ± 0.0128` | `8.0` |
| `L = 128` | `s6_causal_stream_live_transport_12_12` | `0.9969` | `0.00%` | `0.7375` | `0.8672 ± 0.0545` | `8.0` |
| `L = 128` | `s6_causal_stream_unfac_m24_no_gate` | `0.4656` | `0.31%` | `0.8000` | `0.6328 ± 0.0860` | `8.0` |
| `L = 128` | `s6_causal_stream_no_transport_12_12` | `0.0000` | `0.00%` | `0.7375` | `0.3688 ± 0.0523` | `0.0` |
| `L = 128` | `unfac_m24_oracle_write_gate` | `0.9969` | `0.00%` | `0.0344` | `0.5156 ± 0.0278` | `8.0` |
| `L = 128` | `s6_causal_stream_leak0_12_12` | `0.9969` | `0.00%` | `0.3906` | `0.6937 ± 0.0685` | `8.0` |
| `L = 128` | `s6_causal_stream_unfac_m24_leak0_no_gate` | `0.5250` | `0.31%` | `0.5125` | `0.5188 ± 0.1011` | `8.0` |

### 5.5 `S6-5` — Transparent Gap-Matched Penn Treebank `Probe D-PTB` (`78574` Tokens, **3rd Sequential Look**) & Clean Exact-`g1_eff` Settling (`d436 m1`: **`CLOSED`**)

| `Probe D-PTB` Arm (`V = 9,999`, `20` Chunks, **Look #3**) | All TW NLL (PPL) | All Top-1 / Top-5 / MRR | In-Vocab NLL | Repeat `c>0` NLL | Novel Content NLL | `<unk>` NLL |
|---|---:|---:|---:|---:|---:|---:|
| `mkn3_unigram_cache` | `5.042330 (154.83)` | `0.219017 / 0.398885 / 0.306201` | `5.199343` | `3.608927` | `7.686124` | `2.623736` |
| `no_osc_frozen_zero_nn_mix` | `5.018638 (151.21)` | `0.219284 / 0.398681 / 0.306482` | `5.172892` | `3.626181` | `7.589168` | `2.642533` |
| `s6_resting_gap_cont_osc_live_osc_mix` | `5.017341 (151.01)` | `0.219284 / 0.398771 / 0.306540` | `5.171514` | `3.624836` | `7.587939` | `2.642498` |
| `matched_resting_gap_blind_fixed_bg_mix` | `5.017349 (151.01)` | `0.219284 / 0.398771 / 0.306537` | `5.171523` | `3.624848` | `7.587942` | `2.642497` |
| `old_gap_s6_cont_osc_mix` | `5.017351 (151.01)` | `0.219271 / 0.398771 / 0.306533` | `5.171527` | `3.624864` | `7.587920` | `2.642460` |
| `matched_resting_gap_s0_nocc_sym_mix` | `5.017563 (151.04)` | `0.219271 / 0.398758 / 0.306520` | `5.171750` | `3.625087` | `7.588179` | `2.642512` |
| `matched_resting_gap_s0_asym_cc_mix` | `5.017528 (151.04)` | `0.219271 / 0.398771 / 0.306521` | `5.171715` | `3.625038` | `7.588150` | `2.642470` |
| `val_2scale_unicache` | `5.081009 (160.94)` | `0.219475 / 0.394787 / 0.304917` | `5.242049` | `3.599143` | `7.791485` | `2.600387` |
| `no_osc_2scale_mix` | `5.056614 (157.06)` | `0.219704 / 0.394800 / 0.305067` | `5.214721` | `3.619101` | `7.687780` | `2.621172` |
| `s6_live_osc_2scale_mix` | `5.055319 (156.85)` | `0.219729 / 0.394851 / 0.305134` | `5.213345` | `3.617793` | `7.686511` | `2.621128` |
| `val_uni_plus_bicache_ref` | `5.012716 (150.31)` | `0.218533 / 0.404510 / 0.308396` | `5.169373` | `3.497584` | `7.777701` | `2.599605` |
| `no_osc_uni_plus_bicache_mix` | `4.986368 (146.40)` | `0.218316 / 0.404727 / 0.308284` | `5.140067` | `3.513364` | `7.675168` | `2.618823` |
| `s6_live_osc_uni_plus_bicache_mix` | `4.985351 (146.25)` | `0.218304 / 0.404778 / 0.308289` | `5.138983` | `3.512568` | `7.673868` | `2.618846` |

#### Complete PTB Oscillator Firing Rates, Exact `mean_query_hbar` & Paired Attribution Contrasts (`20` Chunks)

| PTB Oscillator Arm | Total Tokens | Queries | Lit Hits | `%` All Lit | `%` Queried Lit | Exact `mean_query_hbar` |
|---|---:|---:|---:|---:|---:|---:|
| `s6_resting_gap_cont_osc` | `78574` | `36371` | `5652` | `7.19%` | `15.54%` | `0.7882` |
| `matched_resting_gap_blind_fixed_bg` | `78574` | `36371` | `5616` | `7.15%` | `15.44%` | `0.7930` |
| `old_gap_s6_cont_osc` | `78574` | `36371` | `5705` | `7.26%` | `15.69%` | `0.7882` |
| `matched_resting_gap_s0_nocc_sym` | `78574` | `36371` | `4892` | `6.23%` | `13.45%` | `0.8206` |
| `matched_resting_gap_s0_asym_cc` | `78574` | `36371` | `4792` | `6.10%` | `13.18%` | `0.8107` |

| PTB Paired Attribution Contrast (`20` Chunks) | Chunk-Mean NLL Gain ± SD | 95% Student-t CI | W / T / L | Exact Wilcoxon `p` |
|---|---:|---|---:|---:|
| `s6_vs_no_osc` | `+0.001285 ± 0.000467` | `[+0.001066, +0.001503]` | `20/0/0` | `1.9073e-06` |
| `s6_vs_matched_resting_gap_blind_fixed_bg` | `+0.000007 ± 0.000025` | `[-0.000005, +0.000019]` | `11/0/9` | `0.480499` |
| `s6_resting_gap_vs_old_gap_s6` | `+0.000012 ± 0.000114` | `[-0.000041, +0.000066]` | `8/0/12` | `0.985435` |
| `s6_vs_matched_resting_gap_s0_nocc_sym` | `+0.000215 ± 0.000225` | `[+0.000109, +0.000320]` | `19/0/1` | `0.000248` |
| `s6_vs_matched_resting_gap_s0_asym_cc` | `+0.000178 ± 0.000250` | `[+0.000061, +0.000296]` | `17/0/3` | `0.001917` |

| PTB Cache Family | Symbolic TW NLL | `+ NoOsc Frozen zero_nn` TW NLL | `+ Live S6 Osc` TW NLL | Frozen `zero_nn` Share `%` | Live `S6` Osc Share `%` |
|---|---:|---:|---:|---:|---:|
| `2scale_unicache` | `5.081009` | `5.056614` | `5.055319` | `95.0%` (`+0.024395`) | `5.0%` (`+0.001295`) |
| `uni_plus_bicache` | `5.012716` | `4.986368` | `4.985351` | `96.3%` (`+0.026348`) | `3.7%` (`+0.001017`) |

#### Complete PTB All-Strata Disclosure (`s6_resting_gap_cont_osc_live_osc_mix` vs `no_osc_frozen_zero_nn_mix`, Look #3)

| Stratum (`n` Tokens) | NLL Gain W/T/L (`p`) | Top-1 Δ W/T/L (`p`) | Top-5 Δ W/T/L (`p`) | MRR Δ W/T/L (`p`) |
|---|---|---|---|---|
| `all` (`78574`) | `+0.001285` `20/0/0` (`1.9073e-06`) | `+0.000000` `2/16/2` (`1.000000`) | `+0.000090` `5/15/0` (`0.062500`) | `+0.000057` `16/0/4` (`0.013237`) |
| `in_vocab` (`73784`) | `+0.001363` `20/0/0` (`1.9073e-06`) | `-0.000000` `2/16/2` (`0.875000`) | `+0.000097` `5/15/0` (`0.062500`) | `+0.000064` `17/0/3` (`0.008045`) |
| `repeat_c_gt_0` (`45503`) | `+0.001310` `20/0/0` (`1.9073e-06`) | `+0.000001` `2/16/2` (`1.000000`) | `+0.000155` `5/15/0` (`0.062500`) | `+0.000086` `15/0/5` (`0.024590`) |
| `novel_c_eq_0` (`33071`) | `+0.001248` `20/0/0` (`1.9073e-06`) | `+0.000000` `0/20/0` (`1.000000`) | `+0.000000` `0/20/0` (`1.000000`) | `+0.000017` `18/2/0` (`7.6294e-06`) |
| `novel_in_vocab_content` (`26188`) | `+0.001264` `20/0/0` (`1.9073e-06`) | `+0.000000` `0/20/0` (`1.000000`) | `+0.000000` `0/20/0` (`1.000000`) | `+0.000016` `18/0/2` (`3.4332e-05`) |
| `unk_target` (`4790`) | `+0.000009` `6/0/14` (`0.097307`) | `+0.000000` `0/20/0` (`1.000000`) | `+0.000000` `0/20/0` (`1.000000`) | `-0.000058` `1/16/3` (`0.250000`) |

#### Non-Primary Historical WT-2 `Probe D` Continuity Check (**11th Sequential Look**, Complete All-Strata Disclosure)

| WT-2 Stratum (`n` Tokens, 11th Look) | `NoOsc` TW NLL | `S6` TW NLL | NLL Gain W/T/L (`p`) | MRR Δ W/T/L (`p`) |
|---|---:|---:|---|---|
| `all` (`231404`) | `5.291487` | `5.288813` | `+0.002678` `20/0/0` (`1.9073e-06`) | `+0.000024` `15/0/5` (`0.013941`) |
| `in_vocab` (`220664`) | `5.375850` | `5.373035` | `+0.002810` `20/0/0` (`1.9073e-06`) | `+0.000026` `16/0/4` (`0.013582`) |
| `repeat_c_gt_0` (`180156`) | `4.359879` | `4.357469` | `+0.002401` `20/0/0` (`1.9073e-06`) | `+0.000027` `14/0/6` (`0.035284`) |
| `novel_c_eq_0` (`51248`) | `8.566440` | `8.562835` | `+0.003624` `20/0/0` (`1.9073e-06`) | `+0.000014` `17/0/3` (`0.015789`) |
| `novel_in_vocab_content` (`46514`) | `8.954379` | `8.950490` | `+0.003927` `20/0/0` (`1.9073e-06`) | `+0.000017` `18/0/2` (`0.001608`) |
| `unk_target` (`10740`) | `3.558164` | `3.558377` | `-0.000256` `3/0/17` (`2.6703e-05`) | `-0.000016` `2/2/16` (`0.022964`) |

#### Clean Zero-Positive-Background-Dump Exact-Constant-`g1_eff` Adaptive Settling (`D13`, `h1_ref = 0.72`)

- `max |Δg1_eff| = 7.105e-15` (`< 1e-12`), `strictly_monotonic_all_6 = True`, span `delta_0.05 - delta_0.45` = `+3.1895` ticks; `RestingGap - OldGap` `delta_0.05` Top-1 = `+0.235547` (`20/0/0`, `p = 1.9073e-06`).

| Rivalry Gap `delta` | `h1` | `h2` | `g1_eff` | `RestingGap` Ticks / Top-1 | `OldGap` Ticks / Top-1 |
|---|---:|---:|---:|---:|---:|
| `delta_0.45` | `0.715819` | `0.265819` | `7.646003125000` | `14.1871` / `1.000000` | `14.4527` / `1.000000` |
| `delta_0.35` | `0.716524` | `0.366524` | `7.646003125000` | `14.2453` / `1.000000` | `14.4770` / `1.000000` |
| `delta_0.25` | `0.717456` | `0.467456` | `7.646003125000` | `14.4121` / `1.000000` | `14.6426` / `1.000000` |
| `delta_0.15` | `0.718614` | `0.568614` | `7.646003125000` | `15.1980` / `1.000000` | `15.4559` / `0.978125` |
| `delta_0.10` | `0.719279` | `0.619279` | `7.646003125000` | `15.8992` / `1.000000` | `16.2695` / `0.915234` |
| `delta_0.05` | `0.720000` | `0.670000` | `7.646003125000` | `17.3766` / `1.000000` | `16.8160` / `0.764453` |

### 5.6 `S6-6` — Isolated Detached `Probe E` (`OldGap` ContHbarOsc vs `d436` SmoothDamped), Core `45°` & 25-Regime Multi-Scale Discovery Guard (`d436 M3`: **`CLOSED`**, `d436 M4`: **`CLOSED`**)

- **Detached `Probe E` Dual-Gap Receipts:** `S6 RestingGap` Top-1 = **`0.996875`**; `S6 OldGap ContHbarOsc` Top-1 = **`0.897917`** (`n_act = 62.70`) vs `d436 OldGap SmoothDamped` Top-1 = `0.855729` (`n_act = 60.20`); paired `S6 OldGap - d436 OldGap` = `+0.042188` (`14/1/5`, `p = 0.101727`); `RestingGap - OldGap` = `+0.098958` (`20/0/0`, `p = 1.9073e-06`).

| `S6-6` Arm (`n = 20`) | Subset | Top-1 Mean | MRR Mean | Cosine Mean |
|---|---|---:|---:|---:|
| `s6_detached_body` | `Probe E Detached` | `0.996875` | `0.998438` | `0.999714` |
| `s6_detached_old_gap_cont_osc` | `Probe E Detached` | `0.897917` | `0.926314` | `0.983888` |
| `d436_detached_old_gap_smooth_damped` | `Probe E Detached` | `0.855729` | `0.895653` | `0.979138` |
| `s6_detached_set_a` | `Probe E Detached` | `0.993750` | `0.996875` | `0.999429` |
| `s6_detached_set_b` | `Probe E Detached` | `1.000000` | `1.000000` | `1.000000` |
| `no_lat_inh_detached` | `Probe E Detached` | `0.108333` | `0.299880` | `0.767668` |
| `shuffled_detached_null` | `Probe E Detached` | `0.013281` | `0.071060` | `0.097506` |
| `s6_core_body_45deg` | `Core BODY 45°` | `0.983507` | `0.990508` | `0.997602` |
| `no_lat_inh_45deg` | `Core BODY 45°` | `0.084722` | `0.171724` | `0.464608` |
| `computed_argmax_oracle_45deg` | `Core BODY 45°` | `0.992882` | `0.995521` | `0.998041` |

#### 25-Regime Distribution-Free Multi-Scale Discovery Guard Matrix (`clean_n0` FPs = `0`, `bimodal 50/50` FPs = `0`, `D15`: `1.0000` vs `d436` `0.1500`)

| Regime (`n = 20` Seeds) | Group | `S6` Op F1 | `S6` Fill F1 | Total FP | Total FN | `d436` Op F1 (`D15`) |
|---|---|---:|---:|---:|---:|---:|
| `clean_n0_drift_0.05` | `clean_n0` | `1.0000` | `1.0000` | `0` | `0` | `—` |
| `clean_n0_drift_0.25` | `clean_n0` | `1.0000` | `1.0000` | `0` | `0` | `—` |
| `clean_n0_drift_0.50` | `clean_n0` | `1.0000` | `1.0000` | `0` | `0` | `—` |
| `clean_n0_drift_1.00` | `clean_n0` | `1.0000` | `1.0000` | `0` | `0` | `—` |
| `clean_n0_drift_1.80` | `clean_n0` | `1.0000` | `1.0000` | `0` | `0` | `—` |
| `clean_n0_uniform_0.05_0.55` | `clean_n0` | `1.0000` | `1.0000` | `0` | `0` | `—` |
| `clean_n0_iso_0.00` | `clean_n0` | `1.0000` | `1.0000` | `0` | `0` | `—` |
| `clean_n0_iso_0.14` | `clean_n0` | `1.0000` | `1.0000` | `0` | `0` | `—` |
| `clean_n0_iso_0.30` | `clean_n0` | `1.0000` | `1.0000` | `0` | `0` | `—` |
| `clean_n0_iso_1.00` | `clean_n0` | `1.0000` | `1.0000` | `0` | `0` | `—` |
| `clean_n0_iso_2.00` | `clean_n0` | `1.0000` | `1.0000` | `0` | `0` | `—` |
| `clean_n0_s63_drift_0.25` | `clean_n0` | `1.0000` | `1.0000` | `0` | `0` | `—` |
| `clean_n0_s63_drift_0.50` | `clean_n0` | `1.0000` | `1.0000` | `0` | `0` | `—` |
| `adv_n0_bimodal_0.00_0.35` | `adv_n0_bimodal` | `1.0000` | `1.0000` | `0` | `0` | `—` |
| `adv_n0_bimodal_0.15_0.50` | `adv_n0_bimodal` | `1.0000` | `1.0000` | `0` | `0` | `—` |
| `adv_n0_bimodal_0.10_0.60` | `adv_n0_bimodal_boundary` | `0.0000` | `0.8571` | `200` | `0` | `—` |
| `adv_active_small_0.20` | `adv_active_boundary` | `0.9000` | `0.9930` | `0` | `12` | `—` |
| `clean_active_small_0.25` | `clean_active` | `1.0000` | `1.0000` | `0` | `0` | `—` |
| `adv_active_spread_0.25_1.25` | `adv_active_d15` | `1.0000` | `1.0000` | `0` | `0` | `0.0000` (FN=`120`) |
| `adv_active_mixed_3x0.30_3xHaar` | `adv_active` | `1.0000` | `1.0000` | `0` | `0` | `—` |
| `adv_active_mixed_3x0.25_3x1.20` | `adv_active` | `1.0000` | `1.0000` | `0` | `0` | `—` |
| `adv_active_mixed_1x0.50_5xHaar` | `adv_active` | `1.0000` | `1.0000` | `0` | `0` | `—` |
| `adv_active_fill0.25_op0.50` | `adv_active` | `1.0000` | `1.0000` | `0` | `0` | `—` |
| `adv_active_fill0.25_op0.80` | `adv_active_d15` | `1.0000` | `1.0000` | `0` | `0` | `0.3000` (FN=`84`) |
| `clean_active_fill0.50_opHaar` | `clean_active` | `1.0000` | `1.0000` | `0` | `0` | `—` |

## 6. Non-Tautological Sanity, Anti-Passive-Metadata, Causality, Parity & Physics-Law Gates (`63/66`, Exact 1-to-1 Match With `PREREG_LOCK.json`)

| Gate | Category | Actual | Threshold | Pass |
|---|---|---:|---|---|
| `zero_bare_asserts_all_executed_files` | `hygiene_check` | `0` | `== 0` | **PASS** |
| `zero_argmax_or_sort_in_d437_body` | `physical_law_check` | `0` | `== 0` | **PASS** |
| `pure_physics_ast_clean_all_executed_files` | `hygiene_check` | `True` | `== True` | **PASS** |
| `docstring_and_signature_hyperparam_parity_clean` | `hygiene_check` | `True` | `== True` | **PASS** |
| `live_zero_scipy_ml_autograd_pickle` | `hygiene_check` | `True` | `== True` | **PASS** |
| `py_vs_pyo_bit_exact` | `hygiene_check` | `True` | `== True` | **PASS** |
| `decoupled_gap_max_residual_power_lt` | `physical_law_check` | `0.002188531` | `< 0.05` | **PASS** |
| `s61_m26_pure_monotone_legal_all_seeds` | `physical_law_check` | `True` | `== True` | **PASS** |
| `s61_m26_pure_jacobi_noether_rate_err_lt` | `physical_law_check` | `7.418e-16` | `< 1e-12` | **PASS** |
| `s61_m26_pure_finite_ham_invariance_err_lt` | `physical_law_check` | `2.665e-15` | `< 1e-12` | **PASS** |
| `s61_m26_pure_curvature_growth_all_seeds` | `physical_law_check` | `False` | `== True` | **FAIL** |
| `s61_online_monotonic_learning_curve_all_seeds` | `online_adaptation_check` | `False` | `== True` | **FAIL** |
| `s61_online_gauge_steps_gt_zero` | `online_adaptation_check` | `40` | `> 0` | **PASS** |
| `s61_m26_op_fro_reduction_mean_gt` | `physical_law_check` | `0.571449` | `> 0.25` | **PASS** |
| `s61_discovered_filler_f1_ge` | `unsupervised_discovery_check` | `1.0` | `>= 0.99` | **PASS** |
| `s61_discovered_op_f1_ge` | `unsupervised_discovery_check` | `1.0` | `>= 0.99` | **PASS** |
| `s61_multisector_tau_clean_minus_heavy_min_gt` | `physical_law_check` | `0.899372` | `> 0.45` | **PASS** |
| `s61_so64_max_orth_err_lt` | `numerical_identity` | `9.92e-15` | `< 1e-11` | **PASS** |
| `s61_so64_max_det_err_lt` | `numerical_identity` | `1.521e-14` | `< 1e-11` | **PASS** |
| `s61_so64_min_commutator_gt` | `physical_law_check` | `4.007053` | `> 1.0` | **PASS** |
| `s61_noether_norm_err_lt` | `physical_law_check` | `5.551e-16` | `< 1e-12` | **PASS** |
| `s61_outer_slot_filler_drift_exact_zero` | `implementation_sanity` | `0.0` | `== 0.0` | **PASS** |
| `s61_closed_loop_transport_steps_gt_zero` | `physical_law_check` | `448` | `> 0` | **PASS** |
| `s61_live_om_exp_evals_gt_zero` | `physical_law_check` | `3` | `> 0` | **PASS** |
| `s61_live_om_mutation_min_drop_gt` | `anti_passive_metadata_check` | `0.895833` | `> 0.30` | **PASS** |
| `s61_live_om_passive_check_diff_gt` | `anti_passive_metadata_check` | `1.176182` | `> 0.30` | **PASS** |
| `s61_non_bypass_k_mutation_min_drop_gt` | `anti_bypass_check` | `0.895833` | `> 0.50` | **PASS** |
| `s61_op_commit_zero_lit_exact_zero` | `implementation_sanity` | `0.0` | `== 0.0` | **PASS** |
| `s62_real_exp15_non_bypass_k_mutation_mean_drop_gt` | `anti_bypass_check` | `0.588889` | `> 0.30` | **PASS** |
| `s62_clean_zero_false_lockstep_rejections_all_seeds` | `physical_law_check` | `True` | `== True` | **PASS** |
| `s62_byz6_zeroed_035_060_070_all_seeds` | `physical_law_check` | `True` | `== True` | **PASS** |
| `s62_byz6_zeroed_085_all_seeds` | `physical_law_check` | `True` | `== True` | **PASS** |
| `s62_byz_anchor_m4_rescued_all_seeds` | `physical_law_check` | `False` | `== True` | **FAIL** |
| `s62_wave20_thm1b2_eps070_m5_vs_m4_ok` | `physical_law_check` | `True` | `== True` | **PASS** |
| `s63_probe_a_k_mut_min_drop_gt` | `anti_bypass_check` | `0.219559` | `> 0.10` | **PASS** |
| `s63_probe_a_z_pb_vs_sym_cos_gt` | `numerical_identity` | `1.0` | `> 0.999999` | **PASS** |
| `s63_probe_a_live_within_oracle_ceiling` | `anti_bypass_check` | `0.01621` | `>= -0.05` | **PASS** |
| `s63_probe_a_sym_self_alignment_cos_kv_gt` | `physical_law_check` | `0.999292` | `> 0.99` | **PASS** |
| `s63_probe_a_cross_seed_oov_overlap_exact_zero` | `design_independence_check` | `0.0` | `== 0.0` | **PASS** |
| `s63_probe_a_anchor_drift_exact_zero` | `implementation_sanity` | `0.0` | `== 0.0` | **PASS** |
| `s63_sym_metric_w_inv_sqrt_identity_err_lt` | `numerical_identity` | `1.736e-14` | `< 1e-11` | **PASS** |
| `s63_tight_m64_mean_starved_rares_le` | `physical_law_check` | `0.0` | `<= 0.15` | **PASS** |
| `s63_historical_43428_cured_both_old_and_resting_gap` | `physical_law_check` | `True` | `== True` | **PASS** |
| `s63_old_gap_probe_e_no_collapse_ge` | `physical_law_check` | `0.897917` | `>= 0.86` | **PASS** |
| `s64_probe_b_discovered_binding_op_f1_ge` | `unsupervised_discovery_check` | `1.0` | `>= 0.99` | **PASS** |
| `s64_probe_b_live_transport_steps_min_gt_zero` | `physical_law_check` | `384` | `> 0` | **PASS** |
| `s64_strict_causal_prefix_invariance` | `causality_check` | `0.0` | `== 0.0` | **PASS** |
| `s64_probe_b_outer_slot_filler_drift_exact_zero` | `implementation_sanity` | `0.0` | `== 0.0` | **PASS** |
| `s64_probe_b_initial_encoding_zero_lit_exact_zero` | `implementation_sanity` | `0.0` | `== 0.0` | **PASS** |
| `s64_probe_b_noether_norm_err_lt` | `physical_law_check` | `1.11e-15` | `< 1e-12` | **PASS** |
| `s65_exact_const_g1_max_drift_lt` | `numerical_identity` | `7.105e-15` | `< 1e-12` | **PASS** |
| `s65_exact_const_g1_rivalry_monotonic_and_span` | `physical_law_check` | `True` | `== True` | **PASS** |
| `s65_probe_d_ptb_max_prob_norm_err_lt` | `numerical_identity` | `7.772e-16` | `< 1e-9` | **PASS** |
| `s65_probe_d_ptb_r_flat_orth_err_lt` | `numerical_identity` | `2.209e-14` | `< 1e-12` | **PASS** |
| `s65_probe_d_wt2_max_prob_norm_err_lt` | `numerical_identity` | `3.553e-15` | `< 1e-9` | **PASS** |
| `s66_n0_all_13_clean_regimes_zero_fp` | `unsupervised_discovery_check` | `0` | `== 0` | **PASS** |
| `s66_adv_bimodal_50_50_zero_fp` | `unsupervised_discovery_check` | `0` | `== 0` | **PASS** |
| `s66_adv_spread_op_f1_ge` | `unsupervised_discovery_check` | `1.0` | `>= 0.95` | **PASS** |
| `s66_adv_mixed_3x030_haar_op_f1_ge` | `unsupervised_discovery_check` | `1.0` | `>= 0.95` | **PASS** |
| `s66_adv_fill025_op050_op_f1_ge` | `unsupervised_discovery_check` | `1.0` | `>= 0.95` | **PASS** |
| `s66_adv_fill025_op080_op_f1_ge` | `unsupervised_discovery_check` | `1.0` | `>= 0.95` | **PASS** |
| `s66_small_angle_025_op_f1_ge` | `unsupervised_discovery_check` | `1.0` | `>= 0.95` | **PASS** |
| `s66_active_drift_050_op_f1_ge` | `unsupervised_discovery_check` | `1.0` | `>= 0.95` | **PASS** |
| `r3_byte_kill_restart_max_diff_exact_zero` | `implementation_sanity` | `0.0` | `== 0.0` | **PASS** |
| `r3_1bit_tamper_rejected_all_seeds` | `implementation_sanity` | `True` | `== True` | **PASS** |
| `probe_e_isolated_subprocess_empty_lang_caches` | `detachment_check` | `True` | `== True` | **PASS** |
