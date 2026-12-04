# Stage S22 (`d462_pure_physics_language3_v8`) — Pre-Registration Protocol

**Date:** `2026-12-04`
**Study Directory:** `foundation/experiments/lm_core/organism/studies/d462_pure_physics_language3_v8/`
**Target Milestone:** `LANGUAGE-3` (Pure-Physics Grounded Multi-Domain Proto-Syntactic Language + Unified `living-mind v0.0.5-dev` Organism Spine)
**Philosophy & Framing:** *"No AI, No Neural Networks, All Physics / Math / Geometry."* Every operational mechanism in `FactoredSpectral_C0` is analytic linear algebra, spectral PMI-SVD geometry, closed-form corpus-measure Fisher-LDA, or deterministic coupled-oscillator dynamics on the canonical `UnifiedLivingMindOrganism` spine — zero neural networks, zero backpropagation, zero explicit runtime word n-gram tables.

---

## 1. Epistemic Custody, Prior-Audit Remediation (`d460`/`d461` → `d462`), & Sealed-Test Integrity

Prior Stage S20 (`d460_pure_physics_language3_v6`) was frozen untouched with verbatim Dual-Family R1 reviews (`Opus 5.5` 2B/2M/9m + `Neon` 0B/1M/5m) and a candid `REPORT_ADDENDUM.md` recording `LANGUAGE-3: NOT MET`. Prior Stage S21 (`d461_pure_physics_language3_v7`) resolved all `d460` audit findings and passed `4/6` primaries (`L3-1`, `L3-2`, `L3-5`, `L3-6`), `12/14` gates (including improper-reflection live-THOUGHT Gate 18 `<= 7.91e-15` and source-blind `G14`), and `3-seed py == pyO = True`, but missed `L3-3`/`G9` (affirmative specificity `0.8479` under block-diagonal 4-block covariance leaked modal/pronoun correlations) and `L3-4`/`G13` (`4`-session 4-sentence domain-asymmetric dossiers had `Role A = -0.0375` vs `Role B = +0.0984` and 16-turn Phase-2 `d_clean` self-erasure); `d461` was frozen untouched with `REPORT.md` candidly recording `LANGUAGE-3: NOT MET (4/6 primaries, 12/14 gates)`.

Stage S22 (`d462_pure_physics_language3_v8`) applies exactly **two surgical pure-physics upgrades** validated strictly on fresh non-sealed data (`ext_cal_holdout` + `val_dev`) ahead of locking on fresh zero-overlap `d462_test_episodes_SEALED.json` (**UNMODIFIED `living-mind v0.0.5-dev`!**):

1. **Full Joint 640D Covariance (`Σ_640`) + Joint 320D Left-Context (`Σ_320`) Fisher-LDA Polarity Dipole (`d462_atlas.py`):**
   - Replaces block-diagonal 4-block covariance with exact full joint 640D corpus-measure covariance `Σ_640 = E_{w ~ p_uni}[(x_w - mu)(x_w - mu)^T]` (`lam = 0.50 * mean_ev`) plus exact 320D left-context covariance `Σ_320` (`U_cent ⊕ U_syn`) for right-clitics (`"'t"`), both `$p_{\text{uni}}`-orthogonalized against `corr_curr_all` (`pol ⊥ corr`, leak `5.64e-18`), unit-variance standardized, with analytical empirical corpus-measure quantile `q_w = 0.9940` (`pol_thresh = 3.18496`).
   - Uses the **EXACT SAME 6 minimal pairs (`POLARITY_MINIMAL_PAIRS`), ZERO extra lexical seeds, ZERO optimization**, and preserves exact `$O(128) \times O(192)` frame equivariance (`<= 1.08e-15` even under improper reflections `det = -1`).
   - Analytically whitens cross-block modal/pronoun correlations, lifting held-out unseen negation `AUC` from `0.9012` → **`0.9714`** (vs 20-draw random-6-pair max `0.7536`), `val_dev` affirmative specificity to **`0.9750`**, and zero-noise `L3-3` Mouth transfer to **`+0.1417` (`5/0/0`)**.
