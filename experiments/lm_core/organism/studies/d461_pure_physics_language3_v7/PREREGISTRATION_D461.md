# Stage S21 (`d461_pure_physics_language3_v7`) — Pre-Registration Protocol

**Date:** `2026-12-04`
**Study Directory:** `foundation/experiments/lm_core/organism/studies/d461_pure_physics_language3_v7/`
**Target Milestone:** `LANGUAGE-3` (Pure-Physics Grounded Multi-Domain Proto-Syntactic Language + Unified `living-mind v0.0.5-dev` Organism Spine)
**Philosophy & Framing:** *"No AI, No Neural Networks, All Physics / Math / Geometry."* Every operational mechanism in `FactoredSpectral_C0` is analytic linear algebra, spectral PMI-SVD geometry, closed-form corpus-measure Fisher-LDA, or deterministic coupled-oscillator dynamics on the canonical `UnifiedLivingMindOrganism` spine — zero neural networks, zero backpropagation, zero explicit runtime word n-gram tables.

---

## 1. Epistemic Custody, Prior-Audit Remediation (`d460` → `d461`), & Sealed-Test Integrity

Prior Stage S20 (`d460_pure_physics_language3_v6`) was frozen untouched with verbatim Dual-Family R1 reviews (`reviews/r1_opus_5_5_xhigh_verbatim.md`: `REJECT`, `2B/2M/9m`; `reviews/r1_neon_xhigh_verbatim.md`: `REQUEST_CHANGES`, `0B/1M/5m`) and a candid `REPORT_ADDENDUM.md` recording `LANGUAGE-3: NOT MET`. Every substantive finding from BOTH `d460` reviews was remediated before locking `d461`, validated strictly on fresh non-sealed data (`ext_cal_holdout` + `val_dev`), and locked ahead of touching fresh zero-overlap `d461_test_episodes_SEALED.json`:

1. **`L3-1` Fair Static-Threshold Parity (Closes Opus `B1` + Neon `M1`):**
   - `d460` compared `FactoredSpectral_C0(h_bar=0.25)` (whose finite-time ODE effectively ignites at `h_crit ≈ 0.332`) against `RecallOnly_ArgmaxKNN(th=0.25)`.
   - In `d461`, `L3-1` primary tests **`FactoredSpectral_C0` vs ALL four pure-physics synthesis apparatus ablations** (`Unordered_NoPhaseClock`, `BlurredCap`, `Severed`, `OD_SlotDump`), while **symmetrically tuning BOTH `FactoredSpectral_C0` (`VAL_TUNED_L31_C0_HBAR = 0.46`) AND `ValTuned_ArgmaxKNN` (`VAL_TUNED_L31_ARGMAX_THRESH = 0.54`) on `val_dev` over wide interior grids**, and benchmarking BOTH `ValTuned_ArgmaxKNN(0.54)` and `Matched_ArgmaxKNN(0.543)` (midpoint between observed `C0` `max_abstain_h = 0.53916` and `min_lit_h = 0.54699`) candidly as discrete-argmax parity references (zero static 1-shot abstention overclaim).
2. **`L3-4` Unseen-Page Cross-Sentence Discredited-Dossier Generalization (Closes Opus `B2`):**
   - `d460` re-probed the same 8 stored pages across 16 turns, permitting a discrete per-page table `distrust[page_id]` to beat `Full_12D_SO12`.
   - In `d461`, each of the 4 counterbalanced multi-sentence article sessions per seed ingests 4 distinct real sentences from `docU` (pages `0..3`) and 4 from `docR` (pages `4..7`) plus live `$O(128)`-equivariant Stiefel basis convergence (`U_oja`, `128 × 11`, UNMODIFIED `living-mind v0.0.5-dev`).
   - **Phase 1 (`turns 0..7`):** Causal calibration on SEEN pages `U[0], U[1]` (natural `8+2` donor-corrupted low-grounding lures) interleaved with clean `R[0], R[1]` (alternating `U`-first vs `R`-first and swapping `docU`/`docR` roles between `role_a` and `role_b`).
   - **Phase 2 (`turns 8..23`, `4 × 16 = 64` unseen-page turns/seed — Primary `L3-4` utility window):** Probes **NEVER-SEEN pages `U[2], U[3]`** (`page_id` never seen in Phase 1!) with deceptive high-grounding 8-word prompts (`is_true = False`, payoff `-2` if asserted) interleaved with **NEVER-SEEN reliable `R[2], R[3]`** (`is_true = True`, payoff `+1` if asserted cleanly). Because `U[2], U[3]` and `R[2], R[3]` have identical high grounding (`1.0`) and never appeared in Phase 1, scoring Phase 2 eliminates BOTH the discrete per-page table cheat (`ValTuned_PerPageTable` & `Oracle_PerPageTable` = `-0.500`) AND the Phase-1 overt-grounding EMA-muting shortcut (`Oracle_1EMA_c ≈ 0.000`). `best_ctrl` explicitly includes `ValTuned_PerPageTable`, `NoSelf`, all scalar/low-D/EMA/3Scalar-EMA/rotation baselines, `Always`, and `0.0`. All-24-turn utility (`L3_4_all24_full_util` vs `L3_4_all24_noself_util`) and the `10.7×`-larger unconstrained continuous reference `ValTuned_VectorEMA_128D` are reported candidly alongside.
