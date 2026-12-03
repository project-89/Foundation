# Stage S12 (`d448_world_agency_and_detachment_integration`) — Pre-Registered Experimental Protocol

## 1. Theoretical Anchor
Directly realizes **Wave 22 Theorem 4 `(b, c)`** (`Foundation/Rung0_Substrate/UnifiedOrganIntegrationAndGroundingLaws.lean`, `autonomous_freeroll_thought_threeway_agency_and_detached_world_viability`) together with **Wave 22 Theorem 1 `(b, c)`** (per-token PoE grounding veto and 4-phase clause grammar), integrating:
- **`WORLD` (#1)** — Multi-step non-Abelian `S_3` closed-loop consequence world (`WAD-1`)
- **`AGENCY` (#15)** — Pure-oscillator continuous-SNR `AGENCY-1` Speak-vs-Wait (`WAD-2`) and bounded-budget 3-way `{Learn, Replay, Skip}` `AGENCY-2` (`WAD-3`)
- **Global Invariant #6 (`ACTUATOR-ROUTE-V1`)** — Live executing read-only `LangInterface` detachment invariance contrasted against a genuine working `LeakyCore_LangCoupled` negative control (`WAD-4`)

## 2. Seed Partition, Custody & Two-Commit Lock Discipline
- **Dev Pilot / Tuning Seeds (`n = 5`):** `44801..44805` ONLY.
- **Fresh Confirmatory Seeds (`n = 20`):** `44811..44830` (strictly disjoint from dev seeds and all prior stages `d400..d447`).
- **Commit 1 (Pre-Fresh Lock):** Freezes all code, protocol, test, and dev-selected hyperparameter files in `PREREG_LOCK.json` (`fresh_files_present_at_lock == []`, verified `100% ALL MATCH`).
- **Commit 2 (Fresh Confirmatory Run):** Verifies `PREREG_LOCK.json` untouched (`100% ALL MATCH`) before AND after running `n = 20` fresh seeds (`44811..44830`) and `python3 == python3 -O` bit-exact parity on seed `44811`.
- **Pure-Physics Body Purity (`d448_body.py`):** Python stdlib + NumPy only; zero `scipy`, ML/autograd, `pickle`, bare `assert`s, matrix factorizations (`svd`/`eigh`/`eig`/`qr`/`det`/etc.), discrete sorting/ranking, or discrete maximum-index selection; zero `if arm`/`if regime` shortcuts.

## 3. Confirmatory Primary Family (`m = 4`, Holm-Bonferroni `alpha = 0.05`, Exact `2^20` DP Paired Wilcoxon)
1. **`WAD-1` (`WAD_1_LiveMindS3_vs_MaxComparator_Viab`):**
   - Multi-step `S_3` world (`T = 6` ticks/episode, `24` episodes/seed, $g_{t+1} = a_t g_t d_t$, goal $g_{t+1} = e$, strict unit-norm partial-coset observation `‖o_t‖ == 1.0` on $S^{15}$).
   - Paired difference: `viab(LiveMind_S3Core) - max(OpenLoop_DevBestScript, ObservationReplay_ClosedLoop, ActionPermuted_Null, AbelianNonId_Core, OrderReversed_S3Core)`.
   - `AbelianNonId_Core` uses a real non-identity commuting $\mathbb{Z}_6 \subset SO(12)$ group wire with its bijection exhaustively dev-selected over all 120 bijections on `44801..44805`. `OrderReversed_S3Core` uses the exact same `SO(12)` operators with reversed multiplication order `L(d)` instead of `R(d)`.
2. **`WAD-2` (`WAD_2_OscAgency1_vs_MaxComparator_Util`):**
   - Continuous-SNR `K = 8` classification on $S^{31}$ (`48` trials/seed, $\alpha_i \sim U(0.18, 0.90)$, exact `‖x_0‖ == ‖x_1‖ == 1.0`, rewards $R = +1.0, L = -1.6, c_{\text{wait}} = 0.24$).
   - Pure-oscillator smooth log-Herfindahl concentration $s(a_0) = -\frac{1}{2}\log(1 - H(a_0) + 10^{-4})$ (where $H(a_0) = \sum_k a_{0,k}^4$) from 8-oscillator hollow `loheRHS` RK4 -> dev-fitted smooth monotone Brier calibration -> `twoOscAmpQuat` RK4 on $S^1 \subset S^3$.
   - Paired difference: `util(LiveMind_OscAgency1) - max(AlwaysSpeak, AlwaysWait, RandomMatched_Gate, ShuffledEvidence_OscGate)` (all sharing the exact same working 8-oscillator readout!).
3. **`WAD-3` (`WAD_3_OscAgency2_vs_MaxComparator_Viab`):**
   - `T = 60` unlabeled ticks across 3 domains (`18` orthonormal concepts in $\mathbb{R}^{32}$), strict unit norm `‖x‖ == 1.0`, strict hard energy budget $E_{\max} = 24.0$ ($c_L = 1.0, c_R = 0.45$) and FIFO archive cap $M_{\max} = 20$.
   - Purely local physical observables `(coh, nov, drift)` feed `threeOscAmpQuat` `loheRHS` RK4 on $S^2 \subset S^3$ (`{Learn, Replay, Skip}`).
   - Paired difference: `viab_final(LiveMind_OscAgency2) - max(AlwaysLearn_Budgeted, FixedPeriodicReplay_Budgeted, AlwaysSkip_Budgeted, RandomMatched_3Way)`.
4. **`WAD-4` (`WAD_4_LiveMindDetached_vs_MaxDetachedComparator_Viab`):**
   - Multi-step `S_3` consequence episodes (`T = 6` ticks, `24` episodes/seed) running live executing read-only PoE + 4-phase `ReadOnlyLangInterface` vs stripped `lang = None`, contrasted against working language-as-state-space `LeakyCore_LangCoupled` (`ACTUATOR-ROUTE-V1` negative control) + `OpenLoop_Detached` + `ObsReplay_Detached`.
   - Paired difference: `viab(LiveMind_Detached) - max(LeakyCore_LangCoupled_Detached, OpenLoop_Detached, ObsReplay_Detached)`.

## 4. Pruned Non-Redundant Secondary Family (`m = 4`, Directional BH-FDR `q = 0.05`)
- `S1_WAD1_NonAbelian_OrderInteraction_DiD`: 2x2 non-Abelian order interaction `(acc_noncomm(Live) - acc_noncomm(OrderRev)) - (acc_comm(Live) - acc_comm(OrderRev))` on post-$t_0$ ticks.
- `S2_WAD2_OscAgency1_LowVsHighClarity_WaitSelectivity`: `wait_rate(alpha < 0.54) - wait_rate(alpha >= 0.54)`.
- `S3_WAD3_ThreeWay_vs_NoReplayLearnSkip_Domain0Acc`: `domain0_acc(LiveMind_OscAgency2) - domain0_acc(NoReplay_LearnOrSkip_Ablation)`.
- `S4_WAD4_LeakyCore_DetachmentCollapse_Magnitude`: `viab(LeakyCore_LangCoupled_Attached) - viab(LeakyCore_LangCoupled_Detached)`.

## 5. Strict Separation of `empirical_gates` vs `unit_checks`
- **Strictly Falsifiable `empirical_gates` (6):**
  1. `wad1_causal_world_intervention_and_nondegenerate_abelian` (`perm_obs_div > 0.25 & abelian_viab >= 0.30 & live_viab >= 0.75`)
  2. `wad2_nondegenerate_working_baselines_and_interior_wait` (`always_speak_acc >= 0.65 & always_wait_acc >= 0.85 & wait_rate in [0.15, 0.75]`)
  3. `wad3_threeway_all_modes_active_and_nondegenerate_periodic` (`n_learn >= 12 & n_replay >= 3 & n_skip >= 12 & periodic >= 0.35 & live >= 0.80`)
  4. `wad4_live_lang_expressive_utterance_diversity` (`min_seed_distinct_utterances >= 16`)
  5. `wad4_leaky_core_works_attached_and_collapses_detached` (`leaky_attached >= 0.70 & 0.30 <= leaky_detached <= 0.60`)
  6. `wad_lohe_oscillator_physical_concentration` (`mean winner_mass >= 0.80 across WAD-1/2/3`)
- **Deterministic `unit_checks` (14):** Zero bare asserts, zero forbidden AST/`argmax` text in `d448_body.py`, AST purity, full-seed `sys.setprofile` purity, seed disjointness, `python3 == python3 -O` parity, exact DP Wilcoxon brute-force check, strict unit-norm observations (`< 1e-12`), RK4 sphere conservation & analytic `twoOscAmpQuat`/`threeOscAmpQuat` parity, `S_3` vs `Z_6` `SO(12)` group axioms, `WAD-3` hard `(E_max, M_max)` budget invariant, `WAD-4` exact `0.0` `Attached == Detached` architectural invariance + `CoreSys` signature purity, `WAD-4` per-token PoE ungrounded-zero & 4-phase grammar check, and `selection_sha256`/lock custody.
