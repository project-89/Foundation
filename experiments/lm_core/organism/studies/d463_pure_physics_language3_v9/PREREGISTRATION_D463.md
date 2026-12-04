# Stage S23 (`d463_pure_physics_language3_v9`) — Pre-Registration Protocol

**Date:** `2026-12-04`
**Study Directory:** `foundation/experiments/lm_core/organism/studies/d463_pure_physics_language3_v9/`
**Target Milestone:** `LANGUAGE-3` (Pure-Physics Grounded Multi-Domain Proto-Syntactic Language + Unified `living-mind v0.0.5-dev` Organism Spine)
**Philosophy & Framing:** *"No AI, No Neural Networks, All Physics / Math / Geometry."* Every operational mechanism in `FactoredSpectral_C0` is analytic linear algebra, spectral PMI-SVD geometry, closed-form corpus-measure Fisher-LDA, or deterministic coupled-oscillator dynamics on the canonical `UnifiedLivingMindOrganism` spine — zero neural networks, zero backpropagation, zero explicit runtime word n-gram tables.

---

## 1. Epistemic Custody, Prior-Study History (`d460`/`d461`/`d462` → `d463`), & Sealed-Test Integrity

- Prior Stage S20 (`d460`) was frozen untouched with verbatim Dual-Family R1 reviews and `REPORT_ADDENDUM.md` recording `LANGUAGE-3: NOT MET`.
- Prior Stage S21 (`d461`) resolved all `d460` audit findings and passed `4/6` primaries (`L3-1`, `L3-2`, `L3-5`, `L3-6`), `12/14` gates, and `3-seed py == pyO = True`, but missed `L3-3`/`G9` and `L3-4`/`G13`; frozen untouched recording `LANGUAGE-3: NOT MET`.
- Prior Stage S22 (`d462`) passed **`5/6` primaries** — notably passing **`L3-4` (`SO(12)_self` directional unseen-page generalization on UNMODIFIED `living-mind v0.0.5-dev`: `+0.0896`, `16/4/0`, `p_holm = 5.98e-3`, `G13 = PASS`)** alongside `L3-1`, `L3-2`, `L3-5`, `L3-6`, `12/14` gates, and `3-seed py == pyO = True` — but missed `G14` by `0.011` (`Human = 0.7690 < 0.78` on archaic *Moby-Dick* due to an arbitrary `-0.15` PMI offset) and `L3-3`/`G9` (`aff_spec = 0.8521`, `nc = 0.6667`, `L3-3 = +0.0375`, `p = 0.1016` because linear 6-pair averaging let single-pair lexical-category outliers such as `seemed`, `soon`, `thus`, `referred`, `needs` trigger affirmative false positives). `d462` was frozen untouched with `REPORT.md` candidly recording `LANGUAGE-3: NOT MET (5/6 primaries, 12/14 gates)`.

Stage S23 (`d463_pure_physics_language3_v9`) applies surgical pure-geometry fixes validated strictly on fresh non-sealed data (`ext_cal_holdout` + `val_dev`) ahead of locking on fresh zero-overlap `d463_test_episodes_SEALED.json` (**UNMODIFIED `living-mind v0.0.5-dev`!**):

