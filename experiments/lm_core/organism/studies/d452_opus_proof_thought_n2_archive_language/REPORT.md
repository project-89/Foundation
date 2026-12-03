# Stage S11-v3 (`d452_opus_proof_thought_n2_archive_language`) — SEALED FRESH CONFIRMATORY REPORT (n = 20) (PASS)

- **Overall Verdict:** **`PASS`** — Primary Holm `4/4`, Secondary Directional BH-FDR `4/4` (reversals: `0`), Empirical Gates `5/5`, Unit & Causality Checks `12/12`.
- **Wave 24 Lean 4 Reference:** `Foundation/Rung0_Substrate/PathHazardThoughtTransitiveConsolidationAndPolarityLaws.lean` (merged on `Foundation/main @ 25e4b257c`, Unanimous Dual-Family R2 APPROVE `0B/0S/0m`, DESIGN `11.436`).
- **Timestamp (UTC):** `2026-12-03T18:24:53Z` | **Seeds (`n = 20`):** `45211..45230` | **Wall Time:** `71.709s`
- **Python / NumPy:** `3.11.2` / `2.3.5`
- **Pre-Fresh Lock Verified:** `True` (`19/19`, `lock_sha256 = 337e2eefd886503a9b1102c1100cdc63bd1d7fb51342d62d79109c86ddf37263`)
- **Locked Dev Hyperparams `selection_sha256`:** `82701de908ac49ae040f67f15b215a526d2730fb6c7ef23938fc2351725fe0da` (`core_interior_map = {'w1_tau_haz_main': True, 'w2_omega_reg': True, 'w3_eta_replay': True, 'w4_lam_spd': True}`)
- **Dual-Seed Bit-Exact `python3 == python3 -O` Parity:** `True` (seed 45211: `ea7d1ae15560...` (eq=True), seed 45230: `55b6651a95cf...` (eq=True))

## 1. Four Primary Confirmatory Contrasts (Holm-Bonferroni `m = 4`, `alpha = 0.05`)

| Rung | Contrast | Mean Diff | 95% Student-t CI | W/T/L | Raw Exact Wilcoxon `p` | Holm `p_adj` | Status |
|---|---|---:|---:|---:|---:|---:|---|
| `W24-1` | `W24_1_PathHazardThought_vs_MaxComparator` | `+0.201250` | `[+0.1783, +0.2242]` | `20/0/0` | `1.91e-06` | `7.63e-06` | **CONFIRMED** |
| `W24-2` | `W24_2_ContinuousPhaseN2_vs_MaxComparator` | `+0.552344` | `[+0.5262, +0.5785]` | `20/0/0` | `1.91e-06` | `7.63e-06` | **CONFIRMED** |
| `W24-3` | `W24_3_TransitiveSleepArchive_vs_MaxComparator` | `+0.501736` | `[+0.4852, +0.5183]` | `20/0/0` | `1.91e-06` | `7.63e-06` | **CONFIRMED** |
| `W24-4` | `W24_4_IntegratedLangWorld_vs_MaxComparator` | `+0.267188` | `[+0.2379, +0.2964]` | `20/0/0` | `1.91e-06` | `7.63e-06` | **CONFIRMED** |

## 2. Four Independent-Split Secondary Contrasts (Directional BH-FDR `m = 4`, `q = 0.05`)

| Rung | Contrast (Independent Held-Out Split) | Mean Diff | 95% Student-t CI | W/T/L | Raw `p` | BH `q` | Status |
|---|---|---:|---:|---:|---:|---:|---|
| `W24-1` | `S1_W24_1_ResonantGate_vs_FixedTickCounter_Indep` | `+0.219167` | `[+0.2015, +0.2368]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `W24-2` | `S2_W24_2_StrictMin_vs_NoRelax_Indep` | `+0.533594` | `[+0.5113, +0.5559]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `W24-3` | `S3_W24_3_SleepArchive_vs_ArchiveFreeW2_Indep` | `+0.859375` | `[+0.8377, +0.8810]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `W24-4` | `S4_W24_4_FullMind_vs_ArchiveFreeW2Swap_Indep` | `+0.426563` | `[+0.4099, +0.4432]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |

