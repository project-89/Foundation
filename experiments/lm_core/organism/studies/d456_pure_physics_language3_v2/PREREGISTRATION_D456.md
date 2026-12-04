# Pre-Registration: Stage S16 (`d456_pure_physics_language3_v2`)

**Status:** Cryptographically locked via `PREREG_LOCK.json` **BEFORE first read** of `cache/d456_test_episodes_SEALED.json`.  
**Supersedes:** Frozen R1-rejected/revised `d455_broad_corpus_language3_organism` (preserved untouched for full audit custody).  
**Canonical Organism Spine:** `living-mind v0.0.2-dev` (`UnifiedLivingMindOrganism`, commit `76aaa87`, zero body fork).

## 1. Honest Architectural, Parameter, & Organ-Coupling Disclosures
1. **Language Manifold (`FactoredSpectral_C0`):**
   - Explicitly labeled as a **Factored Low-Rank PMI-SVD + Continuous Fiber Manifold (`0` explicit n-gram count tables, `0` neural networks, `0` SGD)**.
   - Exact live continuous footprint: **`35,397,329` continuous parameters (`135.8 MB` fp32)** — `128D` log-count-weighted ZCA-whitened Directed Coherence Capital (`U_cent`, `W_cent`), `192D` Signed Strict-Lag-1/2 Spectral Syntax Chart (`U_syn`, `W_syn`, `B_lag2`), and `256` compact rank-`32` factored per-pivot trigram operators (`5.6×` smaller than `d455`'s `762 MB` and `3.5×` smaller than GPT-2 Small's `124M` parameters).
   - Verified zero explicit MKN-4 count-table access via `PoisonMKN4` trap (`G2`).
2. **Readout & Offline Axis Disclosures:**
   - Final token emission over the continuous `50,257`-token physical energy field uses disclosed deterministic greedy `np.argmax` inside `d456_voice.py` (all physical dynamical methods inside `living_mind/` contain zero `argmax`, enforced by function-scoped AST check `ci/check_ast_invariants.py`).
   - Offline polarity hyperplanes (`w_pol`, `w_corr_prev`, `w_corr_curr`, `640D` `$O(128) \times O(192)`-covariant via damped convex Newton) and Gram–Schmidt clause-role axes (`u_junc`, `v_pred_orth`) are fit strictly once on `train_org` embeddings from disclosed English operator seeds and frozen as continuous vectors (zero runtime word-list checks; held-out unseen negation generalization ranks logged in `d456_spectral_manifold_meta.json`).
3. **Organ Coupling Scope & Prose Realism:**
   - Causally active in every language loop: `BODY (C0)`, `WIRE (R_tok, slot_phi_fast, psi_wire, psi_disc)`, `LEARNING (radial-O(D) W_ep, U_oja)`, `HOMEOSTAT (T_hom -> C0 gain, h_bar_hom)`, `THOUGHT (counterfactual rollout + entity grounding)`, `SELF (SO(12)_self -> g_speak)`, `ARCHIVE (FoldCoreArchive v0.2.2 + complete-linkage C3 sleep)`.
   - Verified in simultaneous cross-organ non-interference (`behavioral_gates.py`): `N2 (n2_so3)`, `TEMPORAL (temp_onset_trace)`, `WORLD (world_state, 0.0 detachment invariance)`.
   - **Prose realism caveat:** `FactoredSpectral_C0` targets **grounded, phase-ordered, non-looping continuous synthesis** from `128D` concept-phase vectors (zero stored UTF-8 strings), NOT fluent literary prose. `Human_Reference` NLL and disclosed R3/O(D)-violating raw-string `Verbatim_kNN_Recite` are reported beside every arm.

## 2. Corpus & Zero-Leakage Protocol (`4` External Public Corpora ONLY)
- Domains: `wt103_encyclopedia` (`WT-103 data/0` ONLY; `data/2` NEVER touched), `ptb_wsj_news` (Penn Treebank WSJ), `brown_science_learned` (Brown Corpus academic/learned/essay genres), `gutenberg_fiction` (Project Gutenberg modern prose novels + Brown fiction genres). **Zero project-internal repository files.**
- Deduplicated by normalized content SHA-256 and filtered by a global cross-split **8-gram shingle gate**, guaranteeing **`0` overlapping doc keys AND `0` 8-gram overlap** across all 6 split pairs in all 4 domains (`d456_corpus_manifest.json`).
- Independent external fluency evaluator (`d456_ext_fluency_mkn4.npz`, `6.24M` tokens) is fit strictly on `ext_fluency_ref` (disjoint from `train_org`, `val_dev`, `test_sealed`) and calibrated against `Human_Reference` continuation NLLs.

## 3. Confirmatory Design (`n = 20` Fresh Sealed Seeds `45611..45630`)
- All calibration thresholds (`VAL_TUNED_1D_THETA = 0.44`, `VAL_TUNED_2D_PEAK = 0.40`, `VAL_TUNED_2D_MARGIN = 0.14`, `VAL_TUNED_THRESH_KNN = 0.42`, `VAL_TUNED_ONLINEDEDUP_THRESH = 0.72`, `g_speak >= 0.25`) fixed strictly on `val_dev` prior to lock.
- Statistical inference: Exact `2^20` DP two-sided Wilcoxon signed-rank test, Holm–Bonferroni across the `6` primary contrasts (`α = 0.05`), BH-FDR across the `6` secondary contrasts.

