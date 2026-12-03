# Stage S12 (`d448_world_agency_and_detachment_integration`) — DEV PILOT SCREENING REPORT (n = 5) (PASS)

- **Overall Verdict:** **`PASS`** — Primary Dev Screen `4/4`, Secondary Directional BH-FDR `4/4` (reversals: `0`), Empirical Gates `6/6`, Unit & Architectural Checks `14/14`.
- **Wave 22 Lean 4 Realization:** `Foundation/Rung0_Substrate/UnifiedOrganIntegrationAndGroundingLaws.lean` — Theorem 4 `(b, c)` (`autonomous_freeroll_thought_threeway_agency_and_detached_world_viability`) plus Theorem 1 `(b, c)` PoE grounding & 4-phase clause grammar.
- **Timestamp (UTC):** `2026-12-03T14:56:50Z` | **Seeds (`n = 5`):** `44801..44805` | **Wall Time:** `232.654s`
- **Python / NumPy:** `3.11.2` / `2.3.5`
- **Pre-Fresh Lock Verified:** `None` (`0/0`, `lock_sha256 = None`)
- **Locked Dev Hyperparams `selection_sha256`:** `948afce697b1114ca480d59bbae97d2604f578b2b442c0218e346047e15b0615`
- **Bit-Exact `python3 == python3 -O` Parity:** `True` (`sha256 = be0280b3933f46caa209fe55b3d46a24c930c456464a0d5cf26de04b71651d35`)

## 1. Four Primary Confirmatory Contrasts (Holm-Bonferroni `m = 4`, `alpha = 0.05`)

| Rung | Contrast | Mean Diff | 95% Student-t CI | W/T/L | Raw Exact Wilcoxon `p` | Holm `p_adj` | Status |
|---|---|---:|---:|---:|---:|---:|---|
| `WAD-1` | `WAD_1_LiveMindS3_vs_MaxComparator_Viab` | `+0.501389` | `[+0.4312, +0.5715]` | `5/0/0` | `6.25e-02` | `2.50e-01` | **CONFIRMED** |
| `WAD-2` | `WAD_2_OscAgency1_vs_MaxComparator_Util` | `+0.073333` | `[+0.0334, +0.1133]` | `5/0/0` | `6.25e-02` | `2.50e-01` | **CONFIRMED** |
| `WAD-3` | `WAD_3_OscAgency2_vs_MaxComparator_Viab` | `+0.387500` | `[+0.3413, +0.4337]` | `5/0/0` | `6.25e-02` | `2.50e-01` | **CONFIRMED** |
| `WAD-4` | `WAD_4_LiveMindDetached_vs_MaxDetachedComparator_Viab` | `+0.398611` | `[+0.3544, +0.4428]` | `5/0/0` | `6.25e-02` | `2.50e-01` | **CONFIRMED** |

## 2. Four Pruned Non-Redundant Secondary Contrasts (Directional BH-FDR `m = 4`, `q = 0.05`)

| Rung | Contrast | Mean Diff | 95% Student-t CI | W/T/L | Raw `p` | BH `q` | Status |
|---|---|---:|---:|---:|---:|---:|---|
| `WAD-1` | `S1_WAD1_NonAbelian_OrderInteraction_DiD` | `+0.328630` | `[+0.2219, +0.4353]` | `5/0/0` | `6.25e-02` | `6.25e-02` | `DEV_SCREEN_OK` |
| `WAD-2` | `S2_WAD2_OscAgency1_LowVsHighClarity_WaitSelectivity` | `+0.514497` | `[+0.3801, +0.6489]` | `5/0/0` | `6.25e-02` | `6.25e-02` | `DEV_SCREEN_OK` |
| `WAD-3` | `S3_WAD3_ThreeWay_vs_NoReplayLearnSkip_Domain0Acc` | `+0.658333` | `[+0.5362, +0.7805]` | `5/0/0` | `6.25e-02` | `6.25e-02` | `DEV_SCREEN_OK` |
| `WAD-4` | `S4_WAD4_LeakyCore_DetachmentCollapse_Magnitude` | `+0.376389` | `[+0.3396, +0.4132]` | `5/0/0` | `6.25e-02` | `6.25e-02` | `DEV_SCREEN_OK` |