**Full `4x4` Non-Redundancy Correlation Matrix (`max |r| = 0.5350`, worst pair: `['W24_4_IntegratedLangWorld_vs_MaxComparator', 'S4_W24_4_FullMind_vs_ArchiveFreeW2Swap_Indep']`, rule `< 0.80` identical on dev & fresh):**

| Primary \ Secondary | `S1 (Indep)` | `S2 (Indep)` | `S3 (Indep)` | `S4 (Indep)` |
|---|---:|---:|---:|---:|
| `W24_1_PathHazardThought_vs_MaxComparator` | `+0.4201` | `-0.2216` | `+0.4323` | `+0.1067` |
| `W24_2_ContinuousPhaseN2_vs_MaxComparator` | `-0.2252` | `+0.1399` | `-0.2636` | `+0.1484` |
| `W24_3_TransitiveSleepArchive_vs_MaxComparator` | `+0.0423` | `+0.3734` | `-0.3451` | `+0.1249` |
| `W24_4_IntegratedLangWorld_vs_MaxComparator` | `+0.1875` | `+0.1973` | `+0.1392` | `+0.5350` |

## 3. Per-Rung Physical Arm Breakdowns & Locked Dev Hyperparameters

### `W24-1` (`THOUGHT` #14 — Variable-Length Jittered Path-Hazard Rollout & Autonomous Resonance Gate)
- **Locked Dev Params:** `w1_tau_haz_main = 0.06`, `w1_tau_haz_abelian = 0.06`, `w1_tau_haz_myopic = -0.12`, `w1_fixed_tick_period = 4` (dev-tuned over `k in 2..15`).
- **Stream & Operator Diagnostics:** Episode lengths `L_ep in [7..13]` (exact unit norm), `||[R_r, R_f]||_F = 8.000`, true-operator `max ||M_0 x_0 - M_1 x_0|| = 2.47e-15`, learned-operator `mean/max ||M_0_hat x_0 - M_1_hat x_0|| = 0.5166 / 0.8165`, `I_outer drift = 0.00e+00`, `ResonantGate TP/FP = 120.0/120, 0.0`.

| Arm (`D_4 subset SO(32)`, 120 variable-length eps/seed) | Overall Acc | `k=1` Acc | `AD/CB` Acc (Empirical) | `E/F` Acc (Comm-Blind) | Tie Breaks | Rollout Opens |
|---|---:|---:|---:|---:|---:|---:|
| `ResonantGate_PathHazard_FreeRoll` | **`0.9321`** | `0.9189` | `0.9359` | `0.9376` | `0.5` | `0.0` |
| `FixedTickCounter_DevTuned` | **`0.7175`** | `0.6920` | `0.7264` | `0.7241` | `7.8` | `120.0` |
| `AbelianCommuting_Thought_DevTuned` | **`0.6775`** | `0.8834` | `0.7359` | `0.4682` | `16.2` | `0.0` |
| `SinglePath_Myopic_DevTuned` | **`0.6021`** | `0.9647` | `0.4795` | `0.4845` | `50.0` | `0.0` |
| `ShuffledContext_Roll_Null` | **`0.5154`** | `0.5429` | `0.5041` | `0.5069` | `20.6` | `0.1` |
| `AlwaysOpen_Gate_Ablation` | **`0.5058`** | `0.4801` | `0.5191` | `0.5086` | `11.6` | `480.0` |
| `StatelessEndpoint_MatrixPower_Diagnostic` | **`0.4958`** | `0.4906` | `0.5142` | `0.4811` | `65.2` | `0.0` |