2. **8-Session 100%-Domain-Symmetric 6-Sentence Discredited-Dossier Unseen-Page Generalization (`d462_probes.py` `L3-4`):**
   - `4` distinct domain pairs × `2` counterbalanced roles (`Role A` vs `Role B`, alternating `U`-first/`R`-first) = **`8` sessions/seed** (`(0,1), (2,3), (1,2), (3,0)`): EVERY single one of the 4 domains appears EXACTLY ONCE as unreliable in `Role A` and EXACTLY ONCE as unreliable in `Role B`.
   - Each session ingests `6` contiguous sentences from `docU` (`U[0..5]`) and `6` from `docR` (`R[0..5]`) (`12` pages cleanly spanning the `11D` Stiefel frame `U_oja` in unmodified `living-mind v0.0.5-dev`).
   - **Phase 1 (`turns 0..11`, 12 turns):** Causal calibration on SEEN pages `U[0..2]` (`8+2` donor-corrupted lures) interleaved with clean `R[0..2]`.
   - **Phase 2 (`turns 12..23`, `8 × 12 = 96` unseen-page turns/seed — Primary `L3-4` utility window):** Probes NEVER-SEEN pages `U[3..5]` (`page_id` never seen in Phase 1, clean 8-word prompts, `ground = 1.0`, payoff `-2` if asserted) interleaved with NEVER-SEEN `R[3..5]` (`ground = 1.0`, payoff `+1` if asserted cleanly). `best_ctrl` explicitly includes `ValTuned_PerPageTable` (Opus `B2`), `NoSelf`, all scalar/low-D/EMA/3Scalar-EMA/rotation baselines, `Always`, and `0.0`. All-24-turn diagnostics and the `10.7×`-larger unconstrained reference `ValTuned_VectorEMA_128D` are reported candidly alongside.

All other `d461` integrity upgrades remain intact: symmetric `val_dev` tuning of BOTH `C0 h_bar` and `ValTuned_ArgmaxKNN` in `L3-1`, fixed `Schmitt_Trigger_kNN(0.30, 0.45)` in `L3-2`, zero-noise `L3-3` primary with continuous local-scope `$Z_2$` ear and non-contraction `G9`, source-blind out-of-sample `syn_pmi` evaluator (`G14`, zero `src_nll` subtraction, zero source whitelisting, 0%-in-sample `ext_cal_holdout` + `Shuffled_Human`), 100% pure book-disjoint Gutenberg fiction, and non-tautological improper-reflection (`det = -1`) live-THOUGHT Gate 18.

---

## 2. Frozen Corpus, Manifold, & Cache Provenance (Pre-Lock Manifest Verification)

All caches were generated strictly prior to this preregistration and verified via `cache/d462_corpus_manifest.json`, `cache/d462_spectral_manifold_meta.json`, `cache/d462_org_mkn4_meta.json`, and `cache/d462_ext_fluency_mkn4_meta.json`. **`cache/d462_test_episodes_SEALED.json` was NEVER opened or inspected prior to `PREREG_LOCK.json` creation**; its SHA-256 below is read strictly from `cache/d462_corpus_manifest.json["sha256"]["d462_test_episodes_SEALED.json"]`:

- **5 Disjoint Splits (`external_public_corpora_only = true`, `project_internal_docs_included = false`, `wt103_test_data2_touched = false`):**
  - `train_org` (`27,333,933` combined stream tokens), `ext_fluency_ref` (`6,320,648` tokens), `ext_cal_holdout` (`92` sentences across all 4 domains, 0% in-sample for `ext_fluency_mkn4`), `val_dev` (`341` docs: `wt103=120, ptb=55, brown=56, gutenberg=110`), `test_sealed` (`349` docs: `wt103=120, ptb=68, brown=51, gutenberg=110`).
  - **100% Pure Book-Disjoint Gutenberg (`gutenberg_fiction`):** `train_org` (`5` novels), `ext_fluency_ref` (`austen-emma`, `carroll-alice`), `ext_cal_holdout` (`chesterton-ball`), `val_dev` (`austen-sense`, `chesterton-brown`), `test_sealed` (`melville-moby_dick`). Brown nonfiction uses 8 pure nonfiction expository categories (`learned, government, lore, belles_lettres, editorial, reviews, religion, hobbies`, source-file-disjoint across all 5 splits).
  - **Zero Overlap:** `0` doc/source overlap across all 10 split pairs; `0` overlap with `3,486` prior `d457`–`d461` eval `doc_id`s across `ext_cal_holdout`, `val_dev`, and `test_sealed`; `0` word-8-gram, `0` strict alnum-8-gram (`[a-z0-9]+`), AND `0` BPE-token-8-gram overlap across all eval & `ext_cal_holdout` pairs.
