# Stage S11-v2 (`d451_wave24_thought_n2_archive_language_integration`) — Pre-Registered Experimental Protocol

## 1. Theoretical Anchor (Wave 24 Lean 4 Rung-0 `.rooted` Laws)
Directly realizes all three kernel-checked `.rooted` theorems of **Wave 24 Lean 4** (`Foundation/Rung0_Substrate/PathHazardThoughtTransitiveConsolidationAndPolarityLaws.lean`), curing every root cause identified by the Dual-Family `d446` reviews (Opus 5.5 `2B/7M/6m`, Neon xhigh `3B/4M/3m`):
- **`W24-1` (`THOUGHT` #14, Wave 24 Thm 1`(a)`):** Intermediate-hazard path-integral rollout in `D_4 subset SO(32)` under an autonomous quintic bistable `PacemakerCycle` (`slCanonFlow`) gate — ZERO planted endpoint difference (`M_0 == M_1`, identical operator multiset `{r, r, f, f}`, `0` hazard at `k = 0` and `k = 4`).
- **`W24-2` (`N2` #10, Wave 24 Thm 1`(b, c)`):** Continuous-phase `StrictMinPotential` multi-hop steering on `(S^1)^3` coupled to `D_4 subset SO(48)` — ZERO discrete `s_cur` state teleportation, plus Joint Symmetric + Skew Alternating-Procrustes commuting `SO(48)` optimization (never zeroing involutive reflections `R_f^2 = I`), `CommutingPowerPair_Null` (`(R_r, R_r^3)`), `PotentialAblated_NoRelax_Null`, `SaddlePotential_Null`, and `SymbolicTable16_Null`.
- **`W24-3` (`ARCHIVE` #12, Wave 24 Thm 2`(a, b)`):** Cross-day transitive sleep consolidation (`A -> B` Day 1 + `B -> C` Day 2 `=>` direct 1-step `A -> C`) in a shared bounded `48x48` synaptic matrix `W` (`18,432 B`) + Haar-`SO(48)`-invariant `ProductBundleFoldCoreArchive` with exact real `sum(arr.nbytes)` accounting, compared against BOTH `AwakeEndOfDayOrth` and causal `OnlineRLS_Causal` (carrying its full `48x48` inverse covariance `P` continuously across both days).
- **`W24-4` (`LANGUAGE` #16, Wave 24 Thm 3`(a, b)`):** Genuinely integrated single-episode end-to-end pipeline directly consuming `W24-3`'s live consolidated `W_sleep` synaptic matrix: `4A` pure-physics Newton-Schulz SPD sense disambiguation `->` live `W_sleep` 1-step recall / knowledge-gap detection `->` `4B` signed `Z_2` quaternion `loheRHS` polarity + 1-pass per-token PoE (known facts) or `4C` 4-phase interrogative question (missing facts) `->` scored strictly by an independent `ExternalWorldOracle(tokens)`!

## 2. Seed Partition, Custody & Two-Commit Lock Discipline
- **Dev Pilot / Tuning Seeds (`n = 5`):** `45101..45105` ONLY.
- **Fresh Confirmatory Seeds (`n = 20`):** `45111..45130` (strictly disjoint from dev seeds and all 51 prior stages `d400..d450` plus repo-wide studies).
- **Commit 1 (Pre-Fresh Lock):** Freezes all code, test, protocol, external read-only `FoldCoreArchive`, and dev artifact files in `PREREG_LOCK.json` (`fresh_files_present_at_lock == []`, `0` `__pycache__`).
- **Commit 2 (Fresh Confirmatory Run):** Verifies `PREREG_LOCK.json` untouched (`100% ALL MATCH`) before and after running `n = 20` fresh seeds (`45111..45130`, `--workers 2`) and bit-exact `python3 == python3 -O` parity on seed `45111`.
- **Body Purity (`d451_body.py`):** Pure Python stdlib + NumPy ONLY; literal `0` `argmax`/`argmin`/`argsort`/`sort`/`sorted`/`linalg` in AST and raw text; `0` `scipy`/ML/`pickle`; `0` bare assertions across all executed files; `0` arm/regime branches across all `ast.If`, `ast.IfExp`, `np.where` nodes; live `sys.setprofile` clean on a full seed.

## 3. Confirmatory Primary Family (`m = 4`, Holm-Bonferroni `alpha = 0.05`, Exact `2^20` DP Paired Wilcoxon)
1. **`W24_1_PathHazardThought_vs_MaxComparator`:** `Pacemaker_PathHazard_FreeRoll - max(StatelessEndpoint_MatrixPower_Null, SinglePath_Myopic_Null, Pacemaker_AlwaysOpen_Ablation, ShuffledContext_Roll_Null, AbelianCommuting_Thought_Null)` on decision accuracy (`96` episodes/seed, tie deadband `1e-9` genuinely invoking `rng_tie`).
2. **`W24_2_ContinuousPhaseN2_vs_MaxComparator`:** `StrictMin_NonAbelian_N2 - max(PotentialAblated_NoRelax_Null, SaddlePotential_Null, AbelianCommutingWire_AltProcrustes, CommutingPowerPair_Null, SymbolicTable16_Null)` on 4-hop continuous-phase goal arrival (`64` episodes/seed).
3. **`W24_3_TransitiveSleepArchive_vs_MaxComparator`:** `Sleep_TransitiveFoldCore_Archive - max(AwakeEndOfDayOrth, OnlineRLS_Causal, Sleep_NoReplay_Ablation, Sleep_ShuffledArchive_Null)` on Joint score `(AB + BC + AC) / 3` at matched 1-step `W @ q` inference latency.
4. **`W24_4_IntegratedLangWorld_vs_MaxComparator`:** `Full_Integrated_Mind - max(Ablate_EuclideanSense_Only, Ablate_PolarityBlind_Only, Ablate_SentenceGate_TunedSamples_Only, Ablate_UnconstrainedNo4Phase_Only, Ablate_BannedMainVerb_Only, MaskedRandomLM_Null)` on `ExternalWorldOracle` end-to-end task success (`64` shared live episodes/seed).

## 4. Pruned Strictly Non-Redundant Secondary Family (`m = 4`, Directional BH-FDR `q = 0.05`, `max |r| < 0.80` vs Primaries)
- **`S1_W24_1_FreeRoll_vs_StatelessEndpoint`:** `Pacemaker_PathHazard_FreeRoll - StatelessEndpoint_MatrixPower_Null` (pure intermediate-hazard path-integral separation).
- **`S2_W24_2_StrictMin_vs_NoRelax_PhaseDrift`:** `StrictMin_NonAbelian_N2 - PotentialAblated_NoRelax_Null` (pure continuous phase-drift stabilization by `StrictMinPotential`).
- **`S3_W24_3_SleepTransitive_vs_MaxAwake_AC_Only`:** `Sleep_TransitiveFoldCore_Archive(AC) - max(AwakeEndOfDayOrth(AC), OnlineRLS_Causal(AC))` on direct 1-step `A -> C` transitive recall alone.
- **`S4_W24_4_FullMind_vs_MaskedRandomLM_ExtWorld`:** `Full_Integrated_Mind - MaskedRandomLM_Null` on external-world answerability (contrasted against `MaskedRandomLM_Null`'s `100%` syntax pass).

## 5. Strict Separation of `empirical_gates` vs `unit_checks`
- **Strictly Falsifiable `empirical_gates` (6):**
  1. `w24_1_path_hazard_thought_empirical_separation` (`main>=0.85 & vsCompMax>=0.18 & myopic>=0.58 & abelian>=0.55`)
  2. `w24_2_continuous_phase_n2_empirical_separation` (`main>=0.80 & vsCompMax>=0.25 & vsNoRelax>=0.30 & altProc>=0.40`)
  3. `w24_3_transitive_sleep_archive_empirical_consolidation` (`sleepJoint>=0.85 & sleepAC>=0.82 & vsCompMax>=0.18 & awakeAB>=0.88 & rlsAB>=0.85`)
  4. `w24_4_integrated_lang_ext_world_empirical_separation` (`full>=0.80 & vsCompMax>=0.14 & sgTuned>=0.52 & no4p>=0.52 & euc>=0.52`)
  5. `w24_4_cross_organ_live_w_sleep_coupling` (`awakeSwapDrop>=0.30 & awakeSwapKnown<=0.15`)
  6. `nonredundant_primary_secondary_low_correlation` (`zero_dups & max_abs_r < 0.80`)
- **Deterministic `unit_checks` (14):** Zero bare asserts, zero forbidden AST/text/arm-regime branches in `d451_body.py`, AST purity (`>= 12` files), live `sys.setprofile` purity on full seed, seed disjointness (`d400..d450` + repo), `python3 == python3 -O` bit-exact parity, `2^9` brute-force DP Wilcoxon identity, Wave 24 Thm 1`(a)` pacemaker/same-endpoint path-hazard witness, Wave 24 Thm 1`(b, c)` involution zero-skew / `StrictMin` Hessian / saddle escape / `AltProcrustes` & `PowerPair` commutators & `SO` `det == +1`, Wave 24 Thm 2 Newton-Schulz & causal awake zero-AC witness, Haar `SO(48)` `FoldCoreArchive` invariance & exact `18,432 B` synaptic parity, Wave 24 Thm 3 `loheRHS` / `Z_2` / `IsSymSPD` / PoE / 4-phase + constructional `MaskedRandomLM` `100%` syntax & `BannedVerb` `0%` missing answerability, `W24-1` genuine `tie_breaks > 0` invocation, and `selection_sha256` / honest strict interiority / lock custody.

## 6. Explicit Honest Scope Disclosures
- **`W24-3` Matched 1-Step Latency & Separated Streams:** Direct 1-step `A -> C` transitive recall (`W @ q_a`) is tested at matched 1-step inference depth (acknowledging that a `2x`-latency runtime multi-hop rollout `W @ (W @ q_a)` could compute `A -> B -> C` online without offline sleep consolidation). The causal awake impossibility holds strictly for separated feed-forward Day-1 `(a -> b)` and Day-2 `(b -> c)` encoding streams without Day-2 backward integrative recall `b + W_1^T b` or Day-1 co-activated `a + b` input vectors carrying cross-block `P` across days.
- **`W24-4` Closed Grounded Micro-Language & Compute Budget:** Evaluates a closed 24-token micro-language coupled live to `W_sleep` from `W24-3`, with `SentenceThresholdGate` tuned up to `64x` sampling compute (`n_samples in [4..64]`) against 1-pass per-token PoE. Open-vocabulary natural language is outside Stage S11-v2 scope.
