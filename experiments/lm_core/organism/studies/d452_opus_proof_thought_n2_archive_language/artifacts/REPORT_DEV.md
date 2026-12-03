# Stage S11-v3 (`d452_opus_proof_thought_n2_archive_language`) — DEV PILOT REPORT (n = 5) (FAIL)

- **Overall Verdict:** **`FAIL`** — Primary Holm `0/4`, Secondary Directional BH-FDR `0/4` (reversals: `0`), Empirical Gates `4/5`, Unit & Causality Checks `12/12`.
- **Wave 24 Lean 4 Reference:** `Foundation/Rung0_Substrate/PathHazardThoughtTransitiveConsolidationAndPolarityLaws.lean` (merged on `Foundation/main @ 25e4b257c`, Unanimous Dual-Family R2 APPROVE `0B/0S/0m`, DESIGN `11.436`).
- **Timestamp (UTC):** `2026-12-03T18:22:56Z` | **Seeds (`n = 5`):** `45201..45205` | **Wall Time:** `116.213s`
- **Python / NumPy:** `3.11.2` / `2.3.5`
- **Pre-Fresh Lock Verified:** `None` (`0/0`, `lock_sha256 = None`)
- **Locked Dev Hyperparams `selection_sha256`:** `82701de908ac49ae040f67f15b215a526d2730fb6c7ef23938fc2351725fe0da` (`core_interior_map = {'w1_tau_haz_main': True, 'w2_omega_reg': True, 'w3_eta_replay': True, 'w4_lam_spd': True}`)
- **Dual-Seed Bit-Exact `python3 == python3 -O` Parity:** `True` (seed 45201: `4cba01be8ec4...` (eq=True), seed 45205: `c309a19737d1...` (eq=True))

## 1. Four Primary Confirmatory Contrasts (Holm-Bonferroni `m = 4`, `alpha = 0.05`)

| Rung | Contrast | Mean Diff | 95% Student-t CI | W/T/L | Raw Exact Wilcoxon `p` | Holm `p_adj` | Status |
|---|---|---:|---:|---:|---:|---:|---|
| `W24-1` | `W24_1_PathHazardThought_vs_MaxComparator` | `+0.190000` | `[+0.1441, +0.2359]` | `5/0/0` | `0.0625` | `0.2500` | DEV_DIR_OK |
| `W24-2` | `W24_2_ContinuousPhaseN2_vs_MaxComparator` | `+0.543750` | `[+0.5275, +0.5600]` | `5/0/0` | `0.0625` | `0.2500` | DEV_DIR_OK |
| `W24-3` | `W24_3_TransitiveSleepArchive_vs_MaxComparator` | `+0.529167` | `[+0.5197, +0.5386]` | `5/0/0` | `0.0625` | `0.2500` | DEV_DIR_OK |
| `W24-4` | `W24_4_IntegratedLangWorld_vs_MaxComparator` | `+0.253125` | `[+0.1787, +0.3275]` | `5/0/0` | `0.0625` | `0.2500` | DEV_DIR_OK |

## 2. Four Independent-Split Secondary Contrasts (Directional BH-FDR `m = 4`, `q = 0.05`)

| Rung | Contrast (Independent Held-Out Split) | Mean Diff | 95% Student-t CI | W/T/L | Raw `p` | BH `q` | Status |
|---|---|---:|---:|---:|---:|---:|---|
| `W24-1` | `S1_W24_1_ResonantGate_vs_FixedTickCounter_Indep` | `+0.228333` | `[+0.2165, +0.2401]` | `5/0/0` | `0.0625` | `0.0625` | `UNCONFIRMED` |
| `W24-2` | `S2_W24_2_StrictMin_vs_NoRelax_Indep` | `+0.475000` | `[+0.4004, +0.5496]` | `5/0/0` | `0.0625` | `0.0625` | `UNCONFIRMED` |
| `W24-3` | `S3_W24_3_SleepArchive_vs_ArchiveFreeW2_Indep` | `+0.895833` | `[+0.8325, +0.9592]` | `5/0/0` | `0.0625` | `0.0625` | `UNCONFIRMED` |
| `W24-4` | `S4_W24_4_FullMind_vs_ArchiveFreeW2Swap_Indep` | `+0.437500` | `[+0.4039, +0.4711]` | `5/0/0` | `0.0625` | `0.0625` | `UNCONFIRMED` |