1. **Dual-Chart (`0.70 * Σ_640 + 0.30 * Σ_384_syn`) Smooth $C^\infty$ 6-Pair `tanh` Consensus Fisher-LDA Polarity Dipole (`d463_atlas.py`):**
   - Replaces linear 6-pair averaging with a smooth $C^\infty$ M-estimator (`(1/6) sum_k tanh(s_k / 3.5)`) across **two `$O(128) \times O(192)`-covariant charts**: Full Joint 640D Covariance (`Σ_640`, `0.50 * mean_ev` ridge) weighted `0.70`, blended with Pure Lag-1 Directed Syntactic 384D Covariance (`Σ_384_syn = U_syn ⊕ W_syn`, `0.50 * mean_ev` ridge) weighted `0.30` (and matching `0.70 * Σ_320 + 0.30 * Σ_192_usyn` left-context consensus for apostrophe right-clitics `"'t"`).
   - Both per-pair axes AND the final dual-chart consensus are `$p_{\text{uni}}`-orthogonalized against `corr_curr_all` (`pol ⊥ corr`, exact residual leak `1.084e-19`), unit-variance standardized, with analytical empirical corpus-measure quantile `q_w = 0.9935` (`pol_thresh = 3.40230`).
   - Uses the **EXACT SAME 6 minimal pairs (`POLARITY_MINIMAL_PAIRS`), ZERO extra lexical seeds, ZERO optimization**, and preserves exact `$O(128) \times O(192)` frame equivariance (`<= 1.22e-15` even under improper reflections `det = -1`!).
   - Held-out unseen negation diagnostic `AUC = 0.9512` (vs 20-draw random-6-pair `mean = 0.5374`, `max = 0.7655`), raising `val_dev` Ear to `unseen_rec = 0.9250`, `noncontr = 0.8000`, `aff_spec = 0.9333`, `unseen_bal = 0.9292`, `comp_aff = 0.7143`, and `L3-3` zero-noise Mouth to `+0.0417` (`iso_noise_diff = +0.2250`).
2. **Clean Mouth Open-Class Grounding & Structural Clitic/Correlative Hygiene (`d463_voice.py`):**
   - Restricts left-context right-clitic `pol_z_u_all` scoring strictly to apostrophe clitics (`self.is_clitic_cont_mask`, `s.startswith("'")`), preventing non-clitic alphabetic suffixes (`'to'`, `'t'`) from firing clitic polarity while leaving Mouth `self.is_lower_cont_mask` intact.
   - Uses `open_idx = self.open_class_with_neg_mask` identically across BOTH Mouth arms (`Full_Z2` and `No_Z2`), preventing high-Shannon polarity-tail content words (`unknown`, `refused`, `little`, `upon`) from bypassing the `-22.0` spherical-cap grounding penalty when `pol_debt == 0` while low-Shannon `' not'` (`shannon = 6.177 < 6.75`) receives `+ 8.5 * p_debt * pol_field` ONLY when `pol_debt > 0.1`.
   - Sets `corr_thresh = 0.60` (centered in the clear gap between genuine correlatives `'only' = 1.01`, `'just' = 0.89`, `'merely' = 0.79` and non-correlative `'exactly' = 0.45`).
3. **Exact Zero-MI Evaluator Baseline & Interior-Syllable BPE-Splice Bugfix (`d463_evaluators.py`):**
   - Removes the arbitrary `-0.15` magic offset in `syn_pmi` (`sig(1.8 * syn_pmi)`, centered strictly at exact zero mutual information `PMI = 0.0`, 100% source-blind, identical for all arms).
   - Adds `(pos - 1 == start)` to `func_attach_ban` in `has_bpe_subword_splice` so interior BPE syllables of real scientific/taxonomic words (`Cortinariaceae` `'in'`, `Peniophoraceae` `'or'`) are not falsely flagged as function-word splices (for ALL arms including Human reference prose, while true word-initial splices like `theumin`/`alsoctic` and `OD_SlotDump` shreds remain caught).

All `d462` integrity upgrades remain intact: 8-session 100%-domain-symmetric 6-sentence unseen-page `L3-4` dossiers on unmodified `living-mind v0.0.5-dev`, symmetric `val_dev` tuning of BOTH `C0 h_bar` and `ValTuned_ArgmaxKNN` in `L3-1`, fixed `Schmitt_Trigger_kNN(0.30, 0.45)` in `L3-2`, zero-noise `L3-3` primary with continuous local-scope `$Z_2$` ear and non-contraction `G9`, source-blind out-of-sample `G14` with `0%`-in-sample `ext_cal_holdout` + `Shuffled_Human`, 100% pure book-disjoint Gutenberg fiction, and non-tautological improper-reflection (`det = -1`) live-THOUGHT Gate 18.