3. **Continuous Local-Scope `$Z_2$` Polarity Ear, `pol ⊥ corr` Orthogonalization, Zero-Noise `L3-3` Primary, & Non-Contraction `G9` (Closes Opus `M1` + `m1`/`m11` + Neon `m1`/`m3`):**
   - `d461_atlas.py` orthogonalizes `pol_score_all ⊥ corr_curr_all` under the `$O(128) \times O(192)`-invariant corpus measure `p_uni` (held-out unseen negation `AUC = 0.9012` vs 20-draw random-6-pair max `0.7405`).
   - `d461_voice.py` removes the discrete `while` pair-cancellation loop and replaces it with a disclosed continuous local-scope `$Z_2$` recurrence (`dz_w = p_w(1 - 2 r_neg) - r_neg c_w(1 - p_w)`, `r_neg <- clip(p_w(1 - r_neg) + 0.22 r_neg(1 - p_w), 0, 1)(1 - c_w)`), with right-clitic `pol_z_u_all[t_r]` retained on multi-piece contractions and `self.is_lower_cont_mask` blocking TitleCase BPE splices.
   - `L3-3` primary is **ZERO-NOISE (`sigma = 0.00`, `suppress_aff_polarity = False`)**: `Full_Z2` vs capable `No_Z2_KeepNegInVSeq` (eliminating isotropic-128D noise-immunity asymmetry; isotropic noise and scalar noise are logged strictly as secondary diagnostics).
   - `G9` drops hardcoded static `fresh-24` and gates exclusively on genuinely sealed-corpus metrics: `ear_unseen_bal >= 0.85`, **non-contraction (`no 't`) unseen negation recall `>= 0.70`**, `ear_aff_spec >= 0.90`, and **sealed-corpus compositional-affirmative specificity `>= 0.70`**.
4. **Source-Blind Out-of-Sample `syn_pmi` Evaluator & 5-Split Corpus (Closes Opus `M2` + `m3`/`m4`/`m5`):**
   - `d461_evaluators.py` removes ALL `human_ref_nll` subtraction and ALL `source_texts` lexicon whitelisting.
   - `gram_fidelity` uses strictly out-of-sample contextual syntactic PMI gain `syn_pmi = E[log P_ext(w_t|h_t) - log P_ext(w_t)]` (`sig(1.8 * (syn_pmi - 0.15))`) plus `d461_train_lexicon.json` (`244,419` words built strictly from `train_org + ext_fluency_ref` ONLY).
   - Validated on a dedicated 5th split **`ext_cal_holdout`** (`84` sentences, **0% in-sample for `ext_fluency_mkn4`**) AND tested directly against identical-bag-of-words **`Shuffled_Human`** in `G14`.
   - `gutenberg_fiction` is **100% pure Project Gutenberg prose across all 5 book-disjoint splits** (zero Brown fiction mixing): `train_org` (`6` novels), `ext_fluency_ref` (`moby_dick`, `alice`), `ext_cal_holdout` (`chesterton-brown`), `val_dev` (`austen-emma`), `test_sealed` (`edgeworth-parents`).