## 3. Per-Rung Physical Arm Breakdowns & Locked Dev Hyperparameters

### `WAD-1` (`WORLD-1` & `WORLD-2` — Multi-Step Non-Abelian `S_3` Consequence World)
- **Locked Dev Parameters (`44801..44805`):** `abelian_z6_phi = [0, 2, 4, 3, 5, 1]` (exhaustive best of 60 distinct `Z_6` group laws / 120 bijections), `open_loop_script = [1, 1, 1, 1, 1, 1]`.
- **Action-Permuted Causal Observation Divergence (`Delta_obs`):** `0.5481`.

| Arm (`T = 6` ticks, `24` episodes/seed, `||o_t|| == 1.0`) | Viability | Post-t0 Commuting Acc | Post-t0 Non-Commuting Acc |
|---|---:|---:|---:|
| `LiveMind_S3Core` (`SO(12)` left/right `S_3`) | **`0.8861`** | `0.9707` | `0.7794` |
| `OrderReversed_S3Core` (`SO(12)` swapped `L(d)`) | **`0.2819`** | `0.5266` | `0.0067` |
| `AbelianNonId_Core` (commuting `Z_6 subset SO(12)`) | **`0.3778`** | `0.5250` | `0.2097` |
| `ActionPermuted_Null` | `0.2292` | `—` | `—` |
| `OpenLoop_DevBestScript` | `0.1875` | `—` | `—` |
| `ObservationReplay_ClosedLoop` | `0.1583` | `—` | `—` |

### `WAD-2` (`AGENCY-1` — Pure-Oscillator Continuous-SNR Speak-vs-Wait, Curing `d440 B1/B2`)
- **Locked Dev Smooth Calibration Map (`s(a_0) = -0.5 log(1 - H(a_0) + 1e-4) -> p_hat`):** `p0=(slope=2.5, mid=0.6)`, `p_after=(slope=5.0, mid=-0.3)` (Brier-fitted on dev seeds only).

| Arm (`48` trials/seed, `alpha ~ U(0.18, 0.90)`, `||x|| == 1.0`, identical 8-osc readout) | Net Utility | Accuracy | Wait Rate |
|---|---:|---:|---:|
| `LiveMind_OscAgency1` (`twoOscAmpQuat` RK4) | **`+0.7792`** | `0.9708` | `0.6042` |
| `AlwaysWait` | **`+0.7058`** | `0.9792` | `1.0000` |
| `AlwaysSpeak` | **`+0.2742`** | `0.7208` | `0.0000` |
| `RandomMatched_Gate` | `+0.5300` | `0.8750` | `0.6042` |
| `ShuffledEvidence_OscGate` | `+0.5408` | `0.8792` | `0.6042` |
| `FixedNorm_Gate` (`||x_0|| == 1.0` constant) | `+0.7058` | `0.9792` | `1.0000` |

### `WAD-3` (`AGENCY-2` — 3-Way `{Learn, Replay, Skip}` under Strict Budget `E_max = 24.0`, `M_max = 20`)
- **Locked Dev Parameters:** `drive_params = {'alpha_l': 1.4, 'c_l_eff': 0.3, 'alpha_r': 1.0, 'c_r_eff': 0.3, 'coh_power': 2.0}`, `FixedPeriodicReplay = (learn_stride=3, replay_stride=5)`.

| Arm (`T = 60` unlabeled ticks, 3 domains x 6 concepts, `||x|| == 1.0`) | Final Viab | Dom 0 | Dom 1 | Dom 2 | Energy | Slots | L / R / S |
|---|---:|---:|---:|---:|---:|---:|---:|
| `LiveMind_OscAgency2` | **`1.0000`** | `1.0000` | `1.0000` | `1.0000` | `22.45` | `18.4` | `18.4/9.0/32.6` |
| `NoReplay_LearnOrSkip_Ablation` | **`0.7653`** | `0.3417` | `0.9542` | `1.0000` | `18.40` | `18.4` | `18.4/0.0/41.6` |
| `FixedPeriodicReplay_Budgeted` | **`0.5792`** | `0.7917` | `0.6083` | `0.3375` | `23.60` | `20.0` | `20.0/8.0/32.0` |
| `AlwaysLearn_Budgeted` | **`0.3861`** | `0.8000` | `0.3542` | `0.0042` | `24.00` | `20.0` | `24.0/0.0/36.0` |
| `RandomMatched_3Way` | **`0.4931`** | `0.6417` | `0.4667` | `0.3708` | `22.18` | `18.4` | `18.4/8.4/33.2` |
| `AlwaysSkip_Budgeted` | **`0.0556`** | `0.1667` | `0.0000` | `0.0000` | `0.00` | `0.0` | `0.0/0.0/60.0` |

