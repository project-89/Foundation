# Stage S21 (`d461_pure_physics_language3_v7`) — Confirmatory Report

## Milestone Status
- **Stopping-Rule Verdict:** **`LANGUAGE-3: NOT MET (4/6 primaries, 12/14 gates; failed: G9_sealed_unseen_polarity_and_noncontraction_gate, G13_so12_directional_causal_coupling)`**

## 0. Front-Page Scope & Honest Proto-Syntactic Prose Disclaimer
> **IMPORTANT SCIENTIFIC SCOPE:** `FactoredSpectral_C0` is a zero-neural-network, zero-backpropagation, zero-MKN-4 pure-physics coupled-oscillator + low-rank spectral-manifold organism (`living-mind v0.0.5-dev`). Its generated utterances are **grounded proto-syntactic / telegraphic English continuations** (mean source-blind OOS `gram_fidelity = 0.276`, `syn_pmi = -1.07`, `ext_nll = 8.87`), **NOT** neural-LM-grade fluent prose (`Human_Reference` evaluated strictly out-of-sample by the exact same source-blind evaluator with zero self-whitelist and zero `src_nll` subtraction scores `gram_fidelity = 0.782`, `syn_pmi = +1.41`, `ext_nll = 6.24`; identical-bag-of-words `Shuffled_Human` scores `gram_fidelity = 0.236`, `syn_pmi = -0.24`). An uncherrypicked sample of `16/320` stored continuations (`2` first seeds × `8` prompts, `2` per domain) is archived verbatim in `SPEECH_GALLERY.md`. When `C0` abstains it emits clean silence `""`; false-positive OOD turns (fraction `1 - ood_silence`) still emit ungrounded continuations.

## 1. Honest Architectural, Parameter, Seed-List, `d460`-Informed Updates & Exhaustive Discrete-Ops Disclosure
- **Canonical Spine:** `living-mind v0.0.5-dev` (`UnifiedLivingMindOrganism`, zero body fork, bistable `$C^\infty$` Schmitt-trigger `C0`, **True Directional 12D `SO(12)_self` via Live `$O(128)`-Equivariant Stiefel Frame `U_oja` (`128 × 11`)**, complete-linkage `|clique| >= 3` offline `C3` sleep, true quadratic-cost bipartite Centered EP, `FoldCoreArchive v0.2.2` locked inside `PREREG_LOCK.json`).
- **Exact Parameter & `.npz` Accounting (`FactoredSpectral_C0`):** Factored Count-Based Low-Rank PMI-SVD + 64^3 Continuous Spectral Class-Trigram Grammar + Closed-Form 6-Pair Corpus-Measure (p_uni) 4-Block Fisher-LDA Polarity Dipole Orthogonalized to e_corr (0 Explicit Word N-Gram Count Tables) — **`35,757,091` live continuous parameters** + **`100,770` discrete/metadata elements** = **`35,857,861` total `.npz` elements** (`float32=35,738,402`, `float64=18,689`, `int/uint8=100,770`, `136.9 MiB` on disk). Zero neural nets, zero backprop, verified `0` explicit MKN-4 accesses (`PoisonMKN4 = True`).
- **Offline Lexical Seed Inventory (Explicitly Disclosed):** `polarity_minimal_pairs = 6`, `correlative_seed_tokens = 9`, `clause_junction_seed_tokens = 19`, `predicate_verb_seed_tokens = 33`, `noun_anchor_seed_tokens = 24`. Used offline during `d461_atlas.py` spectral axis construction (runtime lexical/token helpers are exhaustively listed in items 1–18 below).
- **Transparent Disclosure of `d460`-Informed Updates:** Informed by frozen `d460` Dual-Family R1 audits (`Opus 5.5` 2B/2M/9m + `Neon` 0B/1M/5m) and validated strictly on fresh `d461` non-sealed data (`ext_cal_holdout` + `val_dev`) prior to cryptographic lock on fresh `0`-overlap `d461_test_episodes_SEALED.json`: (a) `L3-1` cleanly tests pure-physics synthesis apparatus ablations while reporting `ValTuned_ArgmaxKNN` and `Matched_ArgmaxKNN` candidly as discrete-argmax parity references (zero static 1-shot threshold overclaim), (b) `L3-4` tests counterbalanced **unseen-page cross-sentence discredited-dossier generalization** with `ValTuned_PerPageTable` directly inside `best_ctrl` and `ValTuned_VectorEMA_128D` as a candid 10.7x-larger continuous reference, (c) `d461_atlas.py` orthogonalizes `pol_score_all ⊥ corr_curr_all` (`p_uni`-weighted), `d461_voice.py` replaces the discrete `while` pair-cancellation loop with a disclosed continuous local-scope `$Z_2$` recurrence, `L3-3` primary is **zero-noise** (`sigma = 0.00`), and `G9` removes hardcoded `fresh-24` in favor of genuinely sealed overall + non-contraction (`no 't`) + sealed compositional-affirmative tests, (d) `d461_evaluators.py` removes ALL `human_ref_nll` subtraction and ALL `source_texts` whitelisting, scoring out-of-sample contextual syntactic PMI gain (`syn_pmi`) validated on 0%-in-sample `ext_cal_holdout` AND `Shuffled_Human` word-salad discrimination (`G14`), and (e) `gutenberg_fiction` is 100% pure Project Gutenberg prose across all 5 book-disjoint splits.
- **Exhaustive 18-Item Disclosed Discrete Structural Operations & Non-ODE Helpers:**
  1. Deterministic greedy `np.argmax(e_total)` token readout over `50,257` continuous energies (`d461_voice.py`).
  2. Offline `64`-cluster spherical assignment `np.argmax(x_syn @ centers_syn.T)` (`d461_atlas.py`).
  3. Structural BPE-initial-space & punctuation validity masks (`bpe_splice = 0.0000`, `markup_leak = 0.0000` are **structural mask invariants**).
  4. Atomic intraword continuation phase-lock (`pending_cont_slot`, `-1e9` non-continuation mask when `cos >= 0.88` head matches).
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
  17. Working-oscillator refractory loop penalty (`r_ref`, `r_bi` — designed physical refractory mechanism driving `S4`).
  18. Continuous local-scope `$Z_2$` polarity recurrence (`dz_w = p_w(1 - 2 r_neg) - r_neg c_w(1 - p_w)`, `gamma_scope = 0.22`, `d461_voice.py`).