---

## 2. Frozen Corpus, Manifold, & Cache Provenance (Pre-Lock Manifest Verification)

All caches were generated strictly prior to this preregistration and verified via `cache/d463_corpus_manifest.json`, `cache/d463_spectral_manifold_meta.json`, `cache/d463_org_mkn4_meta.json`, and `cache/d463_ext_fluency_mkn4_meta.json`. **`cache/d463_test_episodes_SEALED.json` was NEVER opened or inspected prior to `PREREG_LOCK.json` creation**; its SHA-256 below is read strictly from `cache/d463_corpus_manifest.json["sha256"]["d463_test_episodes_SEALED.json"]`:

- **5 Disjoint Splits (`external_public_corpora_only = true`, `project_internal_docs_included = false`, `wt103_test_data2_touched = false`):**
  - `train_org` (`28,140,737` combined stream tokens), `ext_fluency_ref` (`6,432,081` tokens), `ext_cal_holdout` (`70` sentences across all 4 domains, 0% in-sample for `ext_fluency_mkn4`), `val_dev` (`303` docs: `wt103=120, ptb=74, brown=36, gutenberg=73`), `test_sealed` (`271` docs: `wt103=120, ptb=75, brown=29, gutenberg=47`).
  - **100% Pure Book-Disjoint Gutenberg (`gutenberg_fiction`):** `train_org` (`6` novels: `austen-emma`, `austen-sense`, `bryant-stories`, `chesterton-brown`, `chesterton-thursday`, `burgess-busterbrown`), `ext_fluency_ref` (`melville-moby_dick`, `carroll-alice`), `ext_cal_holdout` (`austen-persuasion`), `val_dev` (`edgeworth-parents`), `test_sealed` (`chesterton-ball`). Brown nonfiction uses 9 pure nonfiction expository categories (`learned, government, lore, belles_lettres, editorial, reviews, religion, hobbies, news`, source-file-disjoint across all 5 splits).
  - **Zero Overlap:** `0` doc/source overlap across all 10 split pairs; `0` overlap with `4,216` prior `d457`–`d462` eval `doc_id`s across `ext_cal_holdout`, `val_dev`, and `test_sealed`; `0` word-8-gram, `0` strict alnum-8-gram (`[a-z0-9]+`), AND `0` BPE-token-8-gram overlap across all eval & `ext_cal_holdout` pairs.
- **Exact Cache SHA-256 Digests Locked by `PREREG_LOCK.json`:**
  - `d463_test_episodes_SEALED.json` (bound via manifest, unopened): `c4844d288e789b6c3baf47a974856cc8d8705e8c0778e7852bb864b5ea9333b3`
  - `d463_spectral_manifold.npz`: `a0464fd102caa0a472a30e750e89338db7a9d9b00e30d1e7d08d3f1e0c8b2a38` (`35,765,667` live continuous + `100,770` discrete/meta = `35,866,437` total `.npz` elements; `float32=35,738,402`, `float64=27,265`, `int_and_uint8=100,770`; `136.98 MiB`)
  - `d463_epoch0_fixture.npz`: `6012bd27c530474111e5416ecab08e2864dd86290f6421c2cda87e5e74b09785`
  - `d463_org_mkn4.npz`: `2a7c0e39251e669f0dd5cca953677dcd3573ca6d16a32df268bad8de08ab7e07` (`601.76 MiB`, benchmark-only `Hybrid_DisclosedMKN4` arm; verified `0` accesses on `FactoredSpectral_C0` via `PoisonMKN4`)
  - `d463_ext_fluency_mkn4.npz`: `9da2d77587f8f9bd12c3b13a1dec3c4cca2eea9fd52b8ca24ef42f42534ae2f4` (`240.09 MiB`, disjoint `ext_fluency_ref` external fluency oracle)
  - `d463_corpus_tokens.npz`: `b1871cc71abdeed97c651afa98cfad102fff6687bd1a3f20937cd11669a32fcc`
  - `d463_val_episodes.json`: `084fec011552cd251b49928f5469dfc2b38a72bc048af4351aab17f770014032`
  - `d463_ext_cal_holdout.json`: `5d566384c69e586d5d5f1b760e90113b7d26d1b13f58edef66758986ea897365`
  - `d463_train_lexicon.json`: `75950a616b2d34823e44dcffca469d4d7f0bc87e5670a9627c3e2161a4479c18` (`245,512` words)
