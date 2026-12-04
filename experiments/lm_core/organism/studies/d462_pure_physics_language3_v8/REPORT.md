# Stage S22 (`d462_pure_physics_language3_v8`) — Confirmatory Report

## Milestone Status
- **Stopping-Rule Verdict:** **`LANGUAGE-3: NOT MET (5/6 primaries, 12/14 gates; failed: G9_sealed_unseen_polarity_and_noncontraction_gate, G14_oos_human_vs_wordsalad_and_protosyntax_gate)`**

## 0. Front-Page Scope & Honest Proto-Syntactic Prose Disclaimer
> **IMPORTANT SCIENTIFIC SCOPE:** `FactoredSpectral_C0` is a zero-neural-network, zero-backpropagation, zero-MKN-4 pure-physics coupled-oscillator + low-rank spectral-manifold organism (`living-mind v0.0.5-dev`). Its generated utterances are **grounded proto-syntactic / telegraphic English continuations** (mean source-blind OOS `gram_fidelity = 0.335`, `syn_pmi = -0.11`, `ext_nll = 7.45`), **NOT** neural-LM-grade fluent prose (`Human_Reference` evaluated strictly out-of-sample by the exact same source-blind evaluator with zero self-whitelist and zero `src_nll` subtraction scores `gram_fidelity = 0.769`, `syn_pmi = +1.29`, `ext_nll = 6.69`; identical-bag-of-words `Shuffled_Human` scores `gram_fidelity = 0.241`, `syn_pmi = -0.24`). An uncherrypicked sample of `16/320` stored continuations (`2` first seeds × `8` prompts, `2` per domain) is archived verbatim in `SPEECH_GALLERY.md`. When `C0` abstains it emits clean silence `""`; false-positive OOD turns (fraction `1 - ood_silence`) still emit ungrounded continuations.

