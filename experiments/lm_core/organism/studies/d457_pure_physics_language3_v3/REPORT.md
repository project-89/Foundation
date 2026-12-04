# Stage S17 (`d457_pure_physics_language3_v3`) — Confirmatory Report

## 1. Honest Architectural, Parameter & Readout Disclosure
- **Canonical Spine:** `living-mind` (`UnifiedLivingMindOrganism`, zero body fork, bistable `$C^\infty$` Schmitt-trigger `C0`, equator-bounded connected 12D `SO(12)_self`, complete-linkage `|clique| >= 3` offline `C3` sleep, radial-`$O(D)` Centered EP synaptic field, `FoldCoreArchive v0.2.2` locked inside `PREREG_LOCK.json`).
- **Language Manifold (`FactoredSpectral_C0`):** Factored Low-Rank PMI-SVD + 64^3 Continuous Spectral Cluster Grammar + Closed-Form 6-Pair Fisher-LDA Polarity Dipole (0 Explicit Word N-Gram Count Tables) — **`35,738,402` live continuous parameters** (**`35,857,861` total `.npz` elements**, `136.9 MB` fp32). Zero neural nets, zero backprop, verified `0` explicit MKN-4 accesses (`PoisonMKN4 = True`). Single explicitly disclosed deterministic greedy `np.argmax(e_total)` readout over all `50,257` continuous energies.
- **Closed-Form 6-Pair Fisher-LDA Polarity Dipole (ZERO Optimization):** Held-out unseen negation `AUC = 0.8604` across `32` unseen negation forms vs `30` affirmatives (20-draw Random-6-Pair Control `mean = 0.4693`, `max = 0.6719`).
- **Tikhonov-ZCA 12K-Anchor Procrustes `Q_rebase`:** Anchor cosine lifted `0.0178` → **`0.7495`**.
- **Corpus:** 4 external public benchmark corpora ONLY (`wt103_encyclopedia`, `ptb_wsj_news`, `brown_learned_nonfiction`, `gutenberg_fiction`); `0` source-file/novel cross-split overlap; `0` word-8-gram AND `0` BPE-8-gram overlap across all 6 split pairs in all 4 domains.
- **Runtime & Determinism:** `n = 20` fresh sealed seeds (`45711..45730`), runtime `849.8s`, `python3 == python3 -O` bit-parity `True` (`947963392c9704353fcf997725244aa3f8582fb1a6e878acf67b6139db5e31c2`).

## 2. Primary Confirmatory Contrasts (Exact `2^20` DP Wilcoxon + Holm–Bonferroni)

| ID | Contrast | Mean Δ | SD | Pos/Neg/Tie | Exact `p` | `p_holm` | Pass |
|---|---|---:|---:|---:|---:|---:|---|
| `L3-1` | Joint Grounded Grammatical Synthesis GGS (FactoredSpectral_C0 vs max[Unordered, Blurred, Severed, OD_SlotDump]) | `+0.1831` | `0.0694` | `20/0/0` | `1.907e-06` | `1.144e-05` | PASS |
| `L3-2` | Unified 5-Regime Bistable C0 Composite on Natural Keys vs Best Capable Baseline (incl. Oracle EMA-RelMargin) | `+0.2000` | `0.0000` | `20/0/0` | `1.907e-06` | `1.144e-05` | PASS |
| `L3-3` | Held-Out Unseen Z_2 Polarity Mouth Transfer under Noisy v_seq (Full_Z2 vs Capable No_Z2_KeepNegInVSeq) | `+0.0600` | `0.1392` | `12/4/4` | `9.671e-02` | `1.934e-01` | FAIL |
| `L3-4` | 100% Natural-Text 3-Block Multi-Turn Equator-Bounded 12D SO(12)_self Calibration vs max[Val1D, Val2D, Val3D, Always, 0] | `+0.0172` | `0.0628` | `7/5/8` | `2.422e-01` | `2.422e-01` | FAIL |
| `L3-5` | Equal-Capacity |clique|>=3 C3 Sleep Sweep vs max[StayAwake, StayAwake_ReadPool, ValTuned_OnlineDedup] | `+0.0750` | `0.0419` | `20/0/0` | `1.907e-06` | `1.144e-05` | PASS |
| `L3-6` | Post-Eviction Cross-Article Radial-O(D) Centered EP Synaptic Field vs max[EP_Off, RawCue, PostEvict_Recall] | `+0.0941` | `0.0866` | `16/4/0` | `3.223e-04` | `9.670e-04` | PASS |

## 3. Secondary Contrasts (BH-FDR)

| ID | Contrast | Mean Δ | Pos/Neg/Tie | Exact `p` | `q_bh` |
|---|---|---:|---:|---:|---:|
| `S1` | Exact Isolated SO(12)_self Ablation Gain (Full_C0_Thought_Self vs NoSelf disable_self_gate=True) | `+0.0190` | `7/5/8` | `1.860e-01` | `1.860e-01` |
| `S2` | Pure N=0 Chatter Denoising Gain (Sleep_C3 vs max[StayAwake, ReadPool, ValTuned_OnlineDedup] at N=0) | `+0.0542` | `20/0/0` | `1.907e-06` | `3.815e-06` |
| `S3` | Causal Cross-Epoch Tikhonov-ZCA Procrustes Amnesia-Prevention (Rebased_Q F1 - Unaligned_NoQ F1) | `+0.2608` | `20/0/0` | `1.907e-06` | `3.815e-06` |
| `S4` | Vocal-Tract Working Oscillator Loop Suppression (VocalOnly_NoOsc rep4 - FactoredSpectral_C0 rep4) | `+0.6403` | `20/0/0` | `1.907e-06` | `3.815e-06` |
| `S5` | Non-Inferiority Margin of C0 Recall vs Isolated RecallOnly_ArgmaxKNN on L3-1 GGS | `-0.0403` | `1/13/6` | `2.441e-04` | `2.930e-04` |
| `S6` | Generated Dual-Fact Co-Active Synthesis Coverage (C0 Type II gen min_cov - Argmax Type II gen min_cov) | `+0.3906` | `13/0/7` | `2.441e-04` | `2.930e-04` |