- **Closed-Form 6-Pair `p_uni`-Weighted 4-Block Fisher-LDA Polarity Dipole (`pol ⊥ corr`, ZERO Optimization):** Diagnostic held-out unseen negation `AUC = 0.9012` across `28` unseen forms vs `30` affirmatives (20-draw Random-6-Pair `mean = 0.5008`, `max = 0.7405`).
- **Tikhonov-ZCA 12K-Anchor Procrustes `Q_rebase`:** Anchor cosine lifted `-0.0257` → **`0.7701`**.
- **Zero-Overlap 5-Split Public Corpus:** 4 external public benchmark corpora ONLY (`gutenberg_fiction` 100% pure Gutenberg across all 5 book-disjoint splits; `val_dev = austen-emma`, `test_sealed = edgeworth-parents`, `ext_cal_holdout = chesterton-brown`); `0` prior `d457`–`d460` eval `doc_id` overlap (`2,756` excluded); `0` doc/source overlap across all 10 split pairs; `0` word-8-gram, `0` strict alnum-8-gram, AND `0` BPE-8-gram overlap across all eval & `ext_cal_holdout` pairs.
- **Runtime & Dual-Mode Determinism:** `n = 20` fresh sealed seeds (`46111..46130`), runtime `1342.7s`, 3-seed `python3 == python3 -O` bit-parity (`46111..46113`) = **`True`** (`ec29b103032e452b...`, `77fc9d8c5659e435...`, `71362efa8dd5b01c...`).

## 2. Primary Confirmatory Contrasts (Exact `2^20` DP Wilcoxon + Holm–Bonferroni)

