# Stage S12 (`d448_world_agency_and_detachment_integration`) — SEALED FRESH CONFIRMATORY REPORT (n = 20) (PASS)

- **Overall Verdict:** **`PASS`** — Primary Holm `4/4`, Secondary Directional BH-FDR `4/4` (reversals: `0`), Empirical Gates `6/6`, Unit & Architectural Checks `14/14`.
- **Wave 22 Lean 4 Realization:** `Foundation/Rung0_Substrate/UnifiedOrganIntegrationAndGroundingLaws.lean` — Theorem 4 `(b, c)` (`autonomous_freeroll_thought_threeway_agency_and_detached_world_viability`) plus Theorem 1 `(b, c)` PoE grounding & 4-phase clause grammar.
- **Timestamp (UTC):** `2026-12-03T14:58:58Z` | **Seeds (`n = 20`):** `44811..44830` | **Wall Time:** `55.807s`
- **Python / NumPy:** `3.11.2` / `2.3.5`
- **Pre-Fresh Lock Verified:** `True` (`12/12`, `lock_sha256 = e8ec347883dabdb015efe155447e7afa77bdd12ac5ccceed83e2af74b49d378d`)
- **Locked Dev Hyperparams `selection_sha256`:** `948afce697b1114ca480d59bbae97d2604f578b2b442c0218e346047e15b0615`
- **Bit-Exact `python3 == python3 -O` Parity:** `True` (`sha256 = 0665f5f2dd75082003d1d5d484523ee2609a8988a724a61faf5324e962679ce2`)

## 1. Four Primary Confirmatory Contrasts (Holm-Bonferroni `m = 4`, `alpha = 0.05`)

| Rung | Contrast | Mean Diff | 95% Student-t CI | W/T/L | Raw Exact Wilcoxon `p` | Holm `p_adj` | Status |
|---|---|---:|---:|---:|---:|---:|---|
| `WAD-1` | `WAD_1_LiveMindS3_vs_MaxComparator_Viab` | `+0.534028` | `[+0.5045, +0.5636]` | `20/0/0` | `1.91e-06` | `7.63e-06` | **CONFIRMED** |
| `WAD-2` | `WAD_2_OscAgency1_vs_MaxComparator_Util` | `+0.055917` | `[+0.0379, +0.0740]` | `18/1/1` | `9.54e-05` | `9.54e-05` | **CONFIRMED** |
| `WAD-3` | `WAD_3_OscAgency2_vs_MaxComparator_Viab` | `+0.415972` | `[+0.3798, +0.4521]` | `20/0/0` | `1.91e-06` | `7.63e-06` | **CONFIRMED** |
| `WAD-4` | `WAD_4_LiveMindDetached_vs_MaxDetachedComparator_Viab` | `+0.367014` | `[+0.3444, +0.3897]` | `20/0/0` | `1.91e-06` | `7.63e-06` | **CONFIRMED** |

## 2. Four Pruned Non-Redundant Secondary Contrasts (Directional BH-FDR `m = 4`, `q = 0.05`)

