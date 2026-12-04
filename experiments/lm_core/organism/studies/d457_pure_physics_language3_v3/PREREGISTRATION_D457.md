# Stage S17 (`d457_pure_physics_language3_v3`) — Pre-Registration & Experimental Contract

**Status:** Cryptographically Locked Pre-Registration (written and hashed into `PREREG_LOCK.json` strictly **prior** to running `run_d457.py --confirmatory` on `cache/d457_test_episodes_SEALED.json`).
**Supersedes:** Frozen engineering receipts `d453`, `d454`, `d455`, and `d456` (all preserved intact with `0` mutations; see `d456_pure_physics_language3_v2/REPORT_ADDENDUM.md` and verbatim Dual-Family R1 reviews).
**Core Philosophy:** *"No AI, No Neural Networks, All Physics / Math / Geometry."* Every geometric manifold, phase clock, oscillator bank, polarity dipole, and equilibrium-propagation update is analytical geometry and coupled-oscillator dynamics — zero neural networks, zero backpropagation, zero explicit `MKN-4` word count tables in the pure-physics arm.

---

## 1. Honest Architectural, Parameter & Readout Disclosure

1. **Single Canonical Organism Spine (Zero Body Forks):**
   - Runs directly on ONE unified `UnifiedLivingMindOrganism` class from `living-mind` (`v0.0.3-dev` @ `9c774c33a232b9b57125bfe58eb23057a76e55b3`, `26/26` dual-mode `python3` / `python3 -O` tests passing, `AST_AND_PURITY_GATE_PASS: 0 violations`, `FoldCoreArchive v0.2.2` locked inside `PREREG_LOCK.json`).
   - Core coupled physical laws:
     - **Persistent Bistable `$C^\infty$` Resonance-Gated Schmitt-Trigger `C0`:** `mu_i = eff_gain * (h_i - h_bar) + kappa_latch * a_latch_i^2 * sig(24 * (h_i - 0.22))`, `c0_steps_recall = 96`, `c0_dt = 0.08`, `c0_gamma_mem = 0.74`, `c0_beta_drive = 3.4`, `c0_kappa_latch = 1.45`, `hom_h_bar_init = 0.25`.
     - **Equator-Bounded Connected 12D `SO(12)_self` Cayley Flow:** couples `e_0` across ALL 12 dimensions on $S^{11}$ (`(0,1), (0,2), (0,4), (0,6), (0,8), (0,10)` + cross-plane `(1,3), (2,5), (4,7), (6,9), (8,11)`) with smooth equator brake `max(s_relaxed[0], 0.0)` preventing $360^\circ$ wrap-around, persistent across turns, with exact isolated `disable_self_gate=True` ablation.
     - **Complete-Linkage `|clique| >= 3` Offline `C3` Sleep Consolidation:** equal-capacity `M_fast = 24`, requiring mutual cliques of size `>= 3` (`min_cos = 0.40, mean_cos = 0.44`) to merge/denoise/protect repeated noisy clusters while preserving clean distinct size-2 same-article pairs.
     - **Online Radial-`$O(D)` Centered Equilibrium Propagation (`W_ep`):** symmetric $\pm\beta$ free/nudged settling (`||W_ep||_2 <= 0.85`), evaluated via pure free-phase synaptic recall field `ep_predict_synaptic_field(x) = unit(W_ep @ h_free)`.
     - **Cross-Epoch Slot Consumption:** `$O(D)`-invariant threshold `0.44` (`> 5.0\sigma` above 128D random noise) so both same-epoch (`cos ~ 1.0`) and Procrustes-rebased cross-epoch (`cos ~ 0.48..0.78`) emissions advance the phase clock cleanly without slot-0 stalling.
   - **Honest Non-Continuous / Discrete Structural Disclosure:** Fast slot ring-buffer indexing, `|clique| >= 3` graph clustering during offline sleep, and the single deterministic greedy readout `int(np.argmax(e_total))` over all `50,257` token energies in `d457_voice.py` are explicitly disclosed non-ODE structural operations; `living_mind/` physics ODE modules remain `0` `argmax` / `0` `np.sort`.