- **Pinned Upstream Git HEADs:**
  - `living-mind` (`v0.0.5-dev`, `29/29` normal + `29/29` `-O` `pytest`, `0` AST violations): `de936b933a1bee32be12dcd3285f9547e0e0fe8a`
  - `coherence-compression` (`FoldCoreArchive v0.2.2`): `7360afc65d4c542310e21cf5a8397f338065b765`
  - `foundation` (`main`, `2,650` Lean 4 nodes, `0 sorry`): `72740286da71621dde51ef7f86112c2b529a0358`

---

## 3. Pre-Registered `val_dev`-Tuned Constants (`VAL_DEV_TUNING_LOG.json`, 100% Exact Match)

All constants below were determined strictly on `val_dev` (`seeds 46301..46305`) and `ext_cal_holdout`, verified to pass **`14/14` gates** and **`6/6` positive primaries** on `val_dev`, and synced 1:1 into `d463_probes.py` prior to lock:

- **`L3-1`:** `VAL_TUNED_L31_C0_HBAR = 0.28` (`val_dev` best `0.52863`), `VAL_TUNED_L31_ARGMAX_THRESH = 0.36` (`val_dev` best `0.53276`), `VAL_TUNED_L31_MATCHED_ARGMAX_THRESH = 0.365` (exact midpoint of observed `C0` `max_abstain_h = 0.35618` and `min_lit_h = 0.37397`).
- **`L3-2`:** Fixed `VAL_TUNED_SCHMITT_THETA = 0.30`, `VAL_TUNED_SCHMITT_DELTA = 0.45` (zero test-time grid).
- **`L3-4` (Phase-2 Unseen-Page Generalization window, `turns 12..23`):**
  - `Val1D`: `peak = 0.95`; `Val2D`: `(0.95, 0.00)`; `Val3D`: `(0.95, 0.00, 0.65)`.
  - `Val_1EMA_c`: `(rho=0.70, th=0.005, gd=0.65)`; `Val_1EMA_1gd`: `(0.70, 0.001, 0.65)`; `Val_1EMA_abs`: `(0.85, 0.005, 0.90)`.
  - `Val_3Scalar_EMA`: `(w1=0.0, w2=0.0, w3=0.5, th=0.01, gd=0.78)`.
  - `ValTuned_PerPageTable`: `(rho=0.50, th=0.002)`; `ValTuned_VectorEMA_128D`: `(rho=0.96, th=0.05)`.
- **`L3-5`:** `VAL_TUNED_ONLINEDEDUP_THRESH = 0.54` (`val_dev` best `0.86043`).
- **`L3-6`:** `VAL_TUNED_L36_RIDGE_LAMBDA = 2.0` (`val_dev` best `0.14988`).
- **Full-Arm Physics Constants Disclosed:** `default_hom_h_bar_init_other_probes = 0.25`, `thought_n2_g_ground_midpoint = 0.91`, `thought_n2_d_confab_onset = 0.92`, `thought_n2_g_dir_midpoint = 0.14`, `pol_thresh = 3.40230` (analytical corpus-measure `q_w = 0.9935`, dual-chart `0.70*Σ_640 + 0.30*Σ_384_syn`, `tanh` `tau = 3.5`, `override = None`), `ear_local_z2_gamma_scope = 0.22`, `corr_thresh = 0.60`, `open_shannon_floor = 6.75`, `cap_boost = 9.5`.
- **Offline Lexical Seeds Disclosed:** `polarity_minimal_pairs = 6`, `correlative_seed_tokens = 9`, `clause_junction_seed_tokens = 19`, `predicate_verb_seed_tokens = 33`, `noun_anchor_seed_tokens = 24`.