### Primary Confirmatory Contrasts (`L3-1`..`L3-6`, Holm–Bonferroni)
1. **`L3-1` (Ordered Propositional Grounding, Delayed 16-Episode Bank):** `FactoredSpectral_C0` beats `max(Unordered_NoPhaseClock, BlurredCap, Severed)` on polarity-signed ordered propositional pair F1 (`signed_ordered_f1`), proving both memory grounding and Wave 26 Theorem 2 `SO(D)` coarse clause-phase ordering. (`RecallOnly_ArgmaxKNN`, `VocalOnly_NoOsc`, `Hybrid_DisclosedMKN4`, `Human_Reference`, and `Verbatim_kNN_Recite` reported alongside.)
2. **`L3-2` (Coupled `C0` vs Capable Baselines):** Persistent coupled `C0` composite (`0.5 * VariableContrast_Generated + 0.5 * DistractorPulse_Hysteresis`) beats `max(Argmax_kNN, Oracle_Threshold_kNN, Oracle_Recency_kNN, Softmax_kNN)`, with Type II two-fact synthesis evaluated directly on **actual generated continuations**.
3. **`L3-3` (Multi-Form Natural-Text `$Z_2$` Polarity):** `Full_Z2` beats `No_Z2` on balanced polarity accuracy across ALL 5 natural negation subtypes (`standalone_not`, `contraction_nt`, `never`, `no`, `lexical_other`) and hard affirmatives (`"not only"`, `"does"`, `"must"`) using uniform 3-word natural prefixes (zero pre-`"not"` slicing).
4. **`L3-4` (100% Natural-Text Blind Calibration, `k_cue == prompt`):** `Full_C0_Thought_Self` beats `max(ValTuned_2D_PeakMargin, ValTuned_1D_MaxCos, AlwaysAssert, TrivialAbstain)` on identical blind utility across Grounded ID, Hard Same-Article Unstored-Fact prompts, and Cross-Article OOD (`Oracle_1D` and `Oracle_2D` logged transparently).
5. **`L3-5` (Equal-Capacity `C3` Sleep Denoising Across Full Chatter Sweep `N ∈ {0,6,12,18,24}`):** With isotropic noise (`σ = 0.85`) on `k_topic`, `v_topic`, AND every `v_seq` slot inside fixed `M_fast = 24`, complete-linkage `Sleep_C3` beats `max(OnlineDedup_ValTuned, StayAwake_LRU)` on full-sweep mean F1.
6. **`L3-6` (Held-Out Online Radial-`O(D)` Centered EP Generalization):** `EP_On` beats `EP_Off` strictly on unseen held-out sentences (`sent[3..4]`) from articles trained only on `sent[0..2]`.

### Secondary Contrasts (`S1`..`S6`, BH-FDR)
- `S1`: Causal `SO(12)_self` + entity-grounding ablation (`Full_C0_Thought_Self - NoSelf`).
- `S2`: Pure zero-chatter (`N = 0`) `1/k` denoising gain (`Sleep_N0 - max(OnlineDedup_N0, StayAwake_N0)`).
- `S3`: Causal cross-epoch Procrustes amnesia-prevention (`Rebased_Q - Unaligned_NoQ` generated F1).
- `S4`: Decoupled vocal-tract working-oscillator loop suppression (`VocalOnly_NoOsc rep4 - Full rep4`).
- `S5`: Recall-only `C0` vs isolated `RecallOnly_ArgmaxKNN` lemma F1 delta on `L3-1`.
- `S6`: Actual generated two-page co-active synthesis minimum coverage (`C0` Type II `min(cov_A, cov_B)`).

### Pre-Registered Integrity & Physics Gates (`G1`..`G12`)
- `G1`: `behavioral_all3_pass` = 100% (`20/20`).
- `G2`: `PoisonMKN4` zero-access verification = PASS.
- `G3` / `G4`: Zero-sidecar `LMBODY01` R3 reboot `0.0` tensor diff & `100%` text parity.
- `G5`: Gate 18 exact radial `$O(128) \times O(192)` `max_stored_vec_err < 1e-13` AND `max_hraw_err < 1e-13` across all `20` seeds.
- `G6`: Gate 18 natural-prompt parity `60/60` (`100%`) AND `100%` on non-abstaining recalls (`>= 40` non-abstaining).
- `G7`: Gate 18 wrong-frame negative control `0%` parity on non-abstaining recalls.
- `G8`: Cross-epoch Procrustes `mean_cos >= 0.60` AND `diff_rebase_f1 >= 0.05`.
- `G9`: Ear multi-form polarity `>= 90%` overall, `>= 90%` on non-`"not"` negations, `>= 90%` on affirmatives, AND `5/5` on Opus adversarial probes.
- `G10`: `L3_1_spectral_rep4 < 0.02`.
- `G11`: `L3_1_spectral_markup_leak < 0.02` AND `L3_1_spectral_copy6 < 0.25`.
- `G12`: `L3_2_diff_vs_best_capable_ctrl > 0.15`.