2. **Language Manifold (`d457_atlas.py`) — Exact Parameter & Method Disclosure:**
   - Architecture: Factored Low-Rank PMI-SVD (`128D` memory chart + `192D` signed lag-1/2 syntax chart + `256`-pivot rank-`32` trigram chart) + pure-geometry `$64^3$` `$O(192)`-covariant continuous spectral cluster grammar (`centers_syn (64,384)`, `B_syn_2 (64,64)`, `G_syn (64,64,64)` = `1.0 MB`, zero POS taggers, zero word n-gram count tables) + **closed-form 6-pair regularized Fisher-LDA polarity dipole** (`(Cov + I)^{-1} (mu_neg6 - mu_twin6)`, **ZERO logistic regression or iterative optimization!**).
   - **Exact Parameter Counts (honestly distinguishing live vs total `.npz` elements):**
     - `live_continuous_parameters = 35,738,402`
     - `total_npz_elements = 35,857,861` (`136.9 MB` fp32; includes metadata/auxiliary arrays `is_cont_mask`, `shannon_info`, `pol_score_all`, `corr_curr_all`, `pred_dipole_all`, `junc_score_all`).
   - **Verified Zero `MKN-4` Access in Pure-Physics Arm:** `_PoisonMKN4` trap verifies `0` explicit MKN-4 accesses in `FactoredSpectral_C0`.
   - **Closed-Form 6-Pair Fisher-LDA Polarity Generalization (Pre-Computed on `train_org` ONLY):**
     - Held-out unseen negation `AUC = 0.8604` across `32` strictly unseen negation tokens vs `30` unseen affirmatives, vs 20-draw Random-6-Pair Control `mean = 0.4693` (`max = 0.6719`).
   - **Tikhonov-ZCA (`rel_alpha = 0.12`) 12,000-Anchor Orthogonal Procrustes `Q_rebase`:**
     - `orth_err = 2.00e-15`, anchor cosine `0.0178 → 0.7495` (`Epoch 0 WT-103 → Epoch 1 4-Domain`).
   - **Pure Continuous `$O(128) \times O(192)`-Invariant Voice (`d457_voice.py`):**
     - Atomic whole-word BPE grouping + intraword continuation phase-lock (`0` secondary `argmax` calls — unified single `int(np.argmax(e_total))` readout).
     - Pure additive `E_total = E_syn + E_cap` (`cap_boost = 9.5`, `open_shannon_floor = 6.75`, zero syntax cancellation).
     - Pure continuous `$Z_2$` polarity Mouth (`pol_thresh = 0.29`, `corr_thresh = 0.45`, zero hardcoded lexical IDs `aux_id_set` / `tok_not_id` / `tok_never_id`).

3. **External Public 4-Domain Corpus (`d457_corpus.py`) & Zero-Overlap Custody:**
   - **4 external public corpora ONLY:** `wt103_encyclopedia` (`data/0` only, `data/2` untouched), `ptb_wsj_news`, `brown_learned_nonfiction` (strictly `learned/government/lore/belles_lettres`), `gutenberg_fiction`. Zero project-internal documents.
   - **100% Source-File / Novel-Level Disjoint** across Brown and Gutenberg (`split_source_overlap_counts = 0` across all 6 split pairs).
   - **Zero Word-8-Gram AND Zero BPE-Token-8-Gram Overlap** across all 6 split pairs in all 4 domains (`val_dev = 377` docs; `test_sealed = 387` docs: `120 wt103, 91 ptb, 56 brown, 120 gutenberg`).
   - `cache/d457_test_episodes_SEALED.json` (`sha256 = c76ef8a6b24182d4831b0133a6583446db975c5145dab0e68afa1995457f6d89`) was **NEVER** opened or inspected during development or `val_dev` calibration.

---

## 2. Pre-Registered `val_dev` Calibration Receipt (`VAL_DEV_TUNING_LOG.json`)

All comparator thresholds and voice constants were calibrated strictly on `val_dev` (`DEV_SEEDS = 45701..45705`, `sealed_test_accessed = false`) and archived in `VAL_DEV_TUNING_LOG.json` (cryptographically locked in `PREREG_LOCK.json`):
- `VAL_TUNED_ONLINEDEDUP_THRESH = 0.60` (`val_dev` grid best `0.83258` across `{0.36, 0.42, 0.48, 0.54, 0.60, 0.66, 0.72, 0.80}`).
- `VAL_TUNED_L34_1D_PEAK = 0.425` (`val_dev` grid best `+0.06207`).
- `VAL_TUNED_L34_2D = (0.25, 0.35)` (`val_dev` grid best `+0.08276`).
- `VAL_TUNED_L34_3D = (0.25, 0.00, 0.891)` (`val_dev` grid best `+0.23448`).
- `voice`: `pol_thresh_override = 0.29`, `corr_thresh = 0.45`, `open_shannon_floor = 6.75`, `cap_boost = 9.5`.

---