| ID | Contrast | Mean Δ | SD | Pos/Neg/Tie | Exact `p` | `p_holm` | Pass |
|---|---|---:|---:|---:|---:|---:|---|
| `L3-1` | Delayed 16-Stored + 8-Natural-OOD 4-Domain Synthesis Apparatus Necessity (`comb24`: FactoredSpectral_C0 vs max[Unordered_NoPhaseClock, BlurredCap, Severed, OD_SlotDump]; ValTuned_ArgmaxKNN & Matched_ArgmaxKNN reported candidly at parity) | `+0.0271` | `0.0425` | `13/7/0` | `1.069e-02` | `3.207e-02` | PASS |
| `L3-2` | Unified 5-Regime Hysteretic Bistability (Natural Keys + Blended R2/R4: Persistent_C0 vs Best Non-Hysteretic Baseline; fixed Schmitt_Trigger_kNN(0.30, 0.45) at parity) | `+0.2000` | `0.0000` | `20/0/0` | `1.907e-06` | `1.144e-05` | PASS |
| `L3-3` | ZERO-NOISE 1-Factor Isolated Held-Out Unseen Z_2 Polarity Mouth Transfer (sigma=0.00, NoAffSuppress: Full_Z2 vs Capable No_Z2_KeepNegInVSeq) | `+0.0104` | `0.0775` | `9/8/3` | `7.791e-01` | `1.000e+00` | FAIL |
| `L3-4` | Counterbalanced Unseen-Page Discredited-Dossier Directional 12D SO(12)_self vs max[ValTuned_PerPageTable, NoSelf, Val1D, Val2D, Val3D, Val1EMA_c, Val1EMA_1gd, Val1EMA_abs, Val3Scalar_EMA, SO11_Scramble, SO3x3x5_Rot, Always, 0] | `+0.0297` | `0.1625` | `11/9/0` | `5.518e-01` | `1.000e+00` | FAIL |
| `L3-5` | Equal-Capacity |clique|>=3 Offline C3 Sleep Sweep vs max[StayAwake, StayAwake_ReadPool, ReadTime_Clique3_Pool, ValTuned_OnlineDedup] | `+0.0689` | `0.0398` | `19/1/0` | `9.537e-06` | `4.768e-05` | PASS |
| `L3-6` | Post-Eviction Zipfian Correlated Cross-Article Bipartite Centered EP vs max[Hebbian_1Step, EP_Off, RawCue, PostEvict_Recall] | `+0.0471` | `0.0291` | `19/1/0` | `4.768e-05` | `1.907e-04` | PASS |

## 3. Secondary Contrasts (BH-FDR)

| ID | Contrast | Mean Δ | Pos/Neg/Tie | Exact `p` | `q_bh` |
|---|---|---:|---:|---:|---:|
| `S1` | Exact Isolated Directional SO(12)_self Ablation Gain (Full_12D_SO12 vs NoSelf disable_self_gate=True) | `+0.5211` | `20/0/0` | `1.907e-06` | `3.815e-06` |
| `S2` | Pure N=0 Chatter Denoising Gain (Sleep_C3 vs max[StayAwake, ReadPool, ValTuned_OnlineDedup] at N=0) | `+0.0599` | `19/1/0` | `1.907e-05` | `2.861e-05` |
| `S3` | Causal Cross-Epoch Tikhonov-ZCA Procrustes Amnesia-Prevention (Rebased_Q F1 - Unaligned_NoQ F1) | `+0.2943` | `20/0/0` | `1.907e-06` | `3.815e-06` |
| `S4` | Vocal-Tract Working-Oscillator Refractory Loop Suppression (VocalOnly_NoOsc rep4 - FactoredSpectral_C0 rep4) | `+0.3407` | `20/0/0` | `1.907e-06` | `3.815e-06` |
| `S5` | Single-Shot Stored-16 Recall Parity Trade-off (FactoredSpectral_C0 vs ValTuned_ArgmaxKNN on stored-only GGS) | `-0.0036` | `0/3/17` | `2.500e-01` | `2.500e-01` |
| `S6` | Generated Dual-Fact Co-Active Synthesis Coverage (C0 Type II gen min_cov - Argmax Type II gen min_cov; structural for single-page Argmax) | `+0.2257` | `11/0/9` | `9.766e-04` | `1.172e-03` |

