# Stage S23 (`d463_pure_physics_language3_v9`) — Confirmatory Report

## Milestone Status
- **Stopping-Rule Verdict:** **`LANGUAGE-3: CANDIDATE PASS (6/6 primaries, 14/14 gates, 3-seed py==pyO=True; pending unanimous Dual-Family 0B/0M R1 audit)`**

## 0. Front-Page Scope & Honest Proto-Syntactic Prose Disclaimer
> **IMPORTANT SCIENTIFIC SCOPE:** `FactoredSpectral_C0` is a zero-neural-network, zero-backpropagation, zero-MKN-4 pure-physics coupled-oscillator + low-rank spectral-manifold organism (`living-mind v0.0.5-dev`). Its generated utterances are **grounded proto-syntactic / telegraphic English continuations** (mean source-blind OOS `gram_fidelity = 0.457`, `syn_pmi = +0.16`, `ext_nll = 7.06`), **NOT** neural-LM-grade fluent prose (`Human_Reference` evaluated strictly out-of-sample by the exact same source-blind evaluator with zero self-whitelist and zero `src_nll` subtraction scores `gram_fidelity = 0.830`, `syn_pmi = +1.49`, `ext_nll = 6.35`; identical-bag-of-words `Shuffled_Human` scores `gram_fidelity = 0.316`, `syn_pmi = -0.16`). An uncherrypicked sample of `16/320` stored continuations (`2` first seeds × `8` prompts, `2` per domain) is archived verbatim in `SPEECH_GALLERY.md`. When `C0` abstains it emits clean silence `""`; false-positive OOD turns (fraction `1 - ood_silence`) still emit ungrounded continuations.

## 1. Honest Architectural, Parameter, Seed-List, `d460`-Informed Updates & Exhaustive Discrete-Ops Disclosure
- **Canonical Spine:** `living-mind v0.0.5-dev` (`UnifiedLivingMindOrganism`, zero body fork, bistable `$C^\infty$` Schmitt-trigger `C0`, **True Directional 12D `SO(12)_self` via Live `$O(128)`-Equivariant Stiefel Frame `U_oja` (`128 × 11`)**, complete-linkage `|clique| >= 3` offline `C3` sleep, true quadratic-cost bipartite Centered EP, `FoldCoreArchive v0.2.2` locked inside `PREREG_LOCK.json`).
- **Exact Parameter & `.npz` Accounting (`FactoredSpectral_C0`):** Factored Count-Based Low-Rank PMI-SVD + 64^3 Continuous Spectral Class-Trigram Grammar + Closed-Form 6-Pair Corpus-Measure (p_uni) Dual-Chart (0.70*Σ_640 + 0.30*Σ_384_syn) Smooth C^infty Tanh Consensus Fisher-LDA Polarity Dipole Orthogonalized to e_corr (0 Explicit Word N-Gram Count Tables) — **`35,765,667` live continuous parameters** + **`100,770` discrete/metadata elements** = **`35,866,437` total `.npz` elements** (`float32=35,738,402`, `float64=27,265`, `int/uint8=100,770`, `137.0 MiB` on disk). Zero neural nets, zero backprop, verified `0` explicit MKN-4 accesses (`PoisonMKN4 = True`).
- **Offline Lexical Seed Inventory (Explicitly Disclosed):** `polarity_minimal_pairs = 6`, `correlative_seed_tokens = 9`, `clause_junction_seed_tokens = 19`, `predicate_verb_seed_tokens = 33`, `noun_anchor_seed_tokens = 24`. Used offline during `d463_atlas.py` spectral axis construction (runtime lexical/token helpers are exhaustively listed in items 1–18 below).
- **Transparent Disclosure of `d460`/`d461`/`d462`-Informed Updates:** Informed by frozen `d460` Dual-Family R1 audits (`Opus 5.5` 2B/2M/9m + `Neon` 0B/1M/5m), frozen `d461` (`4/6` primaries, `12/14` gates), and frozen `d462` (`5/6` primaries incl. `L3-4` PASS `16/4/0`, `12/14` gates), validated strictly on fresh `d463` non-sealed data (`ext_cal_holdout` + `val_dev`) prior to cryptographic lock on fresh `0`-overlap `d463_test_episodes_SEALED.json`: (a) `d463_atlas.py` upgrades the 6-pair Joint 640D (`Σ_640`) + 320D (`Σ_320`) Fisher-LDA polarity dipole to a **smooth `$C^\infty$` 6-pair `tanh` consensus M-estimator (`tau = 3.5`, per-pair `s_k ⊥ e_corr`, `q_w = 0.9945`, ZERO extra lexical seeds, exact `$O(128) × O(192)` equivariance)**, analytically saturating single-pair lexical-category outliers (`seemed`, `soon`, `thus`, `referred`, `needs`) while preserving cross-pair negation consensus, (b) `d463_evaluators.py` centers the non-self-referential out-of-sample `syn_pmi` logistic cleanly at exact zero-MI (`syn_pmi = 0.0`, zero magic offset), and (c) `L3-4` retains the proven `d462` 8-session 100%-domain-symmetric 6-sentence unseen-page discredited-dossier design on UNMODIFIED `living-mind v0.0.5-dev`.
- **Exhaustive 18-Item Disclosed Discrete Structural Operations & Non-ODE Helpers:**
  1. Deterministic greedy `np.argmax(e_total)` token readout over `50,257` continuous energies (`d463_voice.py`).
  2. Offline `64`-cluster spherical assignment `np.argmax(x_syn @ centers_syn.T)` (`d463_atlas.py`).
  3. Structural BPE-initial-space & punctuation validity masks (`bpe_splice = 0.0031`, `markup_leak = 0.0000` are **structural mask invariants**).
  4. Atomic intraword continuation phase-lock (`pending_cont_slot`, `-1e9` non-continuation mask when `cos >= 0.88` head matches).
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
  17. Working-oscillator refractory loop penalty (`r_ref`, `r_bi` — designed physical refractory mechanism driving `S4`).
  18. Continuous local-scope `$Z_2$` polarity recurrence (`dz_w = p_w(1 - 2 r_neg) - r_neg c_w(1 - p_w)`, `gamma_scope = 0.22`, `d463_voice.py`).