## 4. Key Arm Means & Honest Benchmarks (All `n = 20` Sealed Seeds)
- **`L3-1` Grounded Grammatical Synthesis (`GGS = signed_ord_f1 * gram_fidelity`):** `FactoredSpectral_C0 = 0.4035` (`ord=0.6046`, `gram=0.6227`, `lemma_F1=0.7456`) vs `OD_SlotDump = 0.0943` (`ord=0.7184`, `gram=0.1329`), `Unordered_NoPhaseClock = 0.2204`, `BlurredCap = 0.0000`, `Severed = 0.0000`, `RecallOnly_ArgmaxKNN = 0.4438`, `Hybrid_DisclosedMKN4 = 0.1909` (Disclosed R3-violating `Verbatim_kNN_Recite` = `0.6573`).
- **`L3-1` Structural Quality & Human-Calibrated Fluency:** `ext_nll = 6.202` vs **`Human_Reference ext_nll = 6.399`** (`|gap| = 0.982`); `bpe_splice = 0.0312`, `dbl_verb = 0.1750`, `syntax_clash = 0.1437`, `dangling = 0.0750`, `markup_leak = 0.0000`, `rep4 = 0.0012` (vs `VocalOnly_NoOsc = 0.6414`), `copy6 = 0.0222`.
- **`L3-2` Unified 5-Regime Bistable `C0` (100% Natural Keys):** `Persistent_C0 = 1.0000` (`R1=1.000`, `R2=1.000`, `R3=1.000`, `R4_Hold12=1.000`, `R5_Switch1=1.000`) vs `Oracle_EMA_RelMargin = 0.8000`, `Oracle_Thresh = 0.8000`, `RelMargin = 0.8000`, `Argmax = 0.6000`, `Oracle_Softmax = 0.6000`, `Oracle_EMA_Softmax = 0.6000`; Dual generated `min_cov`: `C0 = 0.3906` vs `Argmax = 0.0000`.
- **`L3-3` Held-Out Unseen `$Z_2$` Polarity (Zero Hardcoded Mouth IDs):** Ear `unseen_rec = 0.8708`, `seed6_rec = 0.9062`, `aff_spec = 0.8542`, **`unseen_bal = 0.8625`**, `fresh_comp_probes = 1.0000`; Mouth (noisy `v_seq`, strict non-abstaining): `Full_Z2 = 0.9100` (`neg=0.9100`, `aff=0.9100`) vs capable `No_Z2_KeepNegInVSeq = 0.8500` (`neg=0.7500`, `aff=0.9500`).
- **`L3-4` 3-Block Natural-Text Multi-Turn `SO(12)_self` Calibration (`(+1, 0, -2)` utility):** `Full_C0_Thought_Self = +0.2966` (`flips=1.55`, `||s_self[2:]||=0.495`) vs isolated `NoSelf = +0.2776`, `ValTuned_3D = +0.2793`, `ValTuned_2D = +0.0276`, `ValTuned_1D = -0.0224`, `AlwaysAssert = -0.1379`.
- **`L3-5` Equal-Capacity `|clique| >= 3` Offline `C3` Sleep:** `Sleep_C3 = 0.9575` (`ab_clean=1.0000`, `c_n0=0.9151`, `c_n24=0.9151`) vs `StayAwake = 0.8077`, `StayAwake_ReadPool = 0.7360`, `ValTuned_OnlineDedup = 0.8800`, AND per-seed **`Oracle_OnlineDedup = 0.8957`** (`diff vs Oracle = +0.0619`).
- **`L3-6` Post-Eviction Cross-Article Centered EP & Cross-Epoch Procrustes:** `EP_On = +0.1215` vs `EP_Off = +0.0000`, `RawCue_Identity = -0.0145`, `PostEvict_Recall = -0.0083`; Cross-epoch `Rebased_Q cos = 0.7958` (`F1 = 0.2677`) vs `Unaligned_NoQ cos = 0.1222` (`F1 = 0.0070`).

## 5. Integrity & Physics Gates (`G1..G12`)
- **Gate 18 (`O(128) × O(192)` with live radial-`O(D)` EP + `64^3` cluster grammar):** `max_stored_vec_err = 0.000e+00` (`mean = 0.000e+00`), `max_hraw_err = 5.551e-16` (`mean = 2.644e-16`), `nat_parity = 60/60`, `nonabstain_parity = 47/47`, `wrong_frame_nonabstain_parity = 0/47`, `wrong_frame_ignited = 0/47`.

| Gate | Status |
|---|---|
| `G1_behavioral_all3_pass` | PASS |
| `G2_poison_mkn4_zero_access` | PASS |
| `G3_r3_tensor_diff_zero` | PASS |
| `G4_r3_text_parity_100pct` | PASS |
| `G5_gate18_exact_od_lt_1e13` | PASS |
| `G6_gate18_nat_parity_100pct` | PASS |
| `G7_gate18_wrong_frame_fails_nonabstain` | PASS |
| `G8_procrustes_cross_epoch_cos_ge_070` | PASS |
| `G9_heldout_unseen_ear_ge_85pct` | PASS |
| `G10_zero_bpe_shredding_and_loops` | FAIL |
| `G11_zero_markup_leaks_and_low_copy` | PASS |
| `G12_l32_and_l35_beat_oracle_controls` | PASS |