## 3. Pre-Registered Primary Hypotheses (`L3-1..L3-6`, Exact `2^20` DP Wilcoxon + Holm–Bonferroni `α = 0.05`)

All 6 primaries are evaluated on **`n = 20` fresh sealed seeds (`45711..45730`)** drawn strictly from `cache/d457_test_episodes_SEALED.json`. A primary contrast **PASSES** iff `mean(Δ) > 0` AND two-sided exact `2^20` DP Wilcoxon Holm–Bonferroni adjusted `p_holm < 0.05`:

1. **`L3-1` (`L3_1_diff` — Grounded Grammatical Synthesis):**
   Delayed 16-episode 4-domain bank with 8 intervening interference writes. Joint score `GGS = signed_ordered_f1 * gram_fidelity` (explicitly scoped as content-word order + truth-polarity preservation × independent structural grammaticality & symmetric human-calibrated NLL fidelity — NOT full semantic entailment).
   - **Contrast:** `FactoredSpectral_C0 - max(Unordered_NoPhaseClock, BlurredCap, Severed, OD_SlotDump)`.
   - Transparently also logs `RecallOnly_ArgmaxKNN`, `VocalOnly_NoOsc`, `Hybrid_DisclosedMKN4`, R3-violating `Verbatim_kNN_Recite`, `Human_Reference ext_nll`, `bpe_splice`, `dbl_verb`, `syntax_clash`, `dangling`, `markup_leak`, `rep4`, and `copy6`.

2. **`L3-2` (`L3_2_diff` — Unified 5-Regime Bistable `C0` Necessity on 100% Natural Keys):**
   Zero Gram–Schmidt orthogonalized keys; evaluates 5 physical regimes simultaneously on natural corpus keys (`R1` Single, `R2` Dual Co-Active Selection + actual generated `min_cov`, `R3` Natural OOD Abstention, `R4` 12-Turn Counter-Biased Hold, `R5` 1-Turn Deliberate Switch).
   - **Contrast:** `Persistent_C0 - max(Argmax_kNN, Oracle_Threshold_kNN, Oracle_Softmax_kNN, RelativeMargin_kNN, Oracle_EMA_RelativeMargin_kNN, Oracle_EMA_Softmax_kNN)`.

3. **`L3-3` (`L3_3_diff` — Closed-Form `$Z_2$` Polarity Transfer under Noisy `v_seq`):**
   Evaluated strictly on held-out unseen negation forms (zero overlap with the 6 minimal dipole pairs) + affirmatives under realistic sensory noise (`σ = 0.65` on `v_seq`), requiring strict non-abstaining factual + polarity credit (`0.0` if abstained!).
   - **Contrast:** `Full_Z2_Mouth - Capable_No_Z2_KeepNegInVSeq` (baseline keeps negation tokens inside `v_seq`).

4. **`L3-4` (`L3_4_diff` — 100% Natural-Text 3-Block Multi-Turn Equator-Bounded 12D `SO(12)_self` Calibration):**
   Strict `k_cue == prompt`, NEVER resetting `s_self` across 29 turns (`6` stored ID → `5` natural OOD + `10` natural known-entity unstored follow-up lures → `8` stored ID recovery). Standard hallucination-averse blind epistemic utility (`+1.0` right grounded assertion, `-2.0` confident hallucination on unstored/wrong fact, `0.0` prudent abstention), with matched `not abstained` condition across ALL arms.
   - **Contrast:** `Full_C0_Thought_Self - max(ValTuned_1D, ValTuned_2D, ValTuned_3D, AlwaysAssert, 0.0)`.

5. **`L3-5` (`L3_5_diff` — Equal-Capacity Complete-Linkage `|clique| >= 3` Offline `C3` Sleep):**
   Fixed `M_fast = 24` across all arms on a natural mixed stream of 3 clean distinct same-article pairs (size 2) + 3 repeated noisy facts (`4x`, `σ = 0.88` on both `k_topic` and `v_seq`) swept over chatter `N ∈ {0, 6, 12, 18, 24}`.
   - **Contrast:** `Sleep_C3 - max(StayAwake, StayAwake_ReadPool, ValTuned_OnlineDedup(0.60))`. (Also transparently reports `L3_5_vs_oracle_odedup_diff` against per-seed Oracle `OnlineDedup` swept over `{0.36..0.80}`.)