**Full `4x4` Non-Redundancy Correlation Matrix (`max |r| = 0.9493`, worst pair: `['W24_4_IntegratedLangWorld_vs_MaxComparator', 'S1_W24_1_ResonantGate_vs_FixedTickCounter_Indep']`, rule `< 0.80` identical on dev & fresh):**

| Primary \ Secondary | `S1 (Indep)` | `S2 (Indep)` | `S3 (Indep)` | `S4 (Indep)` |
|---|---:|---:|---:|---:|
| `W24_1_PathHazardThought_vs_MaxComparator` | `+0.8102` | `-0.3455` | `+0.1840` | `+0.3252` |
| `W24_2_ContinuousPhaseN2_vs_MaxComparator` | `+0.1048` | `+0.0311` | `-0.7319` | `+0.1725` |
| `W24_3_TransitiveSleepArchive_vs_MaxComparator` | `+0.3203` | `-0.0237` | `+0.4658` | `-0.2635` |
| `W24_4_IntegratedLangWorld_vs_MaxComparator` | `+0.9493` | `-0.3797` | `-0.1065` | `+0.5270` |

## 3. Per-Rung Physical Arm Breakdowns & Locked Dev Hyperparameters

### `W24-1` (`THOUGHT` #14 — Variable-Length Jittered Path-Hazard Rollout & Autonomous Resonance Gate)
- **Locked Dev Params:** `w1_tau_haz_main = 0.06`, `w1_tau_haz_abelian = 0.06`, `w1_tau_haz_myopic = -0.12`, `w1_fixed_tick_period = 4` (dev-tuned over `k in 2..15`).
- **Stream & Operator Diagnostics:** Episode lengths `L_ep in [7..13]` (exact unit norm), `||[R_r, R_f]||_F = 8.000`, true-operator `max ||M_0 x_0 - M_1 x_0|| = 2.68e-15`, learned-operator `mean/max ||M_0_hat x_0 - M_1_hat x_0|| = 0.4923 / 0.7278`, `I_outer drift = 0.00e+00`, `ResonantGate TP/FP = 120.0/120, 0.0`.

| Arm (`D_4 subset SO(32)`, 120 variable-length eps/seed) | Overall Acc | `k=1` Acc | `AD/CB` Acc (Empirical) | `E/F` Acc (Comm-Blind) | Tie Breaks | Rollout Opens |
|---|---:|---:|---:|---:|---:|---:|
| `ResonantGate_PathHazard_FreeRoll` | **`0.9383`** | `0.9677` | `0.9361` | `0.9283` | `0.2` | `0.0` |
| `FixedTickCounter_DevTuned` | **`0.7167`** | `0.8195` | `0.6825` | `0.6894` | `7.2` | `120.0` |
| `AbelianCommuting_Thought_DevTuned` | **`0.7083`** | `0.9380` | `0.7118` | `0.5488` | `11.8` | `0.0` |
| `SinglePath_Myopic_DevTuned` | **`0.6233`** | `0.9793` | `0.5059` | `0.5204` | `51.6` | `0.0` |
| `ShuffledContext_Roll_Null` | **`0.4800`** | `0.5147` | `0.4595` | `0.4823` | `15.4` | `0.0` |
| `AlwaysOpen_Gate_Ablation` | **`0.4683`** | `0.5003` | `0.4544` | `0.4731` | `13.4` | `480.0` |
| `StatelessEndpoint_MatrixPower_Diagnostic` | **`0.4833`** | `0.4969` | `0.5041` | `0.4482` | `68.8` | `0.0` |