## 1. Honest Architectural, Parameter, Seed-List, `d460`-Informed Updates & Exhaustive Discrete-Ops Disclosure
- **Canonical Spine:** `living-mind v0.0.5-dev` (`UnifiedLivingMindOrganism`, zero body fork, bistable `$C^\infty$` Schmitt-trigger `C0`, **True Directional 12D `SO(12)_self` via Live `$O(128)`-Equivariant Stiefel Frame `U_oja` (`128 × 11`)**, complete-linkage `|clique| >= 3` offline `C3` sleep, true quadratic-cost bipartite Centered EP, `FoldCoreArchive v0.2.2` locked inside `PREREG_LOCK.json`).
- **Exact Parameter & `.npz` Accounting (`FactoredSpectral_C0`):** Factored Count-Based Low-Rank PMI-SVD + 64^3 Continuous Spectral Class-Trigram Grammar + Closed-Form 6-Pair Corpus-Measure (p_uni) Full Joint 640D Covariance (Σ_640) Fisher-LDA Polarity Dipole Orthogonalized to e_corr (0 Explicit Word N-Gram Count Tables) — **`35,757,411` live continuous parameters** + **`100,770` discrete/metadata elements** = **`35,858,181` total `.npz` elements** (`float32=35,738,402`, `float64=19,009`, `int/uint8=100,770`, `136.9 MiB` on disk). Zero neural nets, zero backprop, verified `0` explicit MKN-4 accesses (`PoisonMKN4 = True`).
- **Offline Lexical Seed Inventory (Explicitly Disclosed):** `polarity_minimal_pairs = 6`, `correlative_seed_tokens = 9`, `clause_junction_seed_tokens = 19`, `predicate_verb_seed_tokens = 33`, `noun_anchor_seed_tokens = 24`. Used offline during `d462_atlas.py` spectral axis construction (runtime lexical/token helpers are exhaustively listed in items 1–18 below).
- **Transparent Disclosure of `d460`/`d461`-Informed Updates:** Informed by frozen `d460` Dual-Family R1 audits (`Opus 5.5` 2B/2M/9m + `Neon` 0B/1M/5m) and frozen `d461` (`4/6` primaries, `12/14` gates, `LANGUAGE-3: NOT MET`), validated strictly on fresh `d462` non-sealed data (`ext_cal_holdout` + `val_dev`) prior to cryptographic lock on fresh `0`-overlap `d462_test_episodes_SEALED.json`: (a) `d462_atlas.py` upgrades the closed-form 6-pair Fisher-LDA polarity dipole from block-diagonal 4-block covariance to **exact Full Joint 640D Covariance (`Σ_640`, `0.50*mean_ev` ridge) + Joint 320D Left-Context (`Σ_320`)**, analytically whitening cross-block modal/pronoun correlations (`pol ⊥ corr`, `q_w = 0.9940`, ZERO extra lexical seeds, exact `$O(128) × O(192)` equivariance), (b) `L3-4` upgrades to **8-session 100%-domain-symmetric 6-sentence discredited-dossier unseen-page generalization** (`U[0..2]/R[0..2]` Phase-1 calibration → NEVER-SEEN `U[3..5]/R[3..5]` Phase-2 `96` unseen-page turns/seed, EVERY domain unreliable once in `Role A` and once in `Role B`, UNMODIFIED `living-mind v0.0.5-dev`), (c) `L3-1` symmetrically tunes BOTH `C0 h_bar` and `ValTuned_ArgmaxKNN` on `val_dev` (zero static 1-shot threshold overclaim), (d) `L3-3` primary is **zero-noise (`sigma = 0.00`)** with continuous local-scope `$Z_2$` ear and non-contraction `G9`, and (e) `d462_evaluators.py` uses strictly source-blind OOS `syn_pmi` validated on 0%-in-sample `ext_cal_holdout` AND `Shuffled_Human` (`G14`).
- **Exhaustive 18-Item Disclosed Discrete Structural Operations & Non-ODE Helpers:**
  1. Deterministic greedy `np.argmax(e_total)` token readout over `50,257` continuous energies (`d462_voice.py`).
  2. Offline `64`-cluster spherical assignment `np.argmax(x_syn @ centers_syn.T)` (`d462_atlas.py`).
  3. Structural BPE-initial-space & punctuation validity masks (`bpe_splice = 0.0031`, `markup_leak = 0.0000` are **structural mask invariants**).
  4. Atomic intraword continuation phase-lock (`pending_cont_slot`, `-1e9` non-continuation mask when `cos >= 0.88` head matches).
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
  17. Working-oscillator refractory loop penalty (`r_ref`, `r_bi` — designed physical refractory mechanism driving `S4`).
  18. Continuous local-scope `$Z_2$` polarity recurrence (`dz_w = p_w(1 - 2 r_neg) - r_neg c_w(1 - p_w)`, `gamma_scope = 0.22`, `d462_voice.py`).
- **Closed-Form 6-Pair `p_uni`-Weighted Full Joint 640D (`Σ_640`) Fisher-LDA Polarity Dipole (`pol ⊥ corr`, ZERO Optimization):** Diagnostic held-out unseen negation `AUC = 0.9714` across `28` unseen forms vs `30` affirmatives (20-draw Random-6-Pair `mean = 0.5452`, `max = 0.7536`).
- **Tikhonov-ZCA 12K-Anchor Procrustes `Q_rebase`:** Anchor cosine lifted `0.0425` → **`0.7638`**.
- **Zero-Overlap 5-Split Public Corpus:** 4 external public benchmark corpora ONLY (`gutenberg_fiction` 100% pure Gutenberg across all 5 book-disjoint splits; `val_dev = chesterton-brown + austen-sense`, `test_sealed = melville-moby_dick`, `ext_cal_holdout = chesterton-ball`); `0` prior `d457`–`d461` eval `doc_id` overlap; `0` doc/source overlap across all 10 split pairs; `0` word-8-gram, `0` strict alnum-8-gram, AND `0` BPE-8-gram overlap across all eval & `ext_cal_holdout` pairs.
- **Runtime & Dual-Mode Determinism:** `n = 20` fresh sealed seeds (`46211..46230`), runtime `1632.7s`, 3-seed `python3 == python3 -O` bit-parity (`46211..46213`) = **`True`** (`f4d78c7e547c1404...`, `81bf13cb75eac279...`, `f033caaa6a62cde2...`).

## 2. Primary Confirmatory Contrasts (Exact `2^20` DP Wilcoxon + Holm–Bonferroni)