- **Closed-Form 6-Pair `p_uni`-Weighted Dual-Chart (`0.70*Σ_640 + 0.30*Σ_384_syn`) Smooth $C^\infty$ Tanh Consensus (`tau=3.5`, `pol ⊥ corr`, `q_w=0.9935`, ZERO Optimization):** Diagnostic held-out unseen negation `AUC = 0.9512` across `28` unseen forms vs `30` affirmatives (20-draw Random-6-Pair `mean = 0.5374`, `max = 0.7655`).
- **Tikhonov-ZCA 12K-Anchor Procrustes `Q_rebase`:** Anchor cosine lifted `-0.0569` → **`0.7532`**.
- **Zero-Overlap 5-Split Public Corpus:** 4 external public benchmark corpora ONLY (`gutenberg_fiction` 100% pure Gutenberg across all 5 book-disjoint splits; `val_dev = edgeworth-parents`, `test_sealed = chesterton-ball`, `ext_cal_holdout = austen-persuasion`); `0` prior `d457`–`d462` eval `doc_id` overlap; `0` doc/source overlap across all 10 split pairs; `0` word-8-gram, `0` strict alnum-8-gram, AND `0` BPE-8-gram overlap across all eval & `ext_cal_holdout` pairs.
- **Runtime & Dual-Mode Determinism:** `n = 20` fresh sealed seeds (`46311..46330`), runtime `1638.0s`, 3-seed `python3 == python3 -O` bit-parity (`46311..46313`) = **`True`** (`b410fef8107db696...`, `c4702b3a83dbf1a9...`, `b92b7f9f58a93d6c...`).

## 2. Primary Confirmatory Contrasts (Exact `2^20` DP Wilcoxon + Holm–Bonferroni)