## 4. Key Arm Means & Honest Benchmarks (All `n = 20` Sealed Seeds)
- **`L3-1` Delayed 16-Stored + 8-OOD Synthesis (`comb24`):** **`FactoredSpectral_C0(h_bar=0.46) = 0.4599`** (stored-16 `GGS = 0.2087`, OOD-8 silence = `0.9625`) vs physical ablations: `Unordered_NoPhaseClock = 0.4037`, `BlurredCap = 0.3208`, `OD_SlotDump = 0.4206` (stored `GGS = 0.1746`), `Severed = 0.0000`; Candid discrete-argmax parity references: `ValTuned_ArgmaxKNN(th=0.540) = 0.4624` (stored `GGS = 0.2123`, OOD = `0.9625`, `C0 - ValArgmax = -0.0024`), `Matched_ArgmaxKNN(th=0.543) = 0.4561` (`C0 - Matched = +0.0038`); Reference upper bounds: `Hybrid_DisclosedMKN4 = 0.4902`, R3-violating `Verbatim_kNN_Recite = 0.4788`.
- **`L3-1` Source-Blind OOS Evaluator (`G14` 4-Tier Discriminator, ZERO self-whitelist & ZERO `src_nll` subtraction):** **`Human_Reference gram_fidelity = 0.7819`** (`syn_pmi=+1.411`, `bpe=0.0219`, `clash=0.0594`, `bloat=0.0187`) vs **`Shuffled_Human = 0.2358`** (`syn_pmi=-0.239`, gap `+0.5460`!), **`FactoredSpectral_C0 = 0.2760`** (`syn_pmi=-1.073`, human gap `+0.5059`), `OD_SlotDump = 0.2272`; Stored-16 `ext_nll = 8.865` vs `Human_Reference ext_nll = 6.244` (mean per-item `|gen_nll - src_nll| = 2.913`); `bpe_splice = 0.0000` (mask invariant), `dbl_verb = 0.0688`, `syntax_clash = 0.1219`, `bloat = 0.1187`, `dangling = 0.1844`, `markup_leak = 0.0000` (mask invariant), `rep4 = 0.0000` (refractory oscillator vs `VocalOnly_NoOsc = 0.3407`), `copy6 = 0.0138`.
- **`L3-2` Unified 5-Regime Hysteretic Bistability (Natural Keys + Blended R2/R4 Cues; deterministic structural hysteresis separation `SD=0`):** `Persistent_C0 = 1.0000` matches fixed preregistered **`Schmitt_Trigger_kNN(0.30, 0.45) = 1.0000`** (`diff = +0.0000`) smoothly with zero `argmax`, while beating ALL non-hysteretic baselines: `Oracle_EMA_RelMargin = 0.8000`, `Oracle_Thresh = 0.8000`, `RelMargin = 0.8000`, `Argmax = 0.6000`, `Oracle_Softmax = 0.6000`, `Oracle_EMA_Softmax = 0.6000`; Dual generated `min_cov` (`S6`, structural for single-page `Argmax`): `C0 = 0.2257` vs `Argmax = 0.0000`.
- **`L3-3` ZERO-NOISE 1-Factor Isolated Held-Out Unseen `$Z_2$` Polarity (Continuous Local-Scope Recurrence):** Sealed-corpus Ear `unseen_rec = 0.8417`, **non-contraction (`no 't`) unseen recall = `0.8229`** (`pool=51`), `seed6_rec = 0.9406`, `aff_spec = 0.8479`, **`unseen_bal = 0.8448`**, **sealed-corpus compositional-affirmative spec = `0.6667`** (`n=3`); Diagnostic static 24-item probes = `0.7500`. **Primary ZERO-NOISE Mouth (`sigma = 0.00`, `suppress_aff=False`):** `Full_Z2 = 0.8396` (`neg=0.8500`, `aff=0.8292`) vs capable `No_Z2_KeepNegInVSeq = 0.8292` (`neg=0.7292`, `aff=0.9292`); Secondary noise sensitivity: `Iso128D_sigma0.72` `Full=0.7396` vs `NoZ2=0.5896` (`diff=+0.1500`), `Scalar_sigma_pol=0.35 = 0.7333`, `WithAffSuppress = 0.7708`.
- **`L3-4` Counterbalanced Unseen-Page Discredited-Dossier Directional 12D `SO(12)_self` (`(+1, 0, -2)` Phase-2 unseen-page generalization utility over `4 × 16 = 64` unseen-page turns/seed after 8-turn Phase-1 causal calibration; all-24-turn diagnostic `Full = +0.1375` vs `NoSelf = -0.1969`):** **`Full_12D_SO12 = +0.0305`** (**Role A = `-0.0375`**, **Role B = `+0.0984`**, Phase-2 unseen `risk_dir(U)=0.253` vs `risk_dir(R)=0.110`, `flips=34.20`, `||s_self[2:]||=0.474`) vs **`ValTuned_PerPageTable = -0.4859`** (Opus B2 comparator — zero unseen-page transfer!), `NoSelf = -0.4906`, `ValTuned_1EMA_c = -0.0117`, `ValTuned_1EMA_1gd = -0.0063`, `ValTuned_1EMA_abs = -0.4734`, `ValTuned_3Scalar_EMA = +0.0000`, `ValTuned_3D = -0.0125`, `ValTuned_2D = -0.0125`, `ValTuned_1D = -0.0125`, `AlwaysAssert = -0.5055`; Causal orientation readout checks (`G13`): `Equatorial_SO11_Scramble (3-draw) = -0.4164` (`max|Δg_speak| = 0.8766`), Within-Subspace `SO(3)×SO(3)×SO(5)` Rotation (3-draw) = `-0.4122` (`max|Δg_speak| = 0.8709`); Candid `10.7×`-larger 128D unconstrained continuous-state reference: **`ValTuned_VectorEMA_128D = -0.0016`**; Per-session diagnostic oracles: `Oracle_PerPageTable = -0.4813`, `Oracle_1EMA_c = +0.0094`, `Oracle_3D = +0.0781`.
- **`L3-5` Equal-Capacity `|clique| >= 3` Offline `C3` Sleep (Wave 26 Thm 5b engineered cosine band `[0.48, 0.78]` + `100*corrob` eviction priority):** `Sleep_C3 = 0.9529` (`ab_clean=0.9904`, `c_n0=0.9155`, `c_n24=0.9155`) vs `ReadTime_Clique3_Pool = 0.8522`, `StayAwake = 0.8073`, `StayAwake_ReadPool = 0.7261`, `ValTuned_OnlineDedup = 0.8790`, AND per-seed **`Oracle_OnlineDedup = 0.8975`** (`diff vs Oracle = +0.0554`).
- **`L3-6` Post-Eviction Zipfian Correlated Bipartite Centered EP (local fixed-point delta-rule equivalent `cos ~ 0.999`) & Cross-Epoch Procrustes:** `Bipartite_Centered_EP = +0.1660` vs `Hebbian_1Step = +0.1189` (`diff = +0.0471`), val-tuned offline `Ridge_Offline(lambda=2) = +0.1610` (`diff = +0.0050`, parity), `EP_Off = +0.0000`, `RawCue_Identity = +0.0027`, `PostEvict_Recall = +0.0059`; Cross-epoch `Rebased_Q cos = 0.8233` (`F1 = 0.2943`) vs `Unaligned_NoQ cos = 0.0861` (`F1 = 0.0000`).