---

## 4. Confirmatory Design, Statistical Tests, & Exact Stopping Rule

- **Confirmatory Sample:** `n = 20` fresh sealed seeds **`46311..46330`** run exclusively on `d463_test_episodes_SEALED.json` AFTER `verify_prereg_lock(verify_sealed_file=True)`.
- **Primary Confirmatory Family (`6` Contrasts; Exact `2^20` DP Two-Sided Wilcoxon Signed-Rank + Holm–Bonferroni `p_holm < 0.05` AND `mean > 0`):**
  1. **`L3-1` (`L3_1_diff`):** Delayed 16-Stored + 8-Natural-OOD 4-Domain Synthesis (`comb24`): `FactoredSpectral_C0(h_bar=0.28)` vs `max[Unordered_NoPhaseClock, BlurredCap, Severed, OD_SlotDump]` (`ValTuned_ArgmaxKNN(0.36)` & `Matched_ArgmaxKNN(0.365)` reported candidly at parity).
  2. **`L3-2` (`L3_2_diff`):** Unified 5-Regime Hysteretic Bistability (Natural Keys + Blended R2/R4): `Persistent_C0` vs Best Non-Hysteretic Baseline (fixed `Schmitt_Trigger_kNN(0.30, 0.45)` at parity).
  3. **`L3-3` (`L3_3_diff`):** **ZERO-NOISE (`sigma = 0.00`)** 1-Factor Isolated Held-Out Unseen `$Z_2$` Polarity Mouth Transfer (`suppress_aff = False`, unified Mouth `open_idx`): `Full_Z2` vs Capable `No_Z2_KeepNegInVSeq`.
  4. **`L3-4` (`L3_4_diff`):** Counterbalanced 100%-Domain-Symmetric 6-Sentence Unseen-Page Discredited-Dossier Directional 12D `SO(12)_self` (Phase-2 unseen-page utility, `8 × 12 = 96` unseen-page turns/seed) vs `max[ValTuned_PerPageTable, NoSelf, Val1D, Val2D, Val3D, Val1EMA_c, Val1EMA_1gd, Val1EMA_abs, Val3Scalar_EMA, SO11_Scramble, SO3x3x5_Rot, Always, 0.0]`.
  5. **`L3-5` (`L3_5_diff`):** Equal-Capacity `|clique| >= 3` Offline `C3` Sleep Sweep vs `max[StayAwake, StayAwake_ReadPool, ReadTime_Clique3_Pool, ValTuned_OnlineDedup(0.54)]`.
  6. **`L3-6` (`L3_6_diff`):** Post-Eviction Zipfian Correlated Cross-Article Bipartite Centered EP vs `max[Hebbian_1Step, EP_Off, RawCue, PostEvict_Recall]` (`Ridge_Offline(lambda=2.0)` reported at parity).