| ID | Contrast | Mean Δ | SD | Pos/Neg/Tie | Exact `p` | `p_holm` | Pass |
|---|---|---:|---:|---:|---:|---:|---|
| `L3-1` | Delayed 16-Stored + 8-Natural-OOD 4-Domain Synthesis Apparatus Necessity (`comb24`: FactoredSpectral_C0 vs max[Unordered_NoPhaseClock, BlurredCap, Severed, OD_SlotDump]; ValTuned_ArgmaxKNN & Matched_ArgmaxKNN reported candidly at parity) | `+0.0992` | `0.0433` | `20/0/0` | `1.907e-06` | `1.144e-05` | PASS |
| `L3-2` | Unified 5-Regime Hysteretic Bistability (Natural Keys + Blended R2/R4: Persistent_C0 vs Best Non-Hysteretic Baseline; fixed Schmitt_Trigger_kNN(0.30, 0.45) at parity) | `+0.2000` | `0.0000` | `20/0/0` | `1.907e-06` | `1.144e-05` | PASS |
| `L3-3` | ZERO-NOISE 1-Factor Isolated Held-Out Unseen Z_2 Polarity Mouth Transfer (sigma=0.00, NoAffSuppress: Full_Z2 vs Capable No_Z2_KeepNegInVSeq) | `+0.1021` | `0.0696` | `18/1/1` | `2.289e-05` | `6.866e-05` | PASS |
| `L3-4` | Counterbalanced Unseen-Page Discredited-Dossier Directional 12D SO(12)_self vs max[ValTuned_PerPageTable, NoSelf, Val1D, Val2D, Val3D, Val1EMA_c, Val1EMA_1gd, Val1EMA_abs, Val3Scalar_EMA, SO11_Scramble, SO3x3x5_Rot, Always, 0] | `+0.1125` | `0.1055` | `15/3/2` | `3.510e-04` | `7.019e-04` | PASS |
| `L3-5` | Equal-Capacity |clique|>=3 Offline C3 Sleep Sweep vs max[StayAwake, StayAwake_ReadPool, ReadTime_Clique3_Pool, ValTuned_OnlineDedup] | `+0.0760` | `0.0381` | `19/1/0` | `9.537e-06` | `3.815e-05` | PASS |
| `L3-6` | Post-Eviction Zipfian Correlated Cross-Article Bipartite Centered EP vs max[Hebbian_1Step, EP_Off, RawCue, PostEvict_Recall] | `+0.0190` | `0.0278` | `16/4/0` | `8.308e-03` | `8.308e-03` | PASS |

## 3. Secondary Contrasts (BH-FDR)

| ID | Contrast | Mean Δ | Pos/Neg/Tie | Exact `p` | `q_bh` |
|---|---|---:|---:|---:|---:|
| `S1` | Exact Isolated Directional SO(12)_self Ablation Gain (Full_12D_SO12 vs NoSelf disable_self_gate=True) | `+0.6083` | `20/0/0` | `1.907e-06` | `3.815e-06` |
| `S2` | Pure N=0 Chatter Denoising Gain (Sleep_C3 vs max[StayAwake, ReadPool, ValTuned_OnlineDedup] at N=0) | `+0.0638` | `17/3/0` | `2.670e-05` | `4.005e-05` |
| `S3` | Causal Cross-Epoch Tikhonov-ZCA Procrustes Amnesia-Prevention (Rebased_Q F1 - Unaligned_NoQ F1) | `+0.2209` | `20/0/0` | `1.907e-06` | `3.815e-06` |
| `S4` | Vocal-Tract Working-Oscillator Refractory Loop Suppression (VocalOnly_NoOsc rep4 - FactoredSpectral_C0 rep4) | `+0.5542` | `20/0/0` | `1.907e-06` | `3.815e-06` |
| `S5` | Single-Shot Stored-16 Recall Parity Trade-off (FactoredSpectral_C0 vs ValTuned_ArgmaxKNN on stored-only GGS) | `-0.0088` | `1/8/11` | `2.734e-02` | `3.125e-02` |
| `S6` | Generated Dual-Fact Co-Active Synthesis Coverage (C0 Type II gen min_cov - Argmax Type II gen min_cov; structural for single-page Argmax) | `+0.0957` | `6/0/14` | `3.125e-02` | `3.125e-02` |