| ID | Contrast | Mean Δ | SD | Pos/Neg/Tie | Exact `p` | `p_holm` | Pass |
|---|---|---:|---:|---:|---:|---:|---|
| `L3-1` | Delayed 16-Stored + 8-Natural-OOD 4-Domain Synthesis Apparatus Necessity (`comb24`: FactoredSpectral_C0 vs max[Unordered_NoPhaseClock, BlurredCap, Severed, OD_SlotDump]; ValTuned_ArgmaxKNN & Matched_ArgmaxKNN reported candidly at parity) | `+0.0363` | `0.0341` | `17/3/0` | `2.613e-04` | `7.839e-04` | PASS |
| `L3-2` | Unified 5-Regime Hysteretic Bistability (Natural Keys + Blended R2/R4: Persistent_C0 vs Best Non-Hysteretic Baseline; fixed Schmitt_Trigger_kNN(0.30, 0.45) at parity) | `+0.2000` | `0.0000` | `20/0/0` | `1.907e-06` | `1.144e-05` | PASS |
| `L3-3` | ZERO-NOISE 1-Factor Isolated Held-Out Unseen Z_2 Polarity Mouth Transfer (sigma=0.00, NoAffSuppress: Full_Z2 vs Capable No_Z2_KeepNegInVSeq) | `+0.0375` | `0.0916` | `11/6/3` | `1.016e-01` | `1.016e-01` | FAIL |
| `L3-4` | Counterbalanced Unseen-Page Discredited-Dossier Directional 12D SO(12)_self vs max[ValTuned_PerPageTable, NoSelf, Val1D, Val2D, Val3D, Val1EMA_c, Val1EMA_1gd, Val1EMA_abs, Val3Scalar_EMA, SO11_Scramble, SO3x3x5_Rot, Always, 0] | `+0.0896` | `0.1140` | `16/4/0` | `2.989e-03` | `5.978e-03` | PASS |
| `L3-5` | Equal-Capacity |clique|>=3 Offline C3 Sleep Sweep vs max[StayAwake, StayAwake_ReadPool, ReadTime_Clique3_Pool, ValTuned_OnlineDedup] | `+0.0744` | `0.0271` | `20/0/0` | `1.907e-06` | `1.144e-05` | PASS |
| `L3-6` | Post-Eviction Zipfian Correlated Cross-Article Bipartite Centered EP vs max[Hebbian_1Step, EP_Off, RawCue, PostEvict_Recall] | `+0.0383` | `0.0286` | `18/2/0` | `2.670e-05` | `1.068e-04` | PASS |

## 3. Secondary Contrasts (BH-FDR)

| ID | Contrast | Mean Δ | Pos/Neg/Tie | Exact `p` | `q_bh` |
|---|---|---:|---:|---:|---:|
| `S1` | Exact Isolated Directional SO(12)_self Ablation Gain (Full_12D_SO12 vs NoSelf disable_self_gate=True) | `+0.5833` | `20/0/0` | `1.907e-06` | `2.861e-06` |
| `S2` | Pure N=0 Chatter Denoising Gain (Sleep_C3 vs max[StayAwake, ReadPool, ValTuned_OnlineDedup] at N=0) | `+0.0680` | `20/0/0` | `1.907e-06` | `2.861e-06` |
| `S3` | Causal Cross-Epoch Tikhonov-ZCA Procrustes Amnesia-Prevention (Rebased_Q F1 - Unaligned_NoQ F1) | `+0.2170` | `20/0/0` | `1.907e-06` | `2.861e-06` |
| `S4` | Vocal-Tract Working-Oscillator Refractory Loop Suppression (VocalOnly_NoOsc rep4 - FactoredSpectral_C0 rep4) | `+0.4846` | `20/0/0` | `1.907e-06` | `2.861e-06` |
| `S5` | Single-Shot Stored-16 Recall Parity Trade-off (FactoredSpectral_C0 vs ValTuned_ArgmaxKNN on stored-only GGS) | `-0.0022` | `1/4/15` | `1.250e-01` | `1.250e-01` |
| `S6` | Generated Dual-Fact Co-Active Synthesis Coverage (C0 Type II gen min_cov - Argmax Type II gen min_cov; structural for single-page Argmax) | `+0.2944` | `12/0/8` | `4.883e-04` | `5.859e-04` |