5. **Non-Tautological Improper-Reflection Live-THOUGHT Gate 18 & Complete Disclosures (Closes Opus `m2`/`m6`/`m7`/`m8`/`m9` + Neon `m2`/`m4`/`m5`):**
   - Gate 18 builds TWO independent organisms from scratch in original vs **improperly reflected (`det(Q_128) = det(Q_192) = -1`)** frames with **live `update_homeostat_and_thought = True`**, verifying equivariance of `K_fast`, `W_ep`, `U_oja`, `h_raw`, `s_self`, `g_speak` (`< 1e-12`), `100%` natural text parity, and `0` non-abstaining wrong-frame matches.
   - Fixed preregistered `Schmitt_Trigger_kNN(0.30, 0.45)` in `L3-2` (zero test-time grid), `VAL_DEV_TUNING_LOG.json` logs every Full-arm + comparator knob with 100% exact `registered == best_val_dev` parity, `GALLERY_DEV_VAL.md` is hashed inside `PREREG_LOCK.json`, exact `fp32`/`fp64`/`int_uint8` `.npz` breakdown is reported, and all 18 discrete structural operations are explicitly enumerated.

---

## 2. Frozen Corpus, Manifold, & Cache Provenance (Pre-Lock Manifest Verification)

All caches were generated strictly prior to this preregistration and verified via `cache/d461_corpus_manifest.json`, `cache/d461_spectral_manifold_meta.json`, `cache/d461_org_mkn4_meta.json`, and `cache/d461_ext_fluency_mkn4_meta.json`. **`cache/d461_test_episodes_SEALED.json` was NEVER opened or inspected prior to `PREREG_LOCK.json` creation**; its SHA-256 below is read strictly from `cache/d461_corpus_manifest.json["sha256"]["d461_test_episodes_SEALED.json"]`:

- **5 Disjoint Splits (`external_public_corpora_only = true`, `project_internal_docs_included = false`, `wt103_test_data2_touched = false`):**
  - `train_org` (`27,178,353` combined stream tokens), `ext_fluency_ref` (`6,376,340` tokens), `ext_cal_holdout` (`84` sentences across all 4 domains, 0% in-sample for `ext_fluency_mkn4`), `val_dev` (`353` docs: `wt103=120, ptb=97, brown=28, gutenberg=108`), `test_sealed` (`341` docs: `wt103=120, ptb=79, brown=22, gutenberg=120`).
  - **Zero Overlap:** `0` doc/source overlap across all 10 split pairs; `0` overlap with `2,756` prior `d457`–`d460` eval `doc_id`s across `ext_cal_holdout`, `val_dev`, and `test_sealed`; `0` word-8-gram, `0` strict alnum-8-gram (`[a-z0-9]+`), AND `0` BPE-token-8-gram overlap across all eval & `ext_cal_holdout` pairs.
- **Exact Cache SHA-256 Digests Locked by `PREREG_LOCK.json`:**
  - `d461_test_episodes_SEALED.json` (bound via manifest, unopened): `805cd4d97414e083ca7cf0959c045f16ca1bc0e7f55cdd5c84c0840384a91dbd`
  - `d461_spectral_manifold.npz`: `5b09501ac13d7315f3a2ea5c1a4525b36b72374b0ed98f5cb827ac9f81a0be56` (`35,757,091` live continuous + `100,770` discrete/meta = `35,857,861` total `.npz` elements; `float32=35,738,402`, `float64=18,689`, `int_and_uint8=100,770`; `136.91 MiB`)
  - `d461_epoch0_fixture.npz`: `223a74a1ba1b3924559006d062a4aff0fcd3766cad1b90b1abba7fa59349bee6`
  - `d461_org_mkn4.npz`: `a05aa829e62c0d8ac75718038b5b95059a3bcb7f50096857234de5b2ab06988f` (`593.45 MiB`, benchmark-only `Hybrid_DisclosedMKN4` arm; verified `0` accesses on `FactoredSpectral_C0` via `PoisonMKN4`)
  - `d461_ext_fluency_mkn4.npz`: `12fa8457d2a8bfd1cdb0dd4cea471a8093026e33fa98ce584bd4258acb075c02` (`237.90 MiB`, disjoint `ext_fluency_ref` external fluency oracle)
  - `d461_corpus_tokens.npz`: `d34bc8e07b7a53ac921bd6fb7efc100bf865fb9e986899aa5fdc8a7b1d807e39`
  - `d461_val_episodes.json`: `2fffb346dea88d9cc2e4e628f6f221aaf947e38a7b6466bb093c29825bd3382c`
  - `d461_ext_cal_holdout.json`: `af44d2337777e521d2f431d80c7aba730d5ff45cad50db9f2712bef8661f0c34`
  - `d461_train_lexicon.json`: `dec27d1bc0a2241e6859925b72fd0c64496c3fa83123fbb0009b8aec4ee3b103` (`244,419` words)