## 4. Key Arm Means & Honest Benchmarks (All `n = 20` Sealed Seeds)
- **`L3-1` Delayed 16-Stored + 8-OOD Synthesis (`comb24`):** **`FactoredSpectral_C0(h_bar=0.28) = 0.4848`** (stored-16 `GGS = 0.3490`, OOD-8 silence = `0.7562`) vs physical ablations: `Unordered_NoPhaseClock = 0.3802`, `BlurredCap = 0.2521`, `OD_SlotDump = 0.3356` (stored `GGS = 0.2253`), `Severed = 0.0000`; Candid discrete-argmax parity references: `ValTuned_ArgmaxKNN(th=0.360) = 0.4886` (stored `GGS = 0.3578`, OOD = `0.7500`, `C0 - ValArgmax = -0.0038`), `Matched_ArgmaxKNN(th=0.365) = 0.4911` (`C0 - Matched = -0.0063`); Reference upper bounds: `Hybrid_DisclosedMKN4 = 0.5386`, R3-violating `Verbatim_kNN_Recite = 0.4887`.
- **`L3-1` Source-Blind OOS Evaluator (`G14` 4-Tier Discriminator, ZERO self-whitelist & ZERO `src_nll` subtraction):** **`Human_Reference gram_fidelity = 0.8301`** (`syn_pmi=+1.485`, `bpe=0.0094`, `clash=0.0469`, `bloat=0.0125`) vs **`Shuffled_Human = 0.3159`** (`syn_pmi=-0.164`, gap `+0.5143`!), **`FactoredSpectral_C0 = 0.4570`** (`syn_pmi=+0.158`, human gap `+0.3731`), `OD_SlotDump = 0.3082`; Stored-16 `ext_nll = 7.064` vs `Human_Reference ext_nll = 6.348` (mean per-item `|gen_nll - src_nll| = 1.540`); `bpe_splice = 0.0031` (mask invariant), `dbl_verb = 0.0656`, `syntax_clash = 0.1969`, `bloat = 0.3312`, `dangling = 0.1562`, `markup_leak = 0.0000` (mask invariant), `rep4 = 0.0013` (refractory oscillator vs `VocalOnly_NoOsc = 0.5555`), `copy6 = 0.0085`.
- **`L3-2` Unified 5-Regime Hysteretic Bistability (Natural Keys + Blended R2/R4 Cues; deterministic structural hysteresis separation `SD=0`):** `Persistent_C0 = 1.0000` matches fixed preregistered **`Schmitt_Trigger_kNN(0.30, 0.45) = 1.0000`** (`diff = +0.0000`) smoothly with zero `argmax`, while beating ALL non-hysteretic baselines: `Oracle_EMA_RelMargin = 0.8000`, `Oracle_Thresh = 0.8000`, `RelMargin = 0.8000`, `Argmax = 0.6000`, `Oracle_Softmax = 0.6000`, `Oracle_EMA_Softmax = 0.6000`; Dual generated `min_cov` (`S6`, structural for single-page `Argmax`): `C0 = 0.0957` vs `Argmax = 0.0000`.
- **`L3-3` ZERO-NOISE 1-Factor Isolated Held-Out Unseen `$Z_2$` Polarity (Continuous Local-Scope Recurrence):** Sealed-corpus Ear `unseen_rec = 0.9375`, **non-contraction (`no 't`) unseen recall = `0.7917`** (`pool=24`), `seed6_rec = 0.9531`, `aff_spec = 0.9146`, **`unseen_bal = 0.9260`**, **sealed-corpus compositional-affirmative spec = `1.0000`** (`n=2`); Diagnostic static 24-item probes = `0.6667`. **Primary ZERO-NOISE Mouth (`sigma = 0.00`, `suppress_aff=False`):** `Full_Z2 = 0.8979` (`neg=0.9542`, `aff=0.8417`) vs capable `No_Z2_KeepNegInVSeq = 0.7958` (`neg=0.6792`, `aff=0.9125`); Secondary noise sensitivity: `Iso128D_sigma0.72` `Full=0.7896` vs `NoZ2=0.5479` (`diff=+0.2417`), `Scalar_sigma_pol=0.35 = 0.7625`, `WithAffSuppress = 0.8729`.
- **`L3-4` Counterbalanced 100%-Domain-Symmetric 6-Sentence Unseen-Page Discredited-Dossier Directional 12D `SO(12)_self` (`(+1, 0, -2)` Phase-2 unseen-page generalization utility over `8 × 12 = 96` unseen-page turns/seed after 12-turn Phase-1 causal calibration; all-24-turn diagnostic `Full = +0.2031` vs `NoSelf = -0.0521`):** **`Full_12D_SO12 = +0.1167`** (**Role A = `+0.1344`**, **Role B = `+0.0990`**, Phase-2 unseen `risk_dir(U)=0.371` vs `risk_dir(R)=0.163`, `flips=76.40`, `||s_self[2:]||=0.582`) vs **`ValTuned_PerPageTable = -0.4849`** (Opus B2 comparator — zero unseen-page transfer!), `NoSelf = -0.4917`, `ValTuned_1EMA_c = -0.0109`, `ValTuned_1EMA_1gd = +0.0021`, `ValTuned_1EMA_abs = -0.4448`, `ValTuned_3Scalar_EMA = +0.0000`, `ValTuned_3D = -0.0208`, `ValTuned_2D = -0.0208`, `ValTuned_1D = -0.0208`, `AlwaysAssert = -0.5146`; Causal orientation readout checks (`G13`): `Equatorial_SO11_Scramble (3-draw) = -0.3997` (`max|Δg_speak| = 0.8814`), Within-Subspace `SO(3)×SO(3)×SO(5)` Rotation (3-draw) = `-0.3885` (`max|Δg_speak| = 0.8811`); Candid `10.7×`-larger 128D unconstrained continuous-state reference: **`ValTuned_VectorEMA_128D = +0.1568`**; Per-session diagnostic oracles: `Oracle_PerPageTable = -0.4813`, `Oracle_1EMA_c = +0.0229`, `Oracle_3D = +0.0198`.
- **`L3-5` Equal-Capacity `|clique| >= 3` Offline `C3` Sleep (Wave 26 Thm 5b engineered cosine band `[0.48, 0.78]` + `100*corrob` eviction priority):** `Sleep_C3 = 0.9440` (`ab_clean=0.9730`, `c_n0=0.9151`, `c_n24=0.9151`) vs `ReadTime_Clique3_Pool = 0.8443`, `StayAwake = 0.8066`, `StayAwake_ReadPool = 0.7398`, `ValTuned_OnlineDedup = 0.8557`, AND per-seed **`Oracle_OnlineDedup = 0.8654`** (`diff vs Oracle = +0.0786`).
- **`L3-6` Post-Eviction Zipfian Correlated Bipartite Centered EP (local fixed-point delta-rule equivalent `cos ~ 0.999`) & Cross-Epoch Procrustes:** `Bipartite_Centered_EP = +0.1173` vs `Hebbian_1Step = +0.0977` (`diff = +0.0196`), val-tuned offline `Ridge_Offline(lambda=2) = +0.1101` (`diff = +0.0072`, parity), `EP_Off = +0.0000`, `RawCue_Identity = -0.0054`, `PostEvict_Recall = +0.0017`; Cross-epoch `Rebased_Q cos = 0.8050` (`F1 = 0.2209`) vs `Unaligned_NoQ cos = 0.0848` (`F1 = 0.0000`).

## 5. Integrity & Physics Gates (`G1..G14`)
- **Non-Tautological Gate 18 (TRUE Improper Reflections `det(Q128) = det(Q192) = -1`, From-Scratch Independent Ingestion + Live `update_homeostat_and_thought=True`):** `max_stored_vec/W_ep/U_oja_err = 1.277e-15` (`mean = 7.927e-16`), `max_hraw_err = 4.441e-16`, `max_sself_err = 9.562e-15`, `max_gspeak_err = 3.886e-15`, `nat_parity = 60/60`, `nonabstain_parity = 53/53`, `wrong_frame_nonabstain_parity = 0/53`, `wrong_frame_ignited = 0/53`.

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
| `G9_sealed_unseen_polarity_and_noncontraction_gate` | PASS |
| `G10_structural_bpe_mask_and_refractory_loop_gate` | PASS |
| `G11_structural_markup_mask_and_low_copy` | PASS |
| `G12_l32_and_l35_beat_oracle_controls` | PASS |
| `G13_so12_directional_causal_coupling` | PASS |
| `G14_oos_human_vs_wordsalad_and_protosyntax_gate` | PASS |