### `W24-2` (`N2` #10 — Continuous Off-Lattice `SO(48)` Steering & Certified RK4-Stable `StrictMinPotential`)
- **Locked Params:** `w2_omega_reg = 1.0` (Cayley-tangent ridge, interior: `True`); RK4-stable `dt = 0.2`, `steps = 20` (`max_i |R(-lambda_i * dt)| = 0.6704 < 0.85`, `500/500` contraction `< 1e-3`).
- **Lie-Algebra Diagnostics:** World `||[Omega_a, Omega_b]||_F = 5.657`, Learned `||[Omega_a_hat, Omega_b_hat]||_F = 3.960`, AltProcrustes commuting `max ||[K_a, K_b]||_F = 7.61e-15`.

| Arm (Continuous off-lattice `SO(48)`, 64 4-hop eps/seed; ALL lattice/commuting arms share identical RK4 `StrictMinPotential`) | Goal Acc | Mid Acc | Both Acc | Mean Ang Err (rad) | Basin Dist |
|---|---:|---:|---:|---:|---:|
| `ContinuousSO48_StrictMin_N2` | **`0.9477`** | `0.9773` | `0.9477` | `0.1305` | `0.0955` |
| `ExactD4_Plus_StrictMin` | **`0.1336`** | `0.0789` | `0.0070` | `0.5896` | `0.0955` |
| `SymbolicTable16_Plus_StrictMin` | **`0.0047`** | `0.0016` | `0.0000` | `1.5743` | `0.0955` |
| `AbelianCommutingWire_AltProcrustes` | **`0.3398`** | `0.4578` | `0.2117` | `0.5989` | `0.0955` |
| `PotentialAblated_NoRelax_Null` | **`0.3867`** | `0.7852` | `0.3758` | `0.4127` | `1.6197` |
| `SaddlePotential_Null` | **`0.0094`** | `0.0000` | `0.0000` | `1.2489` | `2.4512` |

### `W24-3` (`ARCHIVE` #12 — Causally Necessary In-Loop Haar `SO(48)` `FoldCoreArchive` Under Day-1.5 Overwriting)
- **Locked Dev Params:** `w3_eta_replay = 1.35`, `w3_lam_orth = 0.12`, `w3_lam_rls = 0.01`, `w3_rls_ff = 1.0`, `w3_af_w2_eta = 0.25`, `w3_af_bwd_eta = 0.1`.
- **Live In-Loop Haar `SO(48)` Vault & Exact Real Byte Accounting:** All seeds live Haar `min ||Q_haar - I||_F = 9.618`, `max equiv/roundtrip err = 6.01e-15`. Runtime `W = 18432 B` (IDENTICAL all 7 arms); Persistent Archive geom = `9216 B` (binary `PLTPBV01` vault = `47676 B`); Sleep transient workspace = `32256 B`.