- **Secondary Family (`6` Contrasts; Exact `2^20` DP Wilcoxon + Benjamini–Hochberg FDR `q_bh`):** `S1` (`Full - NoSelf`), `S2` (`N=0` denoising), `S3` (cross-epoch Procrustes), `S4` (refractory loop suppression), `S5` (stored-16 GGS parity vs `ValTuned_ArgmaxKNN`), `S6` (dual-fact co-active synthesis coverage).
- **14 Pre-Registered Integrity & Physics Gates (`G1..G14`, ALL must PASS):** Identical formal criteria to `d462` (`G1..G14`: behavioral 3/3, `PoisonMKN4`, `R3` zero-diff & 100% parity, non-tautological improper-reflection live-THOUGHT Gate 18 `< 1e-12` + `60/60` parity + `0` wrong-frame, Procrustes `cos >= 0.70 & f1_diff >= 0.15`, `G9` sealed Ear `unseen_bal >= 0.85 & noncontr >= 0.70 & aff_spec >= 0.90 & comp >= 0.70`, `G10` `bpe < 0.02 & rep4 < 0.02`, `G11` `leak < 0.02 & copy6 < 0.10`, `G12` `L3_2 > 0.15 & L3_5_vs_oracle > 0.03`, `G13` `SO(12)` scramble/subrot/role_a/role_b/S1 coupling, `G14` source-blind OOS `Human >= 0.78`, `Shuffled <= 0.35`, `Human - Shuffled >= 0.45`, `Human - C0 >= 0.25`, `C0 > OD_SlotDump`).
- **Dual-Mode Determinism & Audit Stopping Rule:** `3-seed python3 == python3 -O` SHA-256 bit-parity on seeds `46311, 46312, 46313` must equal `True`. **`LANGUAGE-3: PASS`** may ONLY be claimed if **`6/6` primaries pass Holm–Bonferroni**, **`14/14` gates pass**, **`3-seed py == pyO == True`**, AND **parallel cold-start Read-Only Dual-Family R1 audits (`Claude Opus 5.5 xhigh` + fresh `Neon xhigh`) unanimously return `0B / 0M`**.

---

## 5. Exhaustive 18-Item Disclosed Discrete Structural Operations & Non-ODE Helpers

1. Deterministic greedy `np.argmax(e_total)` token readout over `50,257` continuous energies (`d463_voice.py`).
2. Offline `64`-cluster spherical assignment `np.argmax(x_syn @ centers_syn.T)` (`d463_atlas.py`).
3. Structural BPE-initial-space, apostrophe-clitic (`is_clitic_cont_mask`), & punctuation validity masks (`d463_voice.py`).
4. Atomic intraword continuation phase-lock (`pending_cont_slot`, `-1e9` non-continuation mask when `cos >= 0.88` head matches, restricted to `self.is_lower_cont_mask`).
5. Discrete phase-bin advancement `while` loop (`cur_phase_bin`, `d463_voice.py`).
6. Period-token emission schedule (`step < 3`, `step < gen_limit - 4`, `step >= gen_limit - 3`).
7. Polarity realization window (`pol_debt > 0.1 and step <= 10`) and `prompt_has_neg` suppression gate (`d463_voice.py`).
8. Ear sentence-initial TitleCase-to-lowercase single-token fallback & atomic BPE word grouping (`d463_voice.py`).
9. Spherical-cap slot energy aggregation `np.max` over active content slots (`d463_voice.py`).
10. `C0` ignition threshold readout `a_mem >= c0_lit_threshold` (`0.25`, `living_mind/organism.py`).
11. Co-active page ordering `sorted(lit_indices)` and top-2 co-active page cap (`living_mind/organism.py`, `d463_voice.py`).
12. Working-memory `c_slot` first-match consumption loop (`living_mind/organism.py`).
13. Fast-memory corroboration-dedup best-slot scan & `100 * corrob + 0.01 * age` eviction (`living_mind/organism.py`).
14. Cold-archive deduplication threshold (`0.985`) and FoldCore radar top-k inhibition / familiarity floor (`living_mind/archive_dock.py`, `foldcore_vault.py`).
15. Offline greedy complete-linkage `|clique| >= 3` graph partitioning over the `O(D)`-invariant Gram matrix (`living_mind/archive_dock.py`).
16. Hard speech-action decision readout `g_speak >= 0.45` (`d463_probes.py`).
17. Working-oscillator refractory loop penalty (`r_ref`, `r_bi` — physical refractory mechanism driving `S4`).
18. Continuous local-scope `$Z_2$` polarity recurrence (`dz_w = p_w(1 - 2 r_neg) - r_neg c_w(1 - p_w)`, `gamma_scope = 0.22`, `d463_voice.py`).