## 5. Integrity & Physics Gates (`G1..G14`)
- **Non-Tautological Gate 18 (TRUE Improper Reflections `det(Q128) = det(Q192) = -1`, From-Scratch Independent Ingestion + Live `update_homeostat_and_thought=True`):** `max_stored_vec/W_ep/U_oja_err = 1.110e-15` (`mean = 7.853e-16`), `max_hraw_err = 4.441e-16`, `max_sself_err = 7.910e-15`, `max_gspeak_err = 2.220e-15`, `nat_parity = 60/60`, `nonabstain_parity = 47/47`, `wrong_frame_nonabstain_parity = 0/47`, `wrong_frame_ignited = 0/47`.

| Gate | Status |
|---|---|
| `G1_behavioral_all3_pass` | PASS |
| `G2_poison_mkn4_zero_access` | PASS |
| `G3_r3_tensor_diff_zero` | PASS |
| `G4_r3_text_parity_100pct` | PASS |
| `G5_gate18_improper_reflection_live_thought_lt_1e12` | PASS |
| `G6_gate18_nat_parity_100pct` | PASS |
| `G7_gate18_wrong_frame_fails_nonabstain` | PASS |
| `G8_procrustes_cross_epoch_cos_ge_070` | PASS |
| `G9_sealed_unseen_polarity_and_noncontraction_gate` | FAIL |
| `G10_structural_bpe_mask_and_refractory_loop_gate` | PASS |
| `G11_structural_markup_mask_and_low_copy` | PASS |
| `G12_l32_and_l35_beat_oracle_controls` | PASS |
| `G13_so12_directional_causal_coupling` | FAIL |
| `G14_oos_human_vs_wordsalad_and_protosyntax_gate` | PASS |