| Arm (`12` triples in `R^48`, Day-1 -> Day-1.5 Overwrite -> Day-2 -> Sleep, matched 1-step `W @ q`) | Joint | Day-1 `A->B` | Day-2 `B->C` | 1-Step `A->C` | Runtime `W` (B) | Persistent (B) | Transient (B) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Sleep_TransitiveFoldCore_Archive` | **`0.9361`** | `0.9938` | `0.8562` | **`0.9583`** | `18432` | `27648` | `32256` |
| `ArchiveFree_SelfComp_W_Plus_EtaW2_DevTuned` | **`0.3569`** | `0.0000` | `0.9938` | **`0.0771`** | `18432` | `18432` | `18432` |
| `ArchiveFree_BackwardRecall_Sleep_DevTuned` | **`0.3538`** | `0.0000` | `0.9917` | **`0.0698`** | `18432` | `18432` | `13824` |
| `AwakeEndOfDayOrth` | **`0.3559`** | `0.0000` | `0.9917` | **`0.0760`** | `18432` | `18432` | `9216` |
| `OnlineRLS_Causal` | **`0.4344`** | `0.2344` | `0.9927` | **`0.0760`** | `18432` | `36864` | `0` |
| `Sleep_NoReplay_Ablation` | **`0.3601`** | `0.0135` | `0.9917` | **`0.0750`** | `18432` | `18432` | `18432` |
| `Sleep_ShuffledArchive_Null` | **`0.2878`** | `0.0000` | `0.8604` | **`0.0031`** | `18432` | `27648` | `32256` |

### `W24-4` (`LANGUAGE` #16 — 75-Token 3-Register Non-One-Hot PoE + 5-Phase DFA + Corpus LM + Live `W_sleep`)
- **Locked Dev Params:** `w4_lam_spd = 0.25`, `w4_mem_presence_thresh = 0.9`, `w4_euc_diag_shrink = 0.2`, `w4_pol_blind_thresh = 0.75`, `w4_sg_temp = 0.6`, `w4_no4p_biases (free 5-param) = [4.5, 0.8, 2.5, 0.5, -1.0]`.
- **Full `SentenceThresholdGate` Compute Curve (`n_samples in {16, 64, 256, 1024}` at locked `temp = 0.6`):** Overall = `{'16': 0.4383, '64': 0.4398, '256': 0.4531, '1024': 0.5086}`, Known = `{'16': 0.0016, '64': 0.0047, '256': 0.0312, '1024': 0.1422}` (asymptotic saturation requires `~10,000x` samples on 5-token 75-vocab utterances vs 1-pass per-token PoE!).
- **Live Cross-Organ Archive Necessity (`W24-3 -> W24-4`):** Swapping live `W_sleep` for `ArchiveFree_SelfComp_W2` drops task success by `+0.4141` (Awake swap drop: `+0.4141`).
- **Mandatory Opus `B1` Causality Proofs (Seed `45211`):** Replacing corpus `p_base` with `N(0, 25)` noise drops `Full` by **`+0.7812`** (`>= 0.25`); Removing 5-phase DFA drops `Full` by **`+0.4844`** (`>= 0.25`); Minimum active PoE support size = **`3`** (`>= 3`).

| Arm (`64` shared live eps/seed, independent `ExternalWorldOracle` parser, ZERO ground-truth leaks) | Ext-World Success | Known Ans Acc | Missing Q Ext Acc | Missing Syntax | Sense Acc | Rel Acc | Polarity Acc |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Full_Integrated_Mind` | **`0.8625`** | `0.8500` | `0.8750` | `0.8766` | `0.8773` | `1.0000` | `0.9250` |
| `Ablate_EuclideanSense_Only` | **`0.5945`** | `0.5672` | `0.6219` | `0.6234` | `0.6016` | `1.0000` | `0.7828` |
| `Ablate_PolarityBlind_Only` | **`0.4273`** | `0.4156` | `0.4391` | `0.8766` | `0.8773` | `1.0000` | `0.4930` |
| `Ablate_SentenceGate_1024x` | **`0.5086`** | `0.1422` | `0.8750` | `0.8766` | `0.8773` | `1.0000` | `0.9250` |
| `Ablate_UnconstrainedNo4Phase_Only` | **`0.4367`** | `0.8500` | `0.0234` | `0.0250` | `0.8773` | `1.0000` | `0.9250` |
| `Sense_Plus_Memory_TemplateFiller` | **`0.3281`** | `0.3297` | `0.3266` | `0.8766` | `0.8773` | `1.0000` | `0.9250` |
| `MaskedRandomLM_Null` | **`0.0000`** | `0.0000` | `0.0000` | `0.8766` | `0.8773` | `1.0000` | `0.9250` |
| `Diagnostic_ArchiveFreeW2Swap` | **`0.4484`** | `0.0000` | `0.8969` | `1.0000` | `0.8773` | `1.0000` | `0.7555` |
| `Diagnostic_AwakeMemorySwap` | **`0.4484`** | `0.0000` | `0.8969` | `1.0000` | `0.8773` | `1.0000` | `0.7555` |
| `Diagnostic_BannedMainVerb_d440` | **`0.4250`** | `0.8500` | `0.0000` | `0.0000` | `0.8773` | `1.0000` | `0.9250` |