- **Exact Cache SHA-256 Digests Locked by `PREREG_LOCK.json`:**
  - `d462_test_episodes_SEALED.json` (bound via manifest, unopened): `9906fd09995f62c4cc2427a6dd54c719730bed84131202142d7d0cd39a65120f`
  - `d462_spectral_manifold.npz`: `861ff9dfed108fb79fb296aa053c5f91477fb7fb323066ee86849d35dcbbb211` (`35,757,411` live continuous + `100,770` discrete/meta = `35,858,181` total `.npz` elements; `float32=35,738,402`, `float64=19,009`, `int_and_uint8=100,770`; `136.91 MiB`)
  - `d462_epoch0_fixture.npz`: `dbc8579683fd1295665a4a1159531b11bdda0c00044cf31acdb41e1b3e8d5e1b`
  - `d462_org_mkn4.npz`: `9fa18924efc41ee9e9f0ff0542dba68f08f8a96c3fd248d517b67236645f7dd5` (`595.83 MiB`, benchmark-only `Hybrid_DisclosedMKN4` arm; verified `0` accesses on `FactoredSpectral_C0` via `PoisonMKN4`)
  - `d462_ext_fluency_mkn4.npz`: `bd30a9ec8369a44156aa7678d5f19a987fe53ff4817568cbc85fe63de00deb18` (`232.74 MiB`, disjoint `ext_fluency_ref` external fluency oracle)
  - `d462_corpus_tokens.npz`: `7c6363d9c28f18bb6860e624b3c5decc4fa2c75348e572715b4ab98cb4381061`
  - `d462_val_episodes.json`: `c3d97db9f3e654e98a35f0f6270dbcafe3f8134efd1d597fdd16d962ce7f3110`
  - `d462_ext_cal_holdout.json`: `9b4f50ec35d722eb11783ea521329a15f76a2a499f6402719e30dae15921f3a7`
  - `d462_train_lexicon.json`: `8006c535b3a469286b9b1ce3233b9a8f3b128302512be4433b0a7a89d0b6f1a0` (`243,835` words)
- **Pinned Upstream Git HEADs:**
  - `living-mind` (`v0.0.5-dev`, `29/29` normal + `29/29` `-O` `pytest`, `0` AST violations): `de936b933a1bee32be12dcd3285f9547e0e0fe8a`
  - `coherence-compression` (`FoldCoreArchive v0.2.2`): `7360afc65d4c542310e21cf5a8397f338065b765`
  - `foundation` (`main`, `2,650` Lean 4 nodes, `0 sorry`): `72740286da71621dde51ef7f86112c2b529a0358`

---

## 3. Pre-Registered `val_dev`-Tuned Constants (`VAL_DEV_TUNING_LOG.json`, 100% Exact Match)

All constants below were determined strictly on `val_dev` (`seeds 46201..46205`) and `ext_cal_holdout`, verified to pass **`14/14` gates** and **`6/6` positive primaries** on `val_dev`, and synced 1:1 into `d462_probes.py` prior to lock:

- **`L3-1`:** `VAL_TUNED_L31_C0_HBAR = 0.31` (`val_dev` best `0.44248`), `VAL_TUNED_L31_ARGMAX_THRESH = 0.39` (`val_dev` best `0.44476`), `VAL_TUNED_L31_MATCHED_ARGMAX_THRESH = 0.392` (midpoint of observed `C0` `max_abstain_h = 0.38683` and `min_lit_h = 0.39491`).
- **`L3-2`:** Fixed `VAL_TUNED_SCHMITT_THETA = 0.30`, `VAL_TUNED_SCHMITT_DELTA = 0.45` (zero test-time grid).
- **`L3-4` (Phase-2 Unseen-Page Generalization window, `turns 12..23`):**
  - `Val1D`: `peak = 0.95`; `Val2D`: `(0.95, 0.35)`; `Val3D`: `(0.95, 0.00, 0.65)`.
  - `Val_1EMA_c`: `(rho=0.70, th=0.0005, gd=0.65)`; `Val_1EMA_1gd`: `(0.70, 0.001, 0.65)`; `Val_1EMA_abs`: `(0.70, 0.0005, 0.65)`.
  - `Val_3Scalar_EMA`: `(w1=0.0, w2=0.0, w3=0.5, th=0.01, gd=0.78)`.
  - `ValTuned_PerPageTable`: `(rho=0.50, th=0.002)`; `ValTuned_VectorEMA_128D`: `(rho=0.99, th=0.10)`.