6. **`L3-6` (`L3_6_diff` — Post-Eviction Cross-Article Online Radial-`$O(D)` Centered EP Synaptic Plasticity):**
   Learns 4 disjoint cross-article paired topic associations (`Doc_A_i.sent[0..2] → Doc_B_i.sent[0..2]`, zero identity-map confound), flushes ALL 24 fast episodic slots with 24 unrelated chatter writes, then evaluates selective same-pair minus cross-pair cosine on strictly held-out unseen `Doc_A_i.sent[3] → Doc_B_i.sent[3]` via pure free-phase synaptic recall `unit(W_ep @ h_free)`.
   - **Contrast:** `EP_On - max(EP_Off, RawCue_Identity, PostEvict_EpisodicRecall)`.

---

## 4. Pre-Registered Secondary Contrasts (`S1..S6`, BH-FDR)

- **`S1`:** Exact Isolated `SO(12)_self` Ablation Gain (`Full_C0_Thought_Self - Isolated_NoSelf(disable_self_gate=True)`).
- **`S2`:** Pure `N = 0` Chatter Denoising Gain (`Sleep_C3` vs `max(StayAwake, ReadPool, ValTuned_OnlineDedup)` at `N = 0`).
- **`S3`:** Causal Cross-Epoch Tikhonov-ZCA Procrustes Amnesia-Prevention (`Rebased_Q F1 - Unaligned_NoQ F1`).
- **`S4`:** Vocal-Tract Working Oscillator Loop Suppression (`VocalOnly_NoOsc rep4 - FactoredSpectral_C0 rep4`).
- **`S5`:** Non-Inferiority Margin of `C0` vs Isolated `RecallOnly_ArgmaxKNN` on `L3-1 GGS`.
- **`S6`:** Generated Dual-Fact Co-Active Synthesis Coverage (`C0 Type II gen min_cov - Argmax Type II gen min_cov`, actual Argmax coverage subtracted).

---

## 5. Pre-Registered Integrity & Physics Gates (`G1..G12`)

| Gate | Exact Pre-Registered Criterion |
|---|---|
| `G1_behavioral_all3_pass` | `20/20` seeds pass all 3 spine behavioral physics gates (`living_mind/behavioral_gates.py`). |
| `G2_poison_mkn4_zero_access` | `_PoisonMKN4` trap verifies `0` explicit MKN-4 accesses in `FactoredSpectral_C0`. |
| `G3_r3_tensor_diff_zero` | `max(r3_tensor_diff) == 0.0` across all `20` seeds (`LMBODY01` zero-sidecar reboot). |
| `G4_r3_text_parity_100pct` | `20/20` exact text parity across R3 reboot. |
| `G5_gate18_exact_od_lt_1e13` | `max_stored_vec_err < 1e-13` AND `max_hraw_err < 1e-13` across all `20` seeds (`O(128) × O(192)` with live `W_ep` + `64^3` cluster grammar). |
| `G6_gate18_nat_parity_100pct` | `60/60` natural-text parity (`100%` on all non-abstaining queries, `>= 30` non-abstaining queries). |
| `G7_gate18_wrong_frame_fails_nonabstain` | `0` wrong-frame non-abstaining text matches on fresh resting clones. |
| `G8_procrustes_cross_epoch_cos_ge_070` | Mean `S3_procrustes_rebased_cos >= 0.70` AND `S3_procrustes_f1_diff >= 0.15`. |
| `G9_heldout_unseen_ear_ge_85pct` | Mean `L3_3_ear_unseen_bal >= 0.85` AND `L3_3_fresh_comp_probe_acc >= 0.90` AND `heldout_unseen_neg_auc >= 0.85`. |
| `G10_zero_bpe_shredding_and_loops` | Mean `L3_1_FactoredSpectral_C0_bpe_splice < 0.02` AND `L3_1_FactoredSpectral_C0_rep4 < 0.02`. |
| `G11_zero_markup_leaks_and_low_copy` | Mean `L3_1_FactoredSpectral_C0_markup_leak < 0.02` AND `L3_1_FactoredSpectral_C0_copy6 < 0.10`. |
| `G12_l32_and_l35_beat_oracle_controls` | Mean `L3_2_diff > 0.15` AND `L3_5_vs_oracle_odedup_diff > 0.03`. |

---

## 6. Reproducibility, Determinism & Anti-Mutation Rule

- Dual-mode verification: `python3 run_d457.py --confirmatory` automatically invokes `python3 -O run_d457.py --one-seed-hash 45711 test_sealed` and requires bit-exact SHA-256 identity (`py_hash_seed0 == pyo_hash_seed0`).
- Once `PREREG_LOCK.json` is written, **ZERO** mutations are permitted to any locked file. If any primary contrast or integrity gate fails on `test_sealed`, `d457` will be frozen as-is with candid reporting and verbatim Dual-Family R1 reviews.