## 4. Strictly Falsifiable Empirical Gates (Zero Algebraic / Constructional Tautologies)

| Empirical Gate | Category | Rule | Observed | Status |
|---|---|---|---|---|
| `w24_1_jittered_path_hazard_thought_separation` | `thought_freeroll` | `main>=0.85 & vsCompMax>=0.15 & ad_cb_margin>=0.12 & vsFixedTick>=0.18` | `main=0.932,vsMax=+0.201,adcb=+0.200,vsFix=+0.215` | PASS |
| `w24_2_continuous_so48_strictmin_n2_separation` | `n2_continuous_so48` | `main>=0.82 & vsCompMax>=0.20 & vsExactD4>=0.20 & vsSymTab16>=0.25 & vsNoRelaxIndep>=0.25` | `main=0.948,vsMax=+0.552,vsD4=+0.814,vsTab=+0.943,s2=+0.534` | PASS |
| `w24_3_day15_eroded_archive_sleep_consolidation` | `archive_day15_necessity` | `sleepJoint>=0.85 & sleepAB>=0.85 & sleepBC>=0.85 & sleepAC>=0.82 & vsCompMax>=0.25 & awakeBC>=0.88 & afW2_AC<=0.35 & afBwd_AC<=0.35` | `J=0.936,AB=0.994,BC=0.856,AC=0.958,vsMax=+0.502,awBC=0.992,afW2=0.077,afBwd=0.070` | PASS |
| `w24_4_integrated_poe_dfa_lang_ext_world_separation` | `language_poe_dfa` | `full>=0.80 & vsCompMax>=0.14 & vsTemplate>=0.35 & vsSG1024>=0.14 & vsNo4P>=0.14 & afW2SwapDrop>=0.25` | `full=0.863,vsMax=+0.267,vsTpl=+0.534,vsSG=+0.354,vsNo4=+0.426,afSwap=+0.414` | PASS |
| `nonredundant_primary_secondary_low_correlation` | `contrast_nonredundancy` | `zero_dups & full 4x4 max_abs_r < 0.80 (identical dev & fresh)` | `dups=0,max_4x4_|r|=0.5350` | PASS |

## 5. Deterministic Unit, Stability, Causality, Purity & Custody Checks (Strictly Separate)

| Unit Check | Category | Rule | Observed | Status |
|---|---|---|---|---|
| `zero_bare_asserts_all_executed_files` | `hygiene` | `== 0` | `0` | PASS |
| `zero_forbidden_ast_text_and_arm_branches_in_d452_body` | `body_purity` | `ast==0 & raw_text==0 & arm_regime_branches==0` | `ast=0,txt=0,arm_br=0` | PASS |
| `pure_physics_ast_clean_all_executed_files` | `hygiene` | `== True (>=12 files)` | `clean=True,n=13` | PASS |
| `live_sys_setprofile_zero_banned_and_pickle_full_seed` | `runtime_purity` | `full_seed & 0 banned/pickle` | `True` | PASS |
| `seed_disjointness_clean_d400_to_d451` | `custody` | `dev vs fresh vs d400..d451 & repo == 0` | `clean=True,stages=52` | PASS |
| `py_vs_pyo_bit_exact_dual_seed` | `determinism` | `python3 == python3 -O == pooled (first & last seed)` | `all_eq=True,seeds=[45211, 45230]` | PASS |
| `dp_wilcoxon_unit_check_verified` | `numerical_identity` | `2^9 brute-force exact match` | `True` | PASS |
| `wave24_thm1a_resonant_gate_and_endpoint_witness` | `analytic_thm1a` | `bistable & M0==M1 & 0 drift & tie_breaks>0 & varlen latch` | `gate=True,pw=True,Mdiff=2.5e-15,drift=0.0e+00,ties=51` | PASS |
| `wave24_thm1bc_rk4_stability_500_contraction_and_so48_lie_algebra` | `stability_thm1bc` | `max|R|<0.85 & 500/500<1e-3 & lam>=0.5 & exp/log<1e-10 & SO det==1 & [Ka,Kb]<1e-12` | `|R|=0.6704,c500=500/500(3.2e-04),lam=2.00,expLog=1.0e-13,[Ka,Kb]=7.6e-15,so=True` | PASS |
| `wave24_thm2_live_inloop_haar_so48_archive_and_byte_accounting` | `archive_thm2` | `ns<1e-11 & awake_ac<1e-13 & live Haar ||Q-I||>8 & err<1e-11 all seeds & W==18432B` | `ns=2.5e-15,awAC=0.0e+00,liveOk=True,min|Q-I|=9.62,err=6.0e-15,W=18432B(eq=True)` | PASS |
| `wave24_thm3_w4_pbase_noise_and_dfa_removal_causality_proofs` | `causality_thm3` | `pbaseDrop>=0.25 & dfaDrop>=0.25 & minSupp>=3 & zeroW<=0.05 & lohe/Z2/SPD/banned` | `pbaseDrop=+0.781,dfaDrop=+0.484,supp=3,w0Kn=0.000,spd=True,ban=0.000` | PASS |
| `selection_sha256_and_prereg_lock_custody` | `custody` | `canonical sha match & lock verified` | `sha=82701de908,lock=True` | PASS |