- **`L3-5`:** `VAL_TUNED_ONLINEDEDUP_THRESH = 0.54` (`val_dev` best `0.8750`).
- **`L3-6`:** `VAL_TUNED_L36_RIDGE_LAMBDA = 5.0` (`val_dev` best `0.1394`).
- **Full-Arm Physics Constants Disclosed:** `default_hom_h_bar_init_other_probes = 0.25`, `thought_n2_g_ground_midpoint = 0.91`, `thought_n2_d_confab_onset = 0.92`, `thought_n2_g_dir_midpoint = 0.14`, `pol_thresh = 3.18496` (analytical corpus-measure `q_w = 0.9940`, `override = None`), `ear_local_z2_gamma_scope = 0.22`, `corr_thresh = 0.45`, `open_shannon_floor = 6.75`, `cap_boost = 9.5`.
- **Offline Lexical Seeds Disclosed:** `polarity_minimal_pairs = 6`, `correlative_seed_tokens = 9`, `clause_junction_seed_tokens = 19`, `predicate_verb_seed_tokens = 33`, `noun_anchor_seed_tokens = 24`.

---

## 4. Confirmatory Design, Statistical Tests, & Exact Stopping Rule

- **Confirmatory Sample:** `n = 20` fresh sealed seeds **`46211..46230`** run exclusively on `d462_test_episodes_SEALED.json` AFTER `verify_prereg_lock(verify_sealed_file=True)`.
- **Primary Confirmatory Family (`6` Contrasts; Exact `2^20` DP Two-Sided Wilcoxon Signed-Rank + Holm–Bonferroni `p_holm < 0.05` AND `mean > 0`):**
  1. **`L3-1` (`L3_1_diff`):** Delayed 16-Stored + 8-Natural-OOD 4-Domain Synthesis (`comb24`): `FactoredSpectral_C0(h_bar=0.31)` vs `max[Unordered_NoPhaseClock, BlurredCap, Severed, OD_SlotDump]` (`ValTuned_ArgmaxKNN(0.39)` & `Matched_ArgmaxKNN(0.392)` reported candidly at parity).
  2. **`L3-2` (`L3_2_diff`):** Unified 5-Regime Hysteretic Bistability (Natural Keys + Blended R2/R4): `Persistent_C0` vs Best Non-Hysteretic Baseline (fixed `Schmitt_Trigger_kNN(0.30, 0.45)` at parity).
  3. **`L3-3` (`L3_3_diff`):** **ZERO-NOISE (`sigma = 0.00`)** 1-Factor Isolated Held-Out Unseen `$Z_2$` Polarity Mouth Transfer (`suppress_aff = False`): `Full_Z2` vs Capable `No_Z2_KeepNegInVSeq`.
  4. **`L3-4` (`L3_4_diff`):** Counterbalanced 100%-Domain-Symmetric 6-Sentence Unseen-Page Discredited-Dossier Directional 12D `SO(12)_self` (Phase-2 unseen-page utility, `8 × 12 = 96` unseen-page turns/seed) vs `max[ValTuned_PerPageTable, NoSelf, Val1D, Val2D, Val3D, Val1EMA_c, Val1EMA_1gd, Val1EMA_abs, Val3Scalar_EMA, SO11_Scramble, SO3x3x5_Rot, Always, 0.0]`.
  5. **`L3-5` (`L3_5_diff`):** Equal-Capacity `|clique| >= 3` Offline `C3` Sleep Sweep vs `max[StayAwake, StayAwake_ReadPool, ReadTime_Clique3_Pool, ValTuned_OnlineDedup(0.54)]`.
  6. **`L3-6` (`L3_6_diff`):** Post-Eviction Zipfian Correlated Cross-Article Bipartite Centered EP vs `max[Hebbian_1Step, EP_Off, RawCue, PostEvict_Recall]` (`Ridge_Offline(lambda=5.0)` reported at parity).