### `W24-2` (`N2` #10 — Continuous Off-Lattice `SO(48)` Steering & Certified RK4-Stable `StrictMinPotential`)
- **Locked Params:** `w2_omega_reg = 1.0` (Cayley-tangent ridge, interior: `True`); RK4-stable `dt = 0.2`, `steps = 20` (`max_i |R(-lambda_i * dt)| = 0.6704 < 0.85`, `500/500` contraction `< 1e-3`).
- **Lie-Algebra Diagnostics:** World `||[Omega_a, Omega_b]||_F = 5.657`, Learned `||[Omega_a_hat, Omega_b_hat]||_F = 3.972`, AltProcrustes commuting `max ||[K_a, K_b]||_F = 7.09e-15`.

| Arm (Continuous off-lattice `SO(48)`, 64 4-hop eps/seed; ALL lattice/commuting arms share identical RK4 `StrictMinPotential`) | Goal Acc | Mid Acc | Both Acc | Mean Ang Err (rad) | Basin Dist |
|---|---:|---:|---:|---:|---:|
| `ContinuousSO48_StrictMin_N2` | **`0.9469`** | `0.9781` | `0.9437` | `0.1367` | `0.1028` |
| `ExactD4_Plus_StrictMin` | **`0.1344`** | `0.1094` | `0.0187` | `0.5888` | `0.1028` |
| `SymbolicTable16_Plus_StrictMin` | **`0.0063`** | `0.0031` | `0.0000` | `1.5723` | `0.1028` |
| `AbelianCommutingWire_AltProcrustes` | **`0.3531`** | `0.4719` | `0.2094` | `0.5961` | `0.1028` |
| `PotentialAblated_NoRelax_Null` | **`0.3906`** | `0.8031` | `0.3719` | `0.3933` | `1.5923` |
| `SaddlePotential_Null` | **`0.0063`** | `0.0000` | `0.0000` | `1.2173` | `2.4474` |

### `W24-3` (`ARCHIVE` #12 — Causally Necessary In-Loop Haar `SO(48)` `FoldCoreArchive` Under Day-1.5 Overwriting)
- **Locked Dev Params:** `w3_eta_replay = 1.35`, `w3_lam_orth = 0.12`, `w3_lam_rls = 0.01`, `w3_rls_ff = 1.0`, `w3_af_w2_eta = 0.25`, `w3_af_bwd_eta = 0.1`.
- **Live In-Loop Haar `SO(48)` Vault & Exact Real Byte Accounting:** All seeds live Haar `min ||Q_haar - I||_F = 9.627`, `max equiv/roundtrip err = 6.02e-15`. Runtime `W = 18432 B` (IDENTICAL all 7 arms); Persistent Archive geom = `9216 B` (binary `PLTPBV01` vault = `47676 B`); Sleep transient workspace = `32256 B`.