## 6. Honest Scope & Architectural Disclosures
- **`d452_body.py` Readout Honesty:** Continuous-time `loheRHS` competition concentrates energy on the winning oscillator; thin threshold-firing / sign-quadrant decoders (`readout_threshold_lit`, `current_basin_index`) map firing thresholds (`p_k > 0.5 + 1e-9`) and torus signs (`cos(theta_k) < 0`) to discrete symbols with exact `-1` tie deadband (not claimed as zero index decoding).
- **`W24-1` (`THOUGHT`) Scope:** Evaluates autonomous continuous-time 2-tick resonance-gated path-hazard rollouts on variable-length jittered unit-norm streams (`L_ep in {7..13}`). Per-template accuracies cleanly separate strictly empirical non-commuting separation (`AD/CB`) from commutator-blind (`E/F`) and `k=1` templates; both true-operator (`< 1e-13`) and learned-operator endpoint discrepancies are reported explicitly.
- **`W24-2` (`N2`) Scope:** Evaluates continuous off-lattice `SO(48)` `so(3)^16` Lie-algebra 4-hop steering coupled to certified RK4-stable `StrictMinPotentialS1x3` (`dt = 0.20, steps = 20`, `max_i |R(-lambda_i * dt)| = 0.6704 < 0.85`, `500/500` perturbations contracting `< 1e-3`). Both `ExactD4_Plus_StrictMin` and `SymbolicTable16_Plus_StrictMin` run with the exact same RK4 `StrictMinPotential` and are directly in the max-comparator set.
- **`W24-3` (`ARCHIVE`) Scope:** Evaluates archive necessity under capacity-limited Day-1.5 overwriting in `V_A -> V_B` at matched 1-step `W @ q` runtime latency (`18,432 B` identical across all 7 arms), with live in-loop Haar `SO(48)` `FoldCoreArchive` export/SHA-256/Procrustes unfold and explicit persistent + sleep-transient byte accounting. Both dev-tuned archive-free offline comparators (`W + eta W^2` and backward-recall sleep) sit directly in the max-comparator set.
- **`W24-4` (`LANGUAGE`) Scope:** Evaluates a closed 75-token, 3-register grounded micro-language with corpus-derived bigram `p_base` (zero hand-set comparator logits), non-one-hot multi-token PoE (`|support| == 3` every slot), causally necessary 5-phase DFAs over position-agnostic grounding masks, independent `ExternalWorldOracle`, zero ground-truth leaks, free 5-parameter position-blind comparator, `Sense_Plus_Memory_TemplateFiller`, `SentenceThresholdGate` compute curve `{16, 64, 256, 1024}` (noting asymptotic convergence at `~10,000x` samples), and live archive-necessary `W24-3 W_sleep` coupling.