| Rung | Contrast | Mean Diff | 95% Student-t CI | W/T/L | Raw `p` | BH `q` | Status |
|---|---|---:|---:|---:|---:|---:|---|
| `WAD-1` | `S1_WAD1_NonAbelian_OrderInteraction_DiD` | `+0.290105` | `[+0.2321, +0.3482]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `WAD-2` | `S2_WAD2_OscAgency1_LowVsHighClarity_WaitSelectivity` | `+0.520132` | `[+0.4790, +0.5612]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `WAD-3` | `S3_WAD3_ThreeWay_vs_NoReplayLearnSkip_Domain0Acc` | `+0.632292` | `[+0.5975, +0.6671]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |
| `WAD-4` | `S4_WAD4_LeakyCore_DetachmentCollapse_Magnitude` | `+0.358333` | `[+0.3372, +0.3795]` | `20/0/0` | `1.91e-06` | `1.91e-06` | `CONFIRMED` |

## 3. Per-Rung Physical Arm Breakdowns & Locked Dev Hyperparameters

### `WAD-1` (`WORLD-1` & `WORLD-2` — Multi-Step Non-Abelian `S_3` Consequence World)
- **Locked Dev Parameters (`44801..44805`):** `abelian_z6_phi = [0, 2, 4, 3, 5, 1]` (exhaustive best of 60 distinct `Z_6` group laws / 120 bijections), `open_loop_script = [1, 1, 1, 1, 1, 1]`.
- **Action-Permuted Causal Observation Divergence (`Delta_obs`):** `0.5527`.

| Arm (`T = 6` ticks, `24` episodes/seed, `||o_t|| == 1.0`) | Viability | Post-t0 Commuting Acc | Post-t0 Non-Commuting Acc |
|---|---:|---:|---:|
| `LiveMind_S3Core` (`SO(12)` left/right `S_3`) | **`0.8736`** | `0.9618` | `0.7868` |
| `OrderReversed_S3Core` (`SO(12)` swapped `L(d)`) | **`0.2618`** | `0.4756` | `0.0105` |
| `AbelianNonId_Core` (commuting `Z_6 subset SO(12)`) | **`0.3319`** | `0.4636` | `0.1766` |
| `ActionPermuted_Null` | `0.2170` | `—` | `—` |
| `OpenLoop_DevBestScript` | `0.1639` | `—` | `—` |
| `ObservationReplay_ClosedLoop` | `0.1628` | `—` | `—` |

### `WAD-2` (`AGENCY-1` — Pure-Oscillator Continuous-SNR Speak-vs-Wait, Curing `d440 B1/B2`)
- **Locked Dev Smooth Calibration Map (`s(a_0) = -0.5 log(1 - H(a_0) + 1e-4) -> p_hat`):** `p0=(slope=2.5, mid=0.6)`, `p_after=(slope=5.0, mid=-0.3)` (Brier-fitted on dev seeds only).

| Arm (`48` trials/seed, `alpha ~ U(0.18, 0.90)`, `||x|| == 1.0`, identical 8-osc readout) | Net Utility | Accuracy | Wait Rate |
|---|---:|---:|---:|
| `LiveMind_OscAgency1` (`twoOscAmpQuat` RK4) | **`+0.7332`** | `0.9563` | `0.6375` |
| `AlwaysWait` | **`+0.6760`** | `0.9677` | `1.0000` |
| `AlwaysSpeak` | **`+0.2362`** | `0.7063` | `0.0000` |
| `RandomMatched_Gate` | `+0.5383` | `0.8812` | `0.6375` |
| `ShuffledEvidence_OscGate` | `+0.5220` | `0.8750` | `0.6375` |
| `FixedNorm_Gate` (`||x_0|| == 1.0` constant) | `+0.6760` | `0.9677` | `1.0000` |

### `WAD-3` (`AGENCY-2` — 3-Way `{Learn, Replay, Skip}` under Strict Budget `E_max = 24.0`, `M_max = 20`)
- **Locked Dev Parameters:** `drive_params = {'alpha_l': 1.4, 'c_l_eff': 0.3, 'alpha_r': 1.0, 'c_r_eff': 0.3, 'coh_power': 2.0}`, `FixedPeriodicReplay = (learn_stride=3, replay_stride=5)`.

| Arm (`T = 60` unlabeled ticks, 3 domains x 6 concepts, `||x|| == 1.0`) | Final Viab | Dom 0 | Dom 1 | Dom 2 | Energy | Slots | L / R / S |
|---|---:|---:|---:|---:|---:|---:|---:|
| `LiveMind_OscAgency2` | **`0.9917`** | `1.0000` | `1.0000` | `0.9750` | `22.46` | `18.2` | `18.2/9.3/32.4` |
| `NoReplay_LearnOrSkip_Ablation` | **`0.7691`** | `0.3677` | `0.9396` | `1.0000` | `18.45` | `18.4` | `18.4/0.0/41.5` |
| `FixedPeriodicReplay_Budgeted` | **`0.5510`** | `0.7448` | `0.5271` | `0.3812` | `23.60` | `20.0` | `20.0/8.0/32.0` |
| `AlwaysLearn_Budgeted` | **`0.3503`** | `0.7635` | `0.2625` | `0.0250` | `24.00` | `20.0` | `24.0/0.0/36.0` |
| `RandomMatched_3Way` | **`0.5285`** | `0.6667` | `0.5094` | `0.4094` | `22.25` | `18.2` | `18.2/8.9/32.9` |
| `AlwaysSkip_Budgeted` | **`0.0556`** | `0.1667` | `0.0000` | `0.0000` | `0.00` | `0.0` | `0.0/0.0/60.0` |

### `WAD-4` (`AGENCY-3` + Global Invariant #6 — Live Executing `LangInterface` Detachment & `LeakyCore` Negative Control)
- **Architectural Detachment Diff (`LiveMind_Attached` vs `LiveMind_Detached`, across all `20` seeds):** `max_abs_core_diff = 0.000000e+00`, `max_abs_action_diff = 0.000000e+00`, `max_abs_viab_diff = 0.000000e+00` *(classified under `unit_checks` as an architectural invariant)*.
- **Live `ReadOnlyLangInterface` Diversity:** `min = 56`, `mean = 61.25` distinct grounded grammatical utterances/seed (PoE ungrounded mass = `0.0e+00`, 4-phase grammar = `True`).

| Arm (`T = 6` ticks, `24` episodes/seed) | Closed-Loop Viability |
|---|---:|
| `LiveMind_Attached` (live PoE + 4-phase `ReadOnlyLangInterface`) | **`0.8753`** |
| `LiveMind_Detached` (`lang = None`) | **`0.8753`** |
| `LeakyCore_LangCoupled_Attached` (`ACTUATOR-ROUTE-V1` violator, attached) | **`0.8667`** |
| `LeakyCore_LangCoupled_Detached` (`ACTUATOR-ROUTE-V1` violator, `lang = None`) | **`0.5083`** |
| `OpenLoop_Detached` | `0.1694` |
| `ObsReplay_Detached` | `0.1622` |

**Sample Live Emitted Utterances (Seed 0):**
- `what does right-swap resolve face-two under slip-ab ?`
- `ccw-twist resolves slip-ab from pair-ac toward origin .`
- `hold resolves calm-drift from origin toward origin .`
- `cw-twist balances spin-rev from origin toward origin .`
- `right-swap resolves slip-bc from origin toward origin .`
- `hold cancels calm-drift from origin toward origin .`

## 4. Strictly Falsifiable Empirical Gates (Zero Analytic / Architectural Tautologies)

| Empirical Gate | Category | Rule | Observed | Status |
|---|---|---|---|---|
| `wad1_causal_world_intervention_and_nondegenerate_abelian` | `world_causality_and_baseline` | `perm_obs_div>0.25 & abelian_viab>=0.30 & live_viab>=0.75` | `div=0.553,ab=0.332,live=0.874` | PASS |
| `wad2_nondegenerate_working_baselines_and_interior_wait` | `agency1_baseline_sanity` | `always_speak_acc>=0.65 & always_wait_acc>=0.85 & wait_rate in [0.15, 0.75]` | `spk=0.706,wt=0.968,wr=0.637` | PASS |
| `wad3_threeway_all_modes_active_and_nondegenerate_periodic` | `agency2_threeway_activity` | `n_learn>=12 & n_replay>=3 & n_skip>=12 & periodic>=0.35 & live>=0.80` | `L=18.2,R=9.3,S=32.4,per=0.551,live=0.992` | PASS |
| `wad4_live_lang_expressive_utterance_diversity` | `lang_non_triviality` | `min_seed_distinct_utterances >= 16` | `min=56,mean=61.2` | PASS |
| `wad4_leaky_core_works_attached_and_collapses_detached` | `negative_control_validity` | `leaky_attached>=0.70 & 0.30<=leaky_detached<=0.60` | `att=0.867,det=0.508` | PASS |
| `wad_lohe_oscillator_physical_concentration` | `oscillator_convergence` | `mean winner_mass >= 0.80 across WAD-1/2/3` | `min_mass=0.8329 (w1=0.874,w2p=0.833,w2g=0.985,w3=0.848)` | PASS |

## 5. Deterministic Unit, Algebraic, Architectural & Custody Checks (Strictly Separate)

| Unit Check | Category | Rule | Observed | Status |
|---|---|---|---|---|
| `zero_bare_asserts_all_executed_files` | `hygiene` | `== 0` | `0` | PASS |
| `zero_forbidden_linalg_sort_argmax_in_d448_body` | `body_purity` | `ast==0 & txt_argmax==0` | `ast=0,txt_argmax=0` | PASS |
| `pure_physics_ast_clean_all_executed_files` | `hygiene` | `== True` | `True` | PASS |
| `live_sys_setprofile_zero_banned_on_full_seed` | `runtime_purity` | `full_seed & 0 banned/pickle` | `full=True,mod=0,pk=0,b=0` | PASS |
| `seed_disjointness_clean` | `custody` | `dev vs fresh vs d400..d447 == 0` | `True` | PASS |
| `py_vs_pyo_bit_exact` | `determinism` | `python3 == python3 -O == pooled` | `True` | PASS |
| `dp_wilcoxon_unit_check_verified` | `numerical_identity` | `== True` | `True` | PASS |
| `strict_equal_unit_norm_all_observations` | `norm_invariant` | `max | ||x|| - 1 | < 1e-12` | `2.22e-16` | PASS |
| `rk4_lohe_sphere_conservation_and_analytic_parity` | `analytic_identity` | `err<1e-8 & norm<1e-8 & dissip` | `e2=2.15e-11,e3=3.33e-11,run_norm=1.06e-09` | PASS |
| `s3_nonabelian_vs_abelian_so12_group_axioms` | `algebraic_identity` | `noncomm>2 & orth/det/comm<1e-12 & nonid>2` | `nc=4.90,orth=0.0e+00,det=0.0e+00,ab_c=0.0e+00,nonid=4.90` | PASS |
| `wad3_hard_energy_and_archive_budget_invariant` | `budget_invariant` | `E<=E_max & slots<=M_max` | `E=24.00/24.00,slots=20/20` | PASS |
| `wad4_attached_vs_detached_exact_zero_invariance` | `architectural_invariant` | `core==0 & act==0 & viab==0 & CoreSys sig` | `core=0.0e+00,act=0.0e+00,viab=0.0e+00,sig=True` | PASS |
| `wad4_lang_poe_grounding_and_4phase_grammar_check` | `grounding_invariant` | `ungrounded==0.0 & 100% 4-phase & Z<1` | `ungr=0.0e+00,gram=True,poeZ<1=True` | PASS |
| `selection_sha256_recomputed_and_lock_custody` | `custody` | `sha256 match & lock verified` | `948afce697b1` | PASS |

## 6. Honest Scope & Caveats
- **`WAD-1` / `WAD-4` Finite Group Scope:** The closed-loop consequence world uses the order-6 non-Abelian symmetric group `S_3` with partial 2-to-1 coset observations (`g(0) in {0,1,2}`) and exact unit-norm noisy embeddings on `S^{15}`. Continuous Lie-group world transitions (`SO(3)` / `SE(3)`) are outside Stage S12 scope.
- **`WAD-2` Oscillator Realization Scope:** The `twoOscAmpQuat` `loheRHS` ODE dynamically realizes the expected-utility Speak/Wait phase boundary of Wave 22 Thm 4 `(b1)` from the smooth log-Herfindahl concentration `s(a_0) = -0.5 log(1 - H(a_0) + 1e-4)` of the settled 8-oscillator perception state via a dev-fitted monotone calibration curve; no claim is made that `twoOscAmpQuat` beats an oracle Bayes threshold with identical calibration.
- **`WAD-3` Local Coherence Scope:** Incoherent distractors are distinguished from novel concepts via a strictly local 2-sample burst coherence `<x_t^(1), x_t^(2)>` (exact unit norm, zero oracle tags). Single-sample outlier rejection without temporal correlation is outside scope.
- **`WAD-4` Invariance Classification:** Exact `0.000000e+00` `LiveMind_Attached == LiveMind_Detached` equality is an architectural consequence of `CoreSys` taking zero `LangState`/`Utterance` inputs (`ACTUATOR-ROUTE-V1`) and is explicitly classified under `unit_checks` rather than `empirical_gates`.