| Arm (`12` triples in `R^48`, Day-1 -> Day-1.5 Overwrite -> Day-2 -> Sleep, matched 1-step `W @ q`) | Joint | Day-1 `A->B` | Day-2 `B->C` | 1-Step `A->C` | Runtime `W` (B) | Persistent (B) | Transient (B) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Sleep_TransitiveFoldCore_Archive` | **`0.9528`** | `0.9958` | `0.8958` | **`0.9667`** | `18432` | `27648` | `32256` |
| `ArchiveFree_SelfComp_W_Plus_EtaW2_DevTuned` | **`0.3764`** | `0.0000` | `1.0000` | **`0.1292`** | `18432` | `18432` | `18432` |
| `ArchiveFree_BackwardRecall_Sleep_DevTuned` | **`0.3694`** | `0.0000` | `1.0000` | **`0.1083`** | `18432` | `18432` | `13824` |
| `AwakeEndOfDayOrth` | **`0.3708`** | `0.0000` | `1.0000` | **`0.1125`** | `18432` | `18432` | `9216` |
| `OnlineRLS_Causal` | **`0.4236`** | `0.1750` | `0.9917` | **`0.1042`** | `18432` | `36864` | `0` |
| `Sleep_NoReplay_Ablation` | **`0.3708`** | `0.0125` | `1.0000` | **`0.1000`** | `18432` | `18432` | `18432` |
| `Sleep_ShuffledArchive_Null` | **`0.2806`** | `0.0000` | `0.8417` | **`0.0000`** | `18432` | `27648` | `32256` |

### `W24-4` (`LANGUAGE` #16 — 75-Token 3-Register Non-One-Hot PoE + 5-Phase DFA + Corpus LM + Live `W_sleep`)
- **Locked Dev Params:** `w4_lam_spd = 0.25`, `w4_mem_presence_thresh = 0.9`, `w4_euc_diag_shrink = 0.2`, `w4_pol_blind_thresh = 0.75`, `w4_sg_temp = 0.6`, `w4_no4p_biases (free 5-param) = [4.5, 0.8, 2.5, 0.5, -1.0]`.
- **Full `SentenceThresholdGate` Compute Curve (`n_samples in {16, 64, 256, 1024}` at locked `temp = 0.6`):** Overall = `{'16': 0.4313, '64': 0.4469, '256': 0.4625, '1024': 0.5312}`, Known = `{'16': 0.0, '64': 0.0312, '256': 0.0625, '1024': 0.2}` (asymptotic saturation requires `~10,000x` samples on 5-token 75-vocab utterances vs 1-pass per-token PoE!).
- **Live Cross-Organ Archive Necessity (`W24-3 -> W24-4`):** Swapping live `W_sleep` for `ArchiveFree_SelfComp_W2` drops task success by `+0.4406` (Awake swap drop: `+0.4406`).
- **Mandatory Opus `B1` Causality Proofs (Seed `45201`):** Replacing corpus `p_base` with `N(0, 25)` noise drops `Full` by **`+0.8750`** (`>= 0.25`); Removing 5-phase DFA drops `Full` by **`+0.5625`** (`>= 0.25`); Minimum active PoE support size = **`3`** (`>= 3`).

| Arm (`64` shared live eps/seed, independent `ExternalWorldOracle` parser, ZERO ground-truth leaks) | Ext-World Success | Known Ans Acc | Missing Q Ext Acc | Missing Syntax | Sense Acc | Rel Acc | Polarity Acc |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Full_Integrated_Mind` | **`0.8781`** | `0.8938` | `0.8625` | `0.8625` | `0.8875` | `1.0000` | `0.9344` |
| `Ablate_EuclideanSense_Only` | **`0.6219`** | `0.6375` | `0.6062` | `0.6125` | `0.6250` | `1.0000` | `0.8156` |
| `Ablate_PolarityBlind_Only` | **`0.4688`** | `0.4750` | `0.4625` | `0.8625` | `0.8875` | `1.0000` | `0.5250` |
| `Ablate_SentenceGate_1024x` | **`0.5312`** | `0.2000` | `0.8625` | `0.8625` | `0.8875` | `1.0000` | `0.9344` |
| `Ablate_UnconstrainedNo4Phase_Only` | **`0.4594`** | `0.8938` | `0.0250` | `0.0250` | `0.8875` | `1.0000` | `0.9344` |
| `Sense_Plus_Memory_TemplateFiller` | **`0.3187`** | `0.3312` | `0.3063` | `0.8625` | `0.8875` | `1.0000` | `0.9344` |
| `MaskedRandomLM_Null` | **`0.0000`** | `0.0000` | `0.0000` | `0.8625` | `0.8875` | `1.0000` | `0.9344` |
| `Diagnostic_ArchiveFreeW2Swap` | **`0.4375`** | `0.0000` | `0.8750` | `1.0000` | `0.8875` | `1.0000` | `0.7625` |
| `Diagnostic_AwakeMemorySwap` | **`0.4375`** | `0.0000` | `0.8750` | `1.0000` | `0.8875` | `1.0000` | `0.7625` |
| `Diagnostic_BannedMainVerb_d440` | **`0.4469`** | `0.8938` | `0.0000` | `0.0000` | `0.8875` | `1.0000` | `0.9344` |