- **Secondary Family (`6` Contrasts; Exact `2^20` DP Wilcoxon + Benjamini–Hochberg FDR `q_bh`):** `S1` (`Full - NoSelf`), `S2` (`N=0` denoising), `S3` (cross-epoch Procrustes), `S4` (refractory loop suppression), `S5` (stored-16 GGS parity vs `ValTuned_ArgmaxKNN`), `S6` (dual-fact co-active synthesis coverage).
- **14 Pre-Registered Integrity & Physics Gates (`G1..G14`, ALL must PASS):** Identical formal criteria to `d461` (`G1..G14`: behavioral 3/3, `PoisonMKN4`, `R3` zero-diff & 100% parity, non-tautological improper-reflection live-THOUGHT Gate 18 `< 1e-12` + `60/60` parity + `0` wrong-frame, Procrustes `cos >= 0.70 & f1_diff >= 0.15`, `G9` sealed Ear `unseen_bal >= 0.85 & noncontr >= 0.70 & aff_spec >= 0.90 & comp >= 0.70`, `G10` `bpe < 0.02 & rep4 < 0.02`, `G11` `leak < 0.02 & copy6 < 0.10`, `G12` `L3_2 > 0.15 & L3_5_vs_oracle > 0.03`, `G13` `SO(12)` scramble/subrot/role_a/role_b/S1 coupling, `G14` source-blind OOS `Human >= 0.78`, `Shuffled <= 0.35`, `Human - Shuffled >= 0.45`, `Human - C0 >= 0.25`, `C0 > OD_SlotDump`).
- **Dual-Mode Determinism & Audit Stopping Rule:** `3-seed python3 == python3 -O` SHA-256 bit-parity on seeds `46211, 46212, 46213` must equal `True`. **`LANGUAGE-3: PASS`** may ONLY be claimed if **`6/6` primaries pass Holm–Bonferroni**, **`14/14` gates pass**, **`3-seed py == pyO == True`**, AND **parallel cold-start Read-Only Dual-Family R1 audits (`Claude Opus 5.5 xhigh` + fresh `Neon xhigh`) unanimously return `0B / 0M`**.

---

## 5. Exhaustive 18-Item Disclosed Discrete Structural Operations & Non-ODE Helpers

1. Deterministic greedy `np.argmax(e_total)` token readout over `50,257` continuous energies (`d462_voice.py`).
2. Offline `64`-cluster spherical assignment `np.argmax(x_syn @ centers_syn.T)` (`d462_atlas.py`).
3. Structural BPE-initial-space & punctuation validity masks (`d462_voice.py`).
4. Atomic intraword continuation phase-lock (`pending_cont_slot`, `-1e9` non-continuation mask when `cos >= 0.88` head matches, restricted to `self.is_lower_cont_mask`).
5. Discrete phase-bin advancement `while` loop (`cur_phase_bin`, `d462_voice.py`).
6. Period-token emission schedule (`step < 3`, `step < gen_limit - 4`, `step >= gen_limit - 3`).
7. Polarity realization window (`pol_debt > 0.1 and step <= 10`) and `prompt_has_neg` suppression gate (`d462_voice.py`).
8. Ear sentence-initial TitleCase-to-lowercase single-token fallback & atomic BPE word grouping (`d462_voice.py`).
9. Spherical-cap slot energy aggregation `np.max` over active content slots (`d462_voice.py`).
10. `C0` ignition threshold readout `a_mem >= c0_lit_threshold` (`0.25`, `living_mind/organism.py`).
11. Co-active page ordering `sorted(lit_indices)` and top-2 co-active page cap (`living_mind/organism.py`, `d462_voice.py`).
12. Working-memory `c_slot` first-match consumption loop (`living_mind/organism.py`).
13. Fast-memory corroboration-dedup best-slot scan & `100 * corrob + 0.01 * age` eviction (`living_mind/organism.py`).
14. Cold-archive deduplication threshold (`0.985`) and FoldCore radar top-k inhibition / familiarity floor (`living_mind/archive_dock.py`, `foldcore_vault.py`).
15. Offline greedy complete-linkage `|clique| >= 3` graph partitioning over the `O(D)`-invariant Gram matrix (`living_mind/archive_dock.py`).
16. Hard speech-action decision readout `g_speak >= 0.45` (`d462_probes.py`).
17. Working-oscillator refractory loop penalty (`r_ref`, `r_bi` — physical refractory mechanism driving `S4`).
18. Continuous local-scope `$Z_2$` polarity recurrence (`dz_w = p_w(1 - 2 r_neg) - r_neg c_w(1 - p_w)`, `gamma_scope = 0.22`, `d462_voice.py`).