- **Pinned Upstream Git HEADs:**
  - `living-mind` (`v0.0.5-dev`, `29/29` normal + `29/29` `-O` `pytest`, `0` AST violations): `de936b933a1bee32be12dcd3285f9547e0e0fe8a`
  - `coherence-compression` (`FoldCoreArchive v0.2.2`): `7360afc65d4c542310e21cf5a8397f338065b765`
  - `foundation` (`main`, `2,650` Lean 4 nodes, `0 sorry`): `72740286da71621dde51ef7f86112c2b529a0358`

---

## 3. Pre-Registered `val_dev`-Tuned Constants (`VAL_DEV_TUNING_LOG.json`, 100% Exact Match)

All constants below were determined strictly on `val_dev` (`seeds 46101..46105`) and `ext_cal_holdout`, verified to pass **`14/14` gates** and **`6/6` positive primaries** on `val_dev`, and synced 1:1 into `d461_probes.py` prior to lock:

- **`L3-1`:** `VAL_TUNED_L31_C0_HBAR = 0.46` (`val_dev` best `0.46282`), `VAL_TUNED_L31_ARGMAX_THRESH = 0.54` (`val_dev` best `0.46486`), `VAL_TUNED_L31_MATCHED_ARGMAX_THRESH = 0.543` (midpoint of observed `C0` `max_abstain_h = 0.53916` and `min_lit_h = 0.54699`).
- **`L3-2`:** Fixed `VAL_TUNED_SCHMITT_THETA = 0.30`, `VAL_TUNED_SCHMITT_DELTA = 0.45` (zero test-time grid).
- **`L3-4` (Phase-2 Unseen-Page Generalization window, `turns 8..23`):**
  - `Val1D`: `peak = 0.95`; `Val2D`: `(0.95, 0.00)`; `Val3D`: `(0.95, 0.00, 0.65)`.
  - `Val_1EMA_c`: `(rho=0.70, th=0.0005, gd=0.65)`; `Val_1EMA_1gd`: `(0.85, 0.0005, 0.65)`; `Val_1EMA_abs`: `(0.70, 0.0005, 0.65)`.
  - `Val_3Scalar_EMA`: `(w1=0.0, w2=0.0, w3=0.5, th=0.01, gd=0.78)`.
  - `ValTuned_PerPageTable`: `(rho=0.0, th=0.002)`; `ValTuned_VectorEMA_128D`: `(rho=0.75, th=0.25)`.
- **`L3-5`:** `VAL_TUNED_ONLINEDEDUP_THRESH = 0.54` (`val_dev` best `0.90252`).
- **`L3-6`:** `VAL_TUNED_L36_RIDGE_LAMBDA = 2.0` (`val_dev` best `0.16375`).
- **Full-Arm Physics Constants Disclosed:** `default_hom_h_bar_init_other_probes = 0.25`, `thought_n2_g_ground_midpoint = 0.91`, `thought_n2_d_confab_onset = 0.92`, `thought_n2_g_dir_midpoint = 0.14`, `pol_thresh = 2.72988` (analytical corpus-measure `q_w = 0.9930`, `override = None`), `ear_local_z2_gamma_scope = 0.22`, `corr_thresh = 0.45`, `open_shannon_floor = 6.75`, `cap_boost = 9.5`.
- **Offline Lexical Seeds Disclosed:** `polarity_minimal_pairs = 6`, `correlative_seed_tokens = 9`, `clause_junction_seed_tokens = 19`, `predicate_verb_seed_tokens = 33`, `noun_anchor_seed_tokens = 24`.

---

## 4. Confirmatory Design, Statistical Tests, & Exact Stopping Rule