## 4. Strictly Falsifiable Empirical Gates (Zero Algebraic / Constructional Tautologies)

| Empirical Gate | Category | Rule | Observed | Status |
|---|---|---|---|---|
| `w24_1_jittered_path_hazard_thought_separation` | `thought_freeroll` | `main>=0.85 & vsCompMax>=0.15 & ad_cb_margin>=0.12 & vsFixedTick>=0.18` | `main=0.938,vsMax=+0.190,adcb=+0.224,vsFix=+0.222` | PASS |
| `w24_2_continuous_so48_strictmin_n2_separation` | `n2_continuous_so48` | `main>=0.82 & vsCompMax>=0.20 & vsExactD4>=0.20 & vsSymTab16>=0.25 & vsNoRelaxIndep>=0.25` | `main=0.947,vsMax=+0.544,vsD4=+0.812,vsTab=+0.941,s2=+0.475` | PASS |
| `w24_3_day15_eroded_archive_sleep_consolidation` | `archive_day15_necessity` | `sleepJoint>=0.85 & sleepAB>=0.85 & sleepBC>=0.85 & sleepAC>=0.82 & vsCompMax>=0.25 & awakeBC>=0.88 & afW2_AC<=0.35 & afBwd_AC<=0.35` | `J=0.953,AB=0.996,BC=0.896,AC=0.967,vsMax=+0.529,awBC=1.000,afW2=0.129,afBwd=0.108` | PASS |
| `w24_4_integrated_poe_dfa_lang_ext_world_separation` | `language_poe_dfa` | `full>=0.80 & vsCompMax>=0.14 & vsTemplate>=0.35 & vsSG1024>=0.14 & vsNo4P>=0.14 & afW2SwapDrop>=0.25` | `full=0.878,vsMax=+0.253,vsTpl=+0.559,vsSG=+0.347,vsNo4=+0.419,afSwap=+0.441` | PASS |
| `nonredundant_primary_secondary_low_correlation` | `contrast_nonredundancy` | `zero_dups & full 4x4 max_abs_r < 0.80 (identical dev & fresh)` | `dups=0,max_4x4_|r|=0.9493` | **FAIL** |

## 5. Deterministic Unit, Stability, Causality, Purity & Custody Checks (Strictly Separate)

| Unit Check | Category | Rule | Observed | Status |
|---|---|---|---|---|
| `zero_bare_asserts_all_executed_files` | `hygiene` | `== 0` | `0` | PASS |
| `zero_forbidden_ast_text_and_arm_branches_in_d452_body` | `body_purity` | `ast==0 & raw_text==0 & arm_regime_branches==0` | `ast=0,txt=0,arm_br=0` | PASS |
| `pure_physics_ast_clean_all_executed_files` | `hygiene` | `== True (>=12 files)` | `clean=True,n=13` | PASS |
| `live_sys_setprofile_zero_banned_and_pickle_full_seed` | `runtime_purity` | `full_seed & 0 banned/pickle` | `True` | PASS |
| `seed_disjointness_clean_d400_to_d451` | `custody` | `dev vs fresh vs d400..d451 & repo == 0` | `clean=True,stages=52` | PASS |
| `py_vs_pyo_bit_exact_dual_seed` | `determinism` | `python3 == python3 -O == pooled (first & last seed)` | `all_eq=True,seeds=[45201, 45205]` | PASS |
| `dp_wilcoxon_unit_check_verified` | `numerical_identity` | `2^9 brute-force exact match` | `True` | PASS |
| `wave24_thm1a_resonant_gate_and_endpoint_witness` | `analytic_thm1a` | `bistable & M0==M1 & 0 drift & tie_breaks>0 & varlen latch` | `gate=True,pw=True,Mdiff=2.7e-15,drift=0.0e+00,ties=65` | PASS |
| `wave24_thm1bc_rk4_stability_500_contraction_and_so48_lie_algebra` | `stability_thm1bc` | `max|R|<0.85 & 500/500<1e-3 & lam>=0.5 & exp/log<1e-10 & SO det==1 & [Ka,Kb]<1e-12` | `|R|=0.6704,c500=500/500(3.0e-04),lam=2.00,expLog=1.0e-13,[Ka,Kb]=7.1e-15,so=True` | PASS |
| `wave24_thm2_live_inloop_haar_so48_archive_and_byte_accounting` | `archive_thm2` | `ns<1e-11 & awake_ac<1e-13 & live Haar ||Q-I||>8 & err<1e-11 all seeds & W==18432B` | `ns=2.8e-15,awAC=0.0e+00,liveOk=True,min|Q-I|=9.63,err=6.0e-15,W=18432B(eq=True)` | PASS |
| `wave24_thm3_w4_pbase_noise_and_dfa_removal_causality_proofs` | `causality_thm3` | `pbaseDrop>=0.25 & dfaDrop>=0.25 & minSupp>=3 & zeroW<=0.05 & lohe/Z2/SPD/banned` | `pbaseDrop=+0.875,dfaDrop=+0.562,supp=3,w0Kn=0.000,spd=True,ban=0.000` | PASS |
| `selection_sha256_and_prereg_lock_custody` | `custody` | `canonical sha match & lock verified` | `sha=82701de908,lock=dev` | PASS |

