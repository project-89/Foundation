# Stage S11-v3 (`d452_opus_proof_thought_n2_archive_language`) — Pre-Registered Experimental Protocol

## 1. Theoretical Anchor & Complete Remediation of `d451` Dual-Family R1 Findings
Directly realizes Wave 24 Lean 4 Rung-0 laws (`Foundation/Rung0_Substrate/PathHazardThoughtTransitiveConsolidationAndPolarityLaws.lean`, merged on `Foundation/main @ 25e4b257c`, Unanimous Dual-Family R2 APPROVE `0B/0S/0m`, DESIGN `11.436`), curing **every single finding** from the `d451` Dual-Family R1 audits (`Claude Opus 5.5 xhigh REJECT 2B/5M/7m` + `Neon xhigh MAJOR_REVISIONS 1B/3M/4m`):

- **`W24-1` (`THOUGHT` #14 — Variable-Length Jittered Path-Hazard Rollout & Autonomous Resonance Gate):**
  - Random variable-length episodes (`L_ep in {7, 8, 9, 10, 11, 12, 13}`) on exact unit-norm streams (`||h_t|| == 1.0, ||x_t|| == 1.0`) with random pre-cue and post-rollout distractor dwell.
  - Autonomous continuous-time quintic bistable Stuart-Landau `ResonantOnsetGate` gating simultaneous dual-branch inner rollout registers `(h_outer, x_in_0, x_in_1)` — ZERO clocks, ZERO oracle boundary flags, ZERO manual per-branch resets.
  - Fair dev-tuned comparators: `FixedTickCounter_DevTuned` (`k in 2..15`), `AbelianCommuting_Thought_DevTuned` (own dev-tuned `tau_haz`), `SinglePath_Myopic_DevTuned`, `ShuffledContext_Roll_Null`, and `AlwaysOpen_Gate_Ablation` (overwrites `h_outer` ONLY, leaving `x_in` trajectories intact).
  - Per-template accuracies (`k=1`, empirical non-commuting `AD/CB`, commutator-blind `E/F`) and BOTH true-operator & learned-operator endpoint discrepancies logged; `StatelessEndpoint_MatrixPower_Diagnostic` segregated from empirical gates.
- **`W24-2` (`N2` #10 — Continuous Off-Lattice `SO(48)` Steering & Certified RK4-Stable `StrictMinPotential`):**
  - 4-hop (`2+2`) continuous off-lattice `SO(48)` `so(3)^16` Lie-algebra steering with unseen continuous step amplitudes (`[-1.45, -0.35] U [0.35, 1.45]`) learned via pure-physics Cayley-tangent Newton-Schulz ridge (`w2_omega_reg`, genuine physical bias-variance trade-off) + closed-form Rodrigues `atan2` IK + certified RK4-stable `StrictMinPotentialS1x3` (`dt = 0.20, steps = 20`, `max_i |R(-lambda_i * dt)| = 0.6704 < 0.85`, `500/500` random perturbations contracting to `< 1e-3`).
  - Both **`ExactD4_Plus_StrictMin`** and **`SymbolicTable16_Plus_StrictMin`** sit directly in the max-comparator set with the EXACT SAME certified RK4 `StrictMinPotential`, alongside `AbelianCommutingWire_AltProcrustes` (with full continuous angle optimization over its commuting Cartan torus), `PotentialAblated_NoRelax_Null`, and `SaddlePotential_Null`.
- **`W24-3` (`ARCHIVE` #12 — Causally Necessary In-Loop Haar `SO(48)` `FoldCoreArchive` Under Day-1.5 Overwriting):**
  - Day 1 (`A -> B`) -> **Day 1.5 overwriting/interference** inside `V_A -> V_B` -> Day 2 (`B -> C`) -> `C3` homeostatic sleep consolidation.
  - Live in-loop Haar `SO(48)` `FoldCoreArchive` fold + SHA-256 verify + rotated Procrustes import + sleep-time Procrustes unfold (`||Q_haar - I||_F > 8.0`, `< 1e-11` equivariance error on ALL seeds).
  - Both dev-tuned archive-free offline comparators (**`ArchiveFree_SelfComp_W_Plus_EtaW2_DevTuned`** and **`ArchiveFree_BackwardRecall_Sleep_DevTuned`**, swept across `[0.10..4.00]`) sit directly in the max-comparator set alongside `AwakeEndOfDayOrth`, `OnlineRLS_Causal`, `Sleep_NoReplay_Ablation`, and `Sleep_ShuffledArchive_Null`.
  - Exact real `sum(arr.nbytes)` accounting reported separately for runtime `W` (`18,432 B`, identical all 7 arms), persistent archive vault, and transient sleep workspace buffers.
- **`W24-4` (`LANGUAGE` #16 — 75-Token 3-Register Non-One-Hot PoE + Causally Necessary 5-Phase DFA + Corpus LM + Live `W_sleep`):**
  - 75-token, 3-register (formal/technical/colloquial) micro-language with **non-one-hot `|support| == 3`** at every slot of every 5-token utterance (`[ans, ent, rel, obj, atag]` and `[wh, aux, ent, rel, qtag]`).
  - Corpus-derived bigram base LM `p_base(w | ctx_reg, prev_tok)` trained strictly from `5,000` generated corpus sentences (ZERO hand-set comparator logits).
  - Position-agnostic `ground_mask_global` (`15` active tokens) intersected step-by-step with 5-phase Answer/Interrogative DFAs; subject-auxiliary inversion in the corpus creates an unbreakable cyclic inequality against any constant position-blind bias.
  - Un-handicapped comparators: free 5-parameter position-blind bias (`Ablate_UnconstrainedNo4Phase_Only`), `Ablate_SentenceGate_1024x` (plus full `{16, 64, 256, 1024}` compute curve), `Sense_Plus_Memory_TemplateFiller`, `Ablate_EuclideanSense_Only`, `Ablate_PolarityBlind_Only`, and `MaskedRandomLM_Null` (live `mem_hit`, ZERO `is_known` leak).
  - Zero ground-truth leaks (`r_hat` inferred from noisy `q_rel`, non-orthogonal missing-fact vectors with dev-tuned threshold, independent `ExternalWorldOracle` parser with zero shared DFA helpers).
  - Live cross-organ coupling tested via `Diagnostic_ArchiveFreeW2Swap` (proving `W24-4` depends on `W24-3`'s `FoldCoreArchive`, NOT just `W + eta W^2`) and mandatory unit checks certifying `>= 0.25` drop under `N(0, 25)` `p_base` noise AND `>= 0.25` drop under DFA removal.

## 2. Seed Partition, Custody & Two-Commit Lock Discipline
- **Dev Pilot / Tuning Seeds (`n = 5`):** `45201..45205` ONLY.
- **Fresh Confirmatory Seeds (`n = 20`):** `45211..45230` (strictly disjoint from dev seeds, all 52 prior stages `d400..d451`, and all repo `experiments/` JSON/PY files).
- **Commit 1 (Pre-Fresh Lock):** Freezes all code, test, protocol, external read-only `FoldCoreArchive`, and dev artifacts in `PREREG_LOCK.json` (`fresh_files_present_at_lock == []`, `0` `__pycache__`).
- **Commit 2 (Fresh Confirmatory Run):** Verifies `PREREG_LOCK.json` untouched before and after running `n = 20` fresh seeds (`45211..45230`, `--workers 2`) and dual-seed bit-exact `python3 == python3 -O` parity on BOTH `45211` AND `45230`.

## 3. Confirmatory Primary (`m = 4`, Holm `alpha = 0.05`) & Independent-Split Secondary (`m = 4`, BH-FDR `q = 0.05`) Families
- **Primaries:** `W24_1_PathHazardThought_vs_MaxComparator`, `W24_2_ContinuousPhaseN2_vs_MaxComparator`, `W24_3_TransitiveSleepArchive_vs_MaxComparator`, `W24_4_IntegratedLangWorld_vs_MaxComparator`.
- **Independent-Split Secondaries (all evaluated on disjoint held-out splits, identical full `4x4` `max |r| < 0.80` rule on dev & fresh):**
  1. `S1_W24_1_ResonantGate_vs_FixedTickCounter_Indep`
  2. `S2_W24_2_StrictMin_vs_NoRelax_Indep`
  3. `S3_W24_3_SleepArchive_vs_ArchiveFreeW2_Indep`
  4. `S4_W24_4_FullMind_vs_ArchiveFreeW2Swap_Indep`