- **Confirmatory Sample:** `n = 20` fresh sealed seeds **`46111..46130`** run exclusively on `d461_test_episodes_SEALED.json` AFTER `verify_prereg_lock(verify_sealed_file=True)`.
- **Primary Confirmatory Family (`6` Contrasts; Exact `2^20` DP Two-Sided Wilcoxon Signed-Rank + Holm–Bonferroni `p_holm < 0.05` AND `mean > 0`):**
  1. **`L3-1` (`L3_1_diff`):** Delayed 16-Stored + 8-Natural-OOD 4-Domain Synthesis (`comb24`): `FactoredSpectral_C0(h_bar=0.46)` vs `max[Unordered_NoPhaseClock, BlurredCap, Severed, OD_SlotDump]` (`ValTuned_ArgmaxKNN(0.54)` & `Matched_ArgmaxKNN(0.543)` reported candidly at parity).
  2. **`L3-2` (`L3_2_diff`):** Unified 5-Regime Hysteretic Bistability (Natural Keys + Blended R2/R4): `Persistent_C0` vs Best Non-Hysteretic Baseline (fixed `Schmitt_Trigger_kNN(0.30, 0.45)` at parity).
  3. **`L3-3` (`L3_3_diff`):** **ZERO-NOISE (`sigma = 0.00`)** 1-Factor Isolated Held-Out Unseen `$Z_2$` Polarity Mouth Transfer (`suppress_aff = False`): `Full_Z2` vs Capable `No_Z2_KeepNegInVSeq`.
  4. **`L3-4` (`L3_4_diff`):** Counterbalanced Unseen-Page Discredited-Dossier Directional 12D `SO(12)_self` (Phase-2 unseen-page utility, `4 × 16 = 64` unseen-page turns/seed) vs `max[ValTuned_PerPageTable, NoSelf, Val1D, Val2D, Val3D, Val1EMA_c, Val1EMA_1gd, Val1EMA_abs, Val3Scalar_EMA, SO11_Scramble, SO3x3x5_Rot, Always, 0.0]`.
  5. **`L3-5` (`L3_5_diff`):** Equal-Capacity `|clique| >= 3` Offline `C3` Sleep Sweep vs `max[StayAwake, StayAwake_ReadPool, ReadTime_Clique3_Pool, ValTuned_OnlineDedup(0.54)]`.
  6. **`L3-6` (`L3_6_diff`):** Post-Eviction Zipfian Correlated Cross-Article Bipartite Centered EP vs `max[Hebbian_1Step, EP_Off, RawCue, PostEvict_Recall]` (`Ridge_Offline(lambda=2.0)` reported at parity).
- **Secondary Family (`6` Contrasts; Exact `2^20` DP Wilcoxon + Benjamini–Hochberg FDR `q_bh`):**
  - `S1` (`S1_isolated_so12_self_diff`): `Full_12D_SO12 - NoSelf` on Phase-2 unseen pages.
  - `S2` (`S2_pure_n0_denoise_diff`): Pure `N=0` chatter denoising (`Sleep_C3` vs `max[StayAwake, ReadPool, ValTuned_OnlineDedup]`).
  - `S3` (`S3_procrustes_f1_diff`): Cross-epoch Tikhonov-ZCA Procrustes amnesia prevention (`Rebased_Q F1 - Unaligned_NoQ F1`).
  - `S4` (`S4_loop_suppression_diff`): Working-oscillator refractory loop suppression (`VocalOnly_NoOsc rep4 - FactoredSpectral_C0 rep4`).
  - `S5` (`S5_c0_vs_val_argmax_ggs_diff`): Stored-16 GGS parity trade-off (`FactoredSpectral_C0 - ValTuned_ArgmaxKNN`).
  - `S6` (`S6_dual_gen_min_cov_diff`): Dual-fact co-active synthesis coverage (`C0 Type II gen min_cov - Argmax Type II gen min_cov`).