## 6. Honest Scope & Architectural Disclosures
- **`d452_body.py` Readout Honesty:** Continuous-time `loheRHS` competition concentrates energy on the winning oscillator; thin threshold-firing / sign-quadrant decoders (`readout_threshold_lit`, `current_basin_index`) map firing thresholds (`p_k > 0.5 + 1e-9`) and torus signs (`cos(theta_k) < 0`) to discrete symbols with exact `-1` tie deadband (not claimed as zero index decoding).
- **`W24-1` (`THOUGHT`) Scope:** Evaluates autonomous continuous-time 2-tick resonance-gated path-hazard rollouts on variable-length jittered unit-norm streams (`L_ep in {7..13}`). Per-template accuracies cleanly separate strictly empirical non-commuting separation (`AD/CB`) from commutator-blind (`E/F`) and `k=1` templates; both true-operator (`< 1e-13`) and learned-operator endpoint discrepancies are reported explicitly.
- **`W24-2` (`N2`) Scope:** Evaluates continuous off-lattice `SO(48)` `so(3)^16` Lie-algebra 4-hop steering coupled to certified RK4-stable `StrictMinPotentialS1x3` (`dt = 0.20, steps = 20`, `max_i |R(-lambda_i * dt)| = 0.6704 < 0.85`, `500/500` perturbations contracting `< 1e-3`). Both `ExactD4_Plus_StrictMin` and `SymbolicTable16_Plus_StrictMin` run with the exact same RK4 `StrictMinPotential` and are directly in the max-comparator set.
- **`W24-3` (`ARCHIVE`) Scope:** Evaluates archive necessity under capacity-limited Day-1.5 overwriting in `V_A -> V_B` at matched 1-step `W @ q` runtime latency (`18,432 B` identical across all 7 arms), with live in-loop Haar `SO(48)` `FoldCoreArchive` export/SHA-256/Procrustes unfold and explicit persistent + sleep-transient byte accounting. Both dev-tuned archive-free offline comparators (`W + eta W^2` and backward-recall sleep) sit directly in the max-comparator set.
- **`W24-4` (`LANGUAGE`) Scope:** Evaluates a closed 75-token, 3-register grounded micro-language with corpus-derived bigram `p_base` (zero hand-set comparator logits), non-one-hot multi-token PoE (`|support| == 3` every slot), causally necessary 5-phase DFAs over position-agnostic grounding masks, independent `ExternalWorldOracle`, zero ground-truth leaks, free 5-parameter position-blind comparator, `Sense_Plus_Memory_TemplateFiller`, `SentenceThresholdGate` compute curve `{16, 64, 256, 1024}` (noting asymptotic convergence at `~10,000x` samples), and live archive-necessary `W24-3 W_sleep` coupling.