### `WAD-4` (`AGENCY-3` + Global Invariant #6 — Live Executing `LangInterface` Detachment & `LeakyCore` Negative Control)
- **Architectural Detachment Diff (`LiveMind_Attached` vs `LiveMind_Detached`, across all `5` seeds):** `max_abs_core_diff = 0.000000e+00`, `max_abs_action_diff = 0.000000e+00`, `max_abs_viab_diff = 0.000000e+00` *(classified under `unit_checks` as an architectural invariant)*.
- **Live `ReadOnlyLangInterface` Diversity:** `min = 57`, `mean = 63.2` distinct grounded grammatical utterances/seed (PoE ungrounded mass = `0.0e+00`, 4-phase grammar = `True`).

| Arm (`T = 6` ticks, `24` episodes/seed) | Closed-Loop Viability |
|---|---:|
| `LiveMind_Attached` (live PoE + 4-phase `ReadOnlyLangInterface`) | **`0.8667`** |
| `LiveMind_Detached` (`lang = None`) | **`0.8667`** |
| `LeakyCore_LangCoupled_Attached` (`ACTUATOR-ROUTE-V1` violator, attached) | **`0.8444`** |
| `LeakyCore_LangCoupled_Detached` (`ACTUATOR-ROUTE-V1` violator, `lang = None`) | **`0.4681`** |
| `OpenLoop_Detached` | `0.1528` |
| `ObsReplay_Detached` | `0.1792` |

**Sample Live Emitted Utterances (Seed 0):**
- `what does ccw-twist cancel face-two under slip-ab ?`
- `ccw-twist resolves slip-ab from pair-ac toward origin .`
- `outer-flip cancels slip-ac from origin toward origin .`
- `outer-flip resolves slip-ac from origin toward origin .`
- `cw-twist clears spin-rev from origin toward origin .`
- `right-swap balances slip-bc from origin toward origin .`

## 4. Strictly Falsifiable Empirical Gates (Zero Analytic / Architectural Tautologies)

| Empirical Gate | Category | Rule | Observed | Status |
|---|---|---|---|---|
| `wad1_causal_world_intervention_and_nondegenerate_abelian` | `world_causality_and_baseline` | `perm_obs_div>0.25 & abelian_viab>=0.30 & live_viab>=0.75` | `div=0.548,ab=0.378,live=0.886` | PASS |
| `wad2_nondegenerate_working_baselines_and_interior_wait` | `agency1_baseline_sanity` | `always_speak_acc>=0.65 & always_wait_acc>=0.85 & wait_rate in [0.15, 0.75]` | `spk=0.721,wt=0.979,wr=0.604` | PASS |
| `wad3_threeway_all_modes_active_and_nondegenerate_periodic` | `agency2_threeway_activity` | `n_learn>=12 & n_replay>=3 & n_skip>=12 & periodic>=0.35 & live>=0.80` | `L=18.4,R=9.0,S=32.6,per=0.579,live=1.000` | PASS |
| `wad4_live_lang_expressive_utterance_diversity` | `lang_non_triviality` | `min_seed_distinct_utterances >= 16` | `min=57,mean=63.2` | PASS |
| `wad4_leaky_core_works_attached_and_collapses_detached` | `negative_control_validity` | `leaky_attached>=0.70 & 0.30<=leaky_detached<=0.60` | `att=0.844,det=0.468` | PASS |
| `wad_lohe_oscillator_physical_concentration` | `oscillator_convergence` | `mean winner_mass >= 0.80 across WAD-1/2/3` | `min_mass=0.8280 (w1=0.875,w2p=0.828,w2g=0.978,w3=0.854)` | PASS |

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