## 4. Key Arm Means & Honest Benchmarks (All `n = 20` Sealed Seeds)
- **`L3-1` Delayed 16-Stored + 8-OOD Synthesis (`comb24`):** **`FactoredSpectral_C0(h_bar=0.31) = 0.4419`** (stored-16 `GGS = 0.2222`, OOD-8 silence = `0.8812`) vs physical ablations: `Unordered_NoPhaseClock = 0.3996`, `BlurredCap = 0.2938`, `OD_SlotDump = 0.3705` (stored `GGS = 0.2120`), `Severed = 0.0000`; Candid discrete-argmax parity references: `ValTuned_ArgmaxKNN(th=0.390) = 0.4413` (stored `GGS = 0.2244`, OOD = `0.8750`, `C0 - ValArgmax = +0.0006`), `Matched_ArgmaxKNN(th=0.392) = 0.4433` (`C0 - Matched = -0.0015`); Reference upper bounds: `Hybrid_DisclosedMKN4 = 0.5281`, R3-violating `Verbatim_kNN_Recite = 0.4466`.
- **`L3-1` Source-Blind OOS Evaluator (`G14` 4-Tier Discriminator, ZERO self-whitelist & ZERO `src_nll` subtraction):** **`Human_Reference gram_fidelity = 0.7690`** (`syn_pmi=+1.290`, `bpe=0.0312`, `clash=0.0469`, `bloat=0.0031`) vs **`Shuffled_Human = 0.2405`** (`syn_pmi=-0.240`, gap `+0.5284`!), **`FactoredSpectral_C0 = 0.3354`** (`syn_pmi=-0.105`, human gap `+0.4336`), `OD_SlotDump = 0.2810`; Stored-16 `ext_nll = 7.454` vs `Human_Reference ext_nll = 6.688` (mean per-item `|gen_nll - src_nll| = 1.814`); `bpe_splice = 0.0031` (mask invariant), `dbl_verb = 0.1219`, `syntax_clash = 0.1812`, `bloat = 0.4906`, `dangling = 0.1938`, `markup_leak = 0.0000` (mask invariant), `rep4 = 0.0010` (refractory oscillator vs `VocalOnly_NoOsc = 0.4856`), `copy6 = 0.0100`.
- **`L3-2` Unified 5-Regime Hysteretic Bistability (Natural Keys + Blended R2/R4 Cues; deterministic structural hysteresis separation `SD=0`):** `Persistent_C0 = 1.0000` matches fixed preregistered **`Schmitt_Trigger_kNN(0.30, 0.45) = 1.0000`** (`diff = +0.0000`) smoothly with zero `argmax`, while beating ALL non-hysteretic baselines: `Oracle_EMA_RelMargin = 0.8000`, `Oracle_Thresh = 0.8000`, `RelMargin = 0.8000`, `Argmax = 0.6000`, `Oracle_Softmax = 0.6000`, `Oracle_EMA_Softmax = 0.6000`; Dual generated `min_cov` (`S6`, structural for single-page `Argmax`): `C0 = 0.2944` vs `Argmax = 0.0000`.
- **`L3-3` ZERO-NOISE 1-Factor Isolated Held-Out Unseen `$Z_2$` Polarity (Continuous Local-Scope Recurrence):** Sealed-corpus Ear `unseen_rec = 0.7937`, **non-contraction (`no 't`) unseen recall = `0.6667`** (`pool=48`), `seed6_rec = 0.9625`, `aff_spec = 0.8521`, **`unseen_bal = 0.8229`**, **sealed-corpus compositional-affirmative spec = `0.8000`** (`n=10`); Diagnostic static 24-item probes = `0.7083`. **Primary ZERO-NOISE Mouth (`sigma = 0.00`, `suppress_aff=False`):** `Full_Z2 = 0.8750` (`neg=0.9250`, `aff=0.8250`) vs capable `No_Z2_KeepNegInVSeq = 0.8375` (`neg=0.7083`, `aff=0.9667`); Secondary noise sensitivity: `Iso128D_sigma0.72` `Full=0.7917` vs `NoZ2=0.5667` (`diff=+0.2250`), `Scalar_sigma_pol=0.35 = 0.7646`, `WithAffSuppress = 0.8208`.
- **`L3-4` Counterbalanced 100%-Domain-Symmetric 6-Sentence Unseen-Page Discredited-Dossier Directional 12D `SO(12)_self` (`(+1, 0, -2)` Phase-2 unseen-page generalization utility over `8 × 12 = 96` unseen-page turns/seed after 12-turn Phase-1 causal calibration; all-24-turn diagnostic `Full = +0.1932` vs `NoSelf = -0.0594`):** **`Full_12D_SO12 = +0.0927`** (**Role A = `+0.1333`**, **Role B = `+0.0521`**, Phase-2 unseen `risk_dir(U)=0.341` vs `risk_dir(R)=0.131`, `flips=70.30`, `||s_self[2:]||=0.573`) vs **`ValTuned_PerPageTable = -0.4740`** (Opus B2 comparator — zero unseen-page transfer!), `NoSelf = -0.4906`, `ValTuned_1EMA_c = -0.0010`, `ValTuned_1EMA_1gd = -0.0031`, `ValTuned_1EMA_abs = -0.4328`, `ValTuned_3Scalar_EMA = +0.0000`, `ValTuned_3D = -0.0156`, `ValTuned_2D = -0.0125`, `ValTuned_1D = -0.0156`, `AlwaysAssert = -0.5062`; Causal orientation readout checks (`G13`): `Equatorial_SO11_Scramble (3-draw) = -0.4016` (`max|Δg_speak| = 0.8807`), Within-Subspace `SO(3)×SO(3)×SO(5)` Rotation (3-draw) = `-0.4005` (`max|Δg_speak| = 0.8818`); Candid `10.7×`-larger 128D unconstrained continuous-state reference: **`ValTuned_VectorEMA_128D = +0.1563`**; Per-session diagnostic oracles: `Oracle_PerPageTable = -0.4724`, `Oracle_1EMA_c = +0.0156`, `Oracle_3D = +0.0146`.
- **`L3-5` Equal-Capacity `|clique| >= 3` Offline `C3` Sleep (Wave 26 Thm 5b engineered cosine band `[0.48, 0.78]` + `100*corrob` eviction priority):** `Sleep_C3 = 0.9576` (`ab_clean=1.0000`, `c_n0=0.9151`, `c_n24=0.9151`) vs `ReadTime_Clique3_Pool = 0.8556`, `StayAwake = 0.8046`, `StayAwake_ReadPool = 0.7377`, `ValTuned_OnlineDedup = 0.8798`, AND per-seed **`Oracle_OnlineDedup = 0.8922`** (`diff vs Oracle = +0.0654`).
- **`L3-6` Post-Eviction Zipfian Correlated Bipartite Centered EP (local fixed-point delta-rule equivalent `cos ~ 0.999`) & Cross-Epoch Procrustes:** `Bipartite_Centered_EP = +0.1359` vs `Hebbian_1Step = +0.0951` (`diff = +0.0408`), val-tuned offline `Ridge_Offline(lambda=5) = +0.1282` (`diff = +0.0077`, parity), `EP_Off = +0.0000`, `RawCue_Identity = +0.0020`, `PostEvict_Recall = +0.0047`; Cross-epoch `Rebased_Q cos = 0.8095` (`F1 = 0.2170`) vs `Unaligned_NoQ cos = 0.1268` (`F1 = 0.0000`).

## 5. Integrity & Physics Gates (`G1..G14`)
- **Non-Tautological Gate 18 (TRUE Improper Reflections `det(Q128) = det(Q192) = -1`, From-Scratch Independent Ingestion + Live `update_homeostat_and_thought=True`):** `max_stored_vec/W_ep/U_oja_err = 1.110e-15` (`mean = 8.112e-16`), `max_hraw_err = 3.331e-16`, `max_sself_err = 1.435e-14`, `max_gspeak_err = 1.776e-15`, `nat_parity = 60/60`, `nonabstain_parity = 58/58`, `wrong_frame_nonabstain_parity = 0/58`, `wrong_frame_ignited = 0/58`.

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
| `G13_so12_directional_causal_coupling` | PASS |
| `G14_oos_human_vs_wordsalad_and_protosyntax_gate` | FAIL |