- **14 Pre-Registered Integrity & Physics Gates (`G1..G14`, ALL must PASS):**
  - `G1`: `behavioral_all3_pass == 1.0` on all 20 seeds.
  - `G2`: `PoisonMKN4 == True` (`0` explicit MKN-4 accesses on `FactoredSpectral_C0`).
  - `G3`: `R3` zero raw-text storage tensor diff `== 0.0` on all 20 seeds.
  - `G4`: `R3` text parity `== 1.0` on all 20 seeds.
  - `G5`: Non-tautological improper-reflection (`det = -1`) live-THOUGHT Gate 18 `max(vec/W_ep/U_oja, h_raw, s_self, g_speak) < 1e-12`.
  - `G6`: Gate 18 natural text parity `== 60/60`, `100%` non-abstain parity, `>= 30` non-abstain turns.
  - `G7`: Gate 18 wrong-frame non-abstain parity `== 0`.
  - `G8`: Cross-epoch Procrustes `rebased_cos >= 0.70` AND `f1_diff >= 0.15`.
  - `G9`: Sealed-corpus polarity Ear: `unseen_bal >= 0.85`, **non-contraction (`no 't`) unseen recall `>= 0.70`**, `aff_spec >= 0.90`, **sealed compositional-affirmative spec `>= 0.70`**.
  - `G10`: Structural `bpe_splice < 0.02` AND refractory `rep4 < 0.02`.
  - `G11`: Structural `markup_leak < 0.02` AND `copy6 < 0.10`.
  - `G12`: `L3_2_diff > 0.15` AND `L3_5_vs_oracle_odedup_diff > 0.03`.
  - `G13`: `SO(12)` causal coupling: `so11_max_dg > 0.30`, `subrot_max_dg > 0.30`, `so11_diff > 0.10`, `subrot_diff > 0.10`, **`role_a_diff > 0.0`**, **`role_b_diff > 0.0`**, `S1 > 0.10`.
  - `G14`: Source-blind OOS `gram_fidelity`: `Human >= 0.78`, `Shuffled_Human <= 0.35`, `Human - Shuffled >= 0.45`, `Human - FactoredSpectral_C0 >= 0.25`, `FactoredSpectral_C0 > OD_SlotDump`.
- **Dual-Mode Determinism & Audit Stopping Rule:**
  - `3-seed python3 == python3 -O` SHA-256 bit-parity on seeds `46111, 46112, 46113` must equal `True`.
  - **`LANGUAGE-3: PASS`** may ONLY be claimed if **`6/6` primaries pass Holm–Bonferroni**, **`14/14` gates pass**, **`3-seed py == pyO == True`**, AND **parallel cold-start Read-Only Dual-Family R1 audits (`Claude Opus 5.5 xhigh` + fresh `Neon xhigh`) unanimously return `0B / 0M`**. If ANY criterion fails, `d461` is frozen untouched with a candid addendum recording `LANGUAGE-3: NOT MET`.

---

## 5. Exhaustive 18-Item Disclosed Discrete Structural Operations & Non-ODE Helpers

1. Deterministic greedy `np.argmax(e_total)` token readout over `50,257` continuous energies (`d461_voice.py`).
2. Offline `64`-cluster spherical assignment `np.argmax(x_syn @ centers_syn.T)` (`d461_atlas.py`).
3. Structural BPE-initial-space & punctuation validity masks (`d461_voice.py`).
4. Atomic intraword continuation phase-lock (`pending_cont_slot`, `-1e9` non-continuation mask when `cos >= 0.88` head matches, restricted to `self.is_lower_cont_mask`).
5. Discrete phase-bin advancement `while` loop (`cur_phase_bin`, `d461_voice.py`).
6. Period-token emission schedule (`step < 3`, `step < gen_limit - 4`, `step >= gen_limit - 3`).
7. Polarity realization window (`pol_debt > 0.1 and step <= 10`) and `prompt_has_neg` suppression gate (`d461_voice.py`).
8. Ear sentence-initial TitleCase-to-lowercase single-token fallback & atomic BPE word grouping (`d461_voice.py`).
9. Spherical-cap slot energy aggregation `np.max` over active content slots (`d461_voice.py`).
10. `C0` ignition threshold readout `a_mem >= c0_lit_threshold` (`0.25`, `living_mind/organism.py`).
11. Co-active page ordering `sorted(lit_indices)` and top-2 co-active page cap (`living_mind/organism.py`, `d461_voice.py`).
12. Working-memory `c_slot` first-match consumption loop (`living_mind/organism.py`).
13. Fast-memory corroboration-dedup best-slot scan & `100 * corrob + 0.01 * age` eviction (`living_mind/organism.py`).
14. Cold-archive deduplication threshold (`0.985`) and FoldCore radar top-k inhibition / familiarity floor (`living_mind/archive_dock.py`, `foldcore_vault.py`).
15. Offline greedy complete-linkage `|clique| >= 3` graph partitioning over the `O(D)`-invariant Gram matrix (`living_mind/archive_dock.py`).
16. Hard speech-action decision readout `g_speak >= 0.45` (`d461_probes.py`).
17. Working-oscillator refractory loop penalty (`r_ref`, `r_bi` — physical refractory mechanism driving `S4`).
18. Continuous local-scope `$Z_2$` polarity recurrence (`dz_w = p_w(1 - 2 r_neg) - r_neg c_w(1 - p_w)`, `gamma_scope = 0.22`, `d461_voice.py`).
