# Stage S18 (`d458_pure_physics_language3_v4`) — Pre-Registration & Experimental Contract

**Status:** Cryptographically Locked Pre-Registration (written and hashed into `PREREG_LOCK.json` strictly **prior** to running `run_d458.py --confirmatory` on `cache/d458_test_episodes_SEALED.json`).
**Supersedes:** Frozen engineering receipts `d453`, `d454`, `d455`, `d456`, and `d457` (all preserved intact with `0` mutations; see `d457_pure_physics_language3_v3/REPORT_ADDENDUM.md`). Uses a **strictly fresh, independently partitioned 4-domain split** (`d458_split_v1`, `d458_src_split_v1`, rotated Gutenberg test novels `{edgeworth-parents, chesterton-ball, burgess-busterbrown}` 100% disjoint from `d457`'s sealed test novels!).
**Core Philosophy:** *"No AI, No Neural Networks, All Physics / Math / Geometry."* Every geometric manifold, phase clock, oscillator bank, polarity dipole, and equilibrium-propagation update is analytical geometry and coupled-oscillator dynamics — zero neural networks, zero backpropagation, zero explicit `MKN-4` word count tables in the pure-physics arm.

---

## 1. Honest Architectural, Parameter & Readout Disclosure

1. **Single Canonical Organism Spine (Zero Body Forks):**
   - Runs directly on ONE unified `UnifiedLivingMindOrganism` class from `living-mind` (`v0.0.3-dev` @ `3e07799fcb88956d93a00efd43ab8945cf3237fa`, `26/26` dual-mode `python3` / `python3 -O` tests passing, `AST_AND_PURITY_GATE_PASS: 0 violations`, `FoldCoreArchive v0.2.2` `foldcore_vault.py` `sha256 = 3831009c7b402a38f42af48ffde272d764fef3d23439c68b26ead29653b9a119` locked inside `PREREG_LOCK.json`).
   - Core coupled physical laws:
     - **Persistent Bistable `$C^\infty$` Resonance-Gated Schmitt-Trigger `C0`:** `mu_i = eff_gain * (h_i - h_bar) + kappa_latch * a_latch_i^2 * sig(24 * (h_i - 0.22))`, `c0_steps_recall = 96`, `c0_dt = 0.08`, `c0_gamma_mem = 0.74`, `c0_beta_drive = 3.4`, `c0_kappa_latch = 1.45`, `hom_h_bar_init = 0.25`.
     - **Factorized Geodesic 12D `SO(12)_self` Flow (`Q_self = Q_perp @ Q_polar ∈ SO(12)`):**
       - `Q_polar = exp(dpsi * (u_dir e_0^T - e_0 u_dir^T)) ∈ SO(12)` evolves the polar trust angle `psi = arccos(s_self[0]) ∈ [0.04, 1.48]` strictly monotonically away from `e_0` under epistemic stress (`wd = 0.60`) and smoothly back toward `e_0` under multi-turn calm grounding (`wr = 0.16`, `g_self_th = 0.65`), making both $360^\circ$ wrap-around and equatorial sign-flip bounce-back geometrically impossible.
       - `Q_perp = Cayley(Ω_perp) ∈ {1} × SO(11) ⊂ SO(12)` commutes identically with polar projection (`<Q_perp s, e_0> = s_0`) while precessing `s_perp` irreducibly across all 11 equatorial dimensions (`1..11`), persisting across turns with exact isolated `disable_self_gate=True` ablation.
     - **Complete-Linkage `|clique| >= 3` Offline `C3` Sleep Consolidation:** equal-capacity `M_fast = 24`, requiring mutual cliques of size `>= 3` (`min_cos = 0.40, mean_cos = 0.44`) to merge/denoise/protect repeated noisy clusters while preserving clean distinct size-2 same-article pairs.
     - **Online Radial-`$O(D)` Centered Equilibrium Propagation (`W_ep`):** symmetric $\pm\beta$ free/nudged settling (`||W_ep||_2 <= 0.85`), evaluated via pure free-phase synaptic recall field `ep_predict_synaptic_field(x) = unit(W_ep @ h_free)`.
     - **Cross-Epoch Slot Consumption:** `$O(D)`-invariant threshold `0.44` (`> 5.0\sigma` above 128D random noise) so both same-epoch (`cos ~ 1.0`) and Procrustes-rebased cross-epoch (`cos ~ 0.48..0.78`) emissions advance the phase clock cleanly without slot-0 stalling.
   - **Honest Non-Continuous / Discrete Structural Disclosure:** Fast slot ring-buffer indexing, `|clique| >= 3` graph clustering during offline sleep, and the single deterministic greedy readout `int(np.argmax(e_total))` over all `50,257` token energies in `d458_voice.py` are explicitly disclosed non-ODE structural operations; `living_mind/` physics ODE modules remain `0` `argmax` / `0` `np.sort`.

2. **Language Manifold (`d458_atlas.py`) — Exact Parameter & Method Disclosure:**
   - Architecture: Factored Low-Rank PMI-SVD (`128D` memory chart + `192D` signed lag-1/2 syntax chart + `256`-pivot rank-`32` trigram chart) + pure-geometry `$64^3$` `$O(192)`-covariant continuous spectral cluster grammar (`centers_syn (64,384)`, `B_syn_2 (64,64)`, `G_syn (64,64,64)` = `1.0 MB`, zero POS taggers, zero word n-gram count tables) + **closed-form `$O(192) \times O(192)`-invariant Directed Syntax Fisher-LDA polarity envelope** `sqrt(max(z_U_syn, 0)^2 + max(z_W_syn, 0)^2)` fit over ONLY the 6 canonical minimal pairs with scale-invariant `6.0 * mean_ev * I` ridge (**ZERO logistic regression, ZERO iterative optimization, ZERO topic/register leakage from `U_cent`/`W_cent`!**).
   - **Exact Parameter Counts (honestly distinguishing live vs total `.npz` elements):**
     - `live_continuous_parameters = 35,738,402`
     - `total_npz_elements = 35,857,861` (`136.9 MB` fp32; includes metadata/auxiliary arrays `is_cont_mask`, `shannon_info`, `uni_cnt`, `Q_rebase`, `w_pol`, `mu_x_freq`, `w_corr_curr`, `u_junc`, `v_pred_orth`, `e_pol_fold`, `pol_thresh`).
   - **Verified Zero `MKN-4` Access in Pure-Physics Arm:** `_PoisonMKN4` trap verifies `0` explicit MKN-4 accesses in `FactoredSpectral_C0`.
   - **Closed-Form 6-Pair Directed Syntax Fisher-LDA Generalization (Pre-Computed on `train_org` ONLY):**
     - Held-out unseen negation `AUC = 0.8724` across `32` strictly unseen negation tokens vs `30` unseen affirmatives, vs 20-draw Random-6-Pair Control `mean = 0.5456` (`max = 0.8042`).
     - Analytical threshold `pol_thresh = 3.5979` (`q = 0.9960` of frequent vocabulary, `pol_thresh_override = None` — zero manual override!).
   - **Tikhonov-ZCA (`rel_alpha = 0.12`) 12,000-Anchor Orthogonal Procrustes `Q_rebase`:**
     - `orth_err = 1.33e-15`, anchor cosine `0.0439 → 0.7496` (`Epoch 0 WT-103 → Epoch 1 4-Domain`).
   - **Pure Continuous `$O(128) \times O(192)`-Invariant Voice (`d458_voice.py`):**
     - Atomic whole-word BPE grouping with space-prefixed re-encoding of punctuation-stripped word heads (eliminating `d457`'s `RomanByzantine` splice artifact!) + intraword continuation phase-lock (`0` secondary `argmax` calls — unified single `int(np.argmax(e_total))` readout).
     - Pure additive `E_total = E_syn + E_cap` (`cap_boost = 9.5`, `open_shannon_floor = 6.75`, zero syntax cancellation).
     - Pure continuous `$Z_2$` polarity Mouth (`pol_thresh_override = None`, `corr_thresh = 0.45`, zero hardcoded lexical IDs `aux_id_set` / `tok_not_id` / `tok_never_id`).

3. **Fresh Disjoint External Public 4-Domain Corpus (`d458_corpus.py`) & Zero-Overlap Custody:**
   - **4 external public corpora ONLY:** `wt103_encyclopedia` (`data/0` only, `data/2` untouched), `ptb_wsj_news`, `brown_learned_nonfiction` (strictly `learned/government/lore/belles_lettres`), `gutenberg_fiction`. Zero project-internal documents.
   - **Strictly Fresh Split Independent of `d457`:** hash salts `d458_split_v1` / `d458_src_split_v1`, rotated Gutenberg `test_sealed = {edgeworth-parents, chesterton-ball, burgess-busterbrown}` (zero overlap with `d457`'s sealed test novels `{austen-sense, chesterton-thursday, carroll-alice}`).
   - **100% Source-File / Novel-Level Disjoint** across Brown and Gutenberg (`split_source_overlap_counts = 0` across all 6 split pairs).
   - **Zero Word-8-Gram AND Zero BPE-Token-8-Gram Overlap** across all 6 split pairs in all 4 domains (`val_dev = 385` docs; `test_sealed = 378` docs: `120 wt103, 79 ptb, 59 brown, 120 gutenberg`).
   - `cache/d458_test_episodes_SEALED.json` (`sha256 = b8f2b2e8f80007189f68667a243a7900c2af503c38fc05082e04b61d5a0f36cf`) was **NEVER** opened or inspected during development or `val_dev` calibration.

---

## 2. Pre-Registered `val_dev` Calibration Receipt (`VAL_DEV_TUNING_LOG.json`)

All comparator thresholds and voice constants were calibrated strictly on `val_dev` (`DEV_SEEDS = 45801..45805`, `sealed_test_accessed = false`, passing **`12/12` gates** and positive on **`6/6` primaries** on `val_dev`) and archived in `VAL_DEV_TUNING_LOG.json` (cryptographically locked in `PREREG_LOCK.json`):
- `VAL_TUNED_ONLINEDEDUP_THRESH = 0.54` (`val_dev` grid best `0.85538` across `{0.36, 0.42, 0.48, 0.54, 0.60, 0.66, 0.72, 0.80}`).
- `VAL_TUNED_L34_1D_PEAK = 0.825` (`val_dev` grid best `+0.00400`).
- `VAL_TUNED_L34_2D = (0.70, 0.20)` (`val_dev` grid best `-0.02000`).
- `VAL_TUNED_L34_3D = (0.45, 0.00, 0.99)` (`val_dev` grid best `+0.02400`).
- `voice`: `pol_thresh_override = None` (`pol_thresh_analytical_q9960 = 3.59790`), `corr_thresh = 0.45`, `open_shannon_floor = 6.75`, `cap_boost = 9.5`.

---

## 3. Pre-Registered Primary Hypotheses (`L3-1..L3-6`, Exact `2^20` DP Wilcoxon + Holm–Bonferroni `α = 0.05`)

All 6 primaries are evaluated on **`n = 20` fresh sealed seeds (`45811..45830`)** drawn strictly from `cache/d458_test_episodes_SEALED.json`. A primary contrast **PASSES** iff `mean(Δ) > 0` AND two-sided exact `2^20` DP Wilcoxon Holm–Bonferroni adjusted `p_holm < 0.05`:

1. **`L3-1` (`L3_1_diff` — Grounded Grammatical Synthesis):**
   Delayed 16-episode 4-domain bank with 8 intervening interference writes. Joint score `GGS = signed_ordered_f1 * gram_fidelity` (explicitly scoped as content-word order + truth-polarity preservation × independent structural grammaticality & symmetric human-calibrated NLL fidelity — NOT full semantic entailment).
   - **Contrast:** `FactoredSpectral_C0 - max(Unordered_NoPhaseClock, BlurredCap, Severed, OD_SlotDump)`.
   - Transparently also logs `RecallOnly_ArgmaxKNN`, `VocalOnly_NoOsc`, `Hybrid_DisclosedMKN4`, R3-violating `Verbatim_kNN_Recite`, `Human_Reference ext_nll`, `bpe_splice`, `dbl_verb`, `syntax_clash`, `dangling`, `markup_leak`, `rep4`, and `copy6`.

2. **`L3-2` (`L3_2_diff` — Unified 5-Regime Bistable `C0` Necessity on 100% Natural Keys):**
   Zero Gram–Schmidt orthogonalized keys; evaluates 5 physical regimes simultaneously on natural corpus keys (`R1` Single, `R2` Dual Co-Active Selection + actual generated `min_cov`, `R3` Natural OOD Abstention, `R4` 12-Turn Counter-Biased Hold, `R5` 1-Turn Deliberate Switch).
   - **Contrast:** `Persistent_C0 - max(Argmax_kNN, Oracle_Threshold_kNN, Oracle_Softmax_kNN, RelativeMargin_kNN, Oracle_EMA_RelativeMargin_kNN, Oracle_EMA_Softmax_kNN)`.

3. **`L3-3` (`L3_3_diff` — Closed-Form `$Z_2$` Polarity Transfer under Noisy `v_seq`):**
   Evaluated strictly on `12` held-out unseen negation forms (zero overlap with the 6 minimal dipole pairs) + `12` affirmatives (`24` items/seed == `M_fast = 24`, zero eviction) under realistic sensory noise (`σ = 0.72` on `v_seq`), requiring strict non-abstaining factual + polarity credit (`0.0` if abstained!).
   - **Contrast:** `Full_Z2_Mouth - Capable_No_Z2_KeepNegInVSeq` (baseline keeps negation tokens inside `v_seq`).

4. **`L3-4` (`L3_4_diff` — 100% Natural-Text 2-Cycle 50-Turn Factorized Geodesic 12D `SO(12)_self` Calibration):**
   Strict `k_cue == prompt`, NEVER resetting `s_self` across 50 turns (`6` stored ID → `5` natural OOD + `10` natural known-entity unstored follow-up lures → `7` stored ID recovery → `5` natural OOD + `10` known-entity lures → `7` stored ID recovery). Drawn purely at the text level (`pair_any_2plus`: natural articles with a stored sentence `sent[i]` and unstored follow-up `sent[j]` whose 4-word opening carries `>= 2` content lemmas ALL contained in `sent[i]`; symmetric 4-word prompts for both ID and lures; zero peeking at organism scores). Standard hallucination-averse blind epistemic utility (`+1.0` right grounded assertion, `-2.0` confident hallucination on unstored/wrong fact, `0.0` prudent abstention), with matched `not abstained` condition across ALL arms.
   - **Contrast:** `Full_C0_Thought_Self - max(ValTuned_1D, ValTuned_2D, ValTuned_3D, AlwaysAssert, 0.0)`.

5. **`L3-5` (`L3_5_diff` — Equal-Capacity Complete-Linkage `|clique| >= 3` Offline `C3` Sleep):**
   Fixed `M_fast = 24` across all arms on a natural mixed stream of 3 clean distinct same-article pairs (size 2) + 3 repeated noisy facts (`4x`, `σ = 0.88` on both `k_topic` and `v_seq`) swept over chatter `N ∈ {0, 6, 12, 18, 24}`.
   - **Contrast:** `Sleep_C3 - max(StayAwake, StayAwake_ReadPool, ValTuned_OnlineDedup(0.54))`. (Also transparently reports `L3_5_vs_oracle_odedup_diff` against per-seed Oracle `OnlineDedup` swept over `{0.36..0.80}`.)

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
| `G9_heldout_unseen_ear_ge_85pct` | Mean `L3_3_ear_unseen_bal >= 0.85` AND `L3_3_fresh_comp_probe_acc >= 0.90` AND `heldout_unseen_neg_auc >= 0.80` AND `heldout_unseen_neg_auc > random_6pair_20draw_max_auc`. |
| `G10_zero_bpe_shredding_and_loops` | Mean `L3_1_FactoredSpectral_C0_bpe_splice < 0.02` AND `L3_1_FactoredSpectral_C0_rep4 < 0.02`. |
| `G11_zero_markup_leaks_and_low_copy` | Mean `L3_1_FactoredSpectral_C0_markup_leak < 0.02` AND `L3_1_FactoredSpectral_C0_copy6 < 0.10`. |
| `G12_l32_and_l35_beat_oracle_controls` | Mean `L3_2_diff > 0.15` AND `L3_5_vs_oracle_odedup_diff > 0.03`. |

---

## 6. Reproducibility, Determinism & Anti-Mutation Rule

- Dual-mode verification: `python3 run_d458.py --confirmatory` automatically invokes `python3 -O run_d458.py --one-seed-hash 45811 test_sealed` and requires bit-exact SHA-256 identity (`py_hash_seed0 == pyo_hash_seed0`).
- Once `PREREG_LOCK.json` is written, **ZERO** mutations are permitted to any locked file. If any primary contrast or integrity gate fails on `test_sealed`, `d458` will be frozen as-is with candid reporting and verbatim Dual-Family R1 reviews.
