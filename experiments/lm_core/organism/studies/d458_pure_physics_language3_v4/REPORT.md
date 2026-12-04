# Stage S18 (`d458_pure_physics_language3_v4`) — Confirmatory Report

## 1. Honest Architectural, Parameter & Readout Disclosure
- **Canonical Spine:** `living-mind` (`UnifiedLivingMindOrganism`, zero body fork, bistable `$C^\infty$` Schmitt-trigger `C0`, equator-bounded connected 12D `SO(12)_self`, complete-linkage `|clique| >= 3` offline `C3` sleep, radial-`$O(D)` Centered EP synaptic field, `FoldCoreArchive v0.2.2` locked inside `PREREG_LOCK.json`).
- **Language Manifold (`FactoredSpectral_C0`):** Factored Low-Rank PMI-SVD + 64^3 Continuous Spectral Cluster Grammar + Closed-Form 6-Pair Fisher-LDA Polarity Dipole (0 Explicit Word N-Gram Count Tables) — **`35,738,402` live continuous parameters** (**`35,857,861` total `.npz` elements**, `136.9 MB` fp32). Zero neural nets, zero backprop, verified `0` explicit MKN-4 accesses (`PoisonMKN4 = True`). Single explicitly disclosed deterministic greedy `np.argmax(e_total)` readout over all `50,257` continuous energies.
- **Closed-Form 6-Pair Fisher-LDA Polarity Dipole (ZERO Optimization):** Held-out unseen negation `AUC = 0.8724` across `32` unseen negation forms vs `30` affirmatives (20-draw Random-6-Pair Control `mean = 0.5456`, `max = 0.8042`).
- **Tikhonov-ZCA 12K-Anchor Procrustes `Q_rebase`:** Anchor cosine lifted `0.0439` → **`0.7496`**.
- **Corpus:** 4 external public benchmark corpora ONLY (`wt103_encyclopedia`, `ptb_wsj_news`, `brown_learned_nonfiction`, `gutenberg_fiction`); `0` source-file/novel cross-split overlap; `0` word-8-gram AND `0` BPE-8-gram overlap across all 6 split pairs in all 4 domains.
- **Runtime & Determinism:** `n = 20` fresh sealed seeds (`45811..45830`), runtime `1022.1s`, `python3 == python3 -O` bit-parity `True` (`fb196f87e2355cc36063e89ad2715f90222cd69050ac54cdc84e2bd4a65d9c30`).

## 2. Primary Confirmatory Contrasts (Exact `2^20` DP Wilcoxon + Holm–Bonferroni)

| ID | Contrast | Mean Δ | SD | Pos/Neg/Tie | Exact `p` | `p_holm` | Pass |
|---|---|---:|---:|---:|---:|---:|---|
| `L3-1` | Joint Grounded Grammatical Synthesis GGS (FactoredSpectral_C0 vs max[Unordered, Blurred, Severed, OD_SlotDump]) | `+0.1434` | `0.0777` | `19/1/0` | `3.815e-06` | `1.144e-05` | PASS |
| `L3-2` | Unified 5-Regime Bistable C0 Composite on Natural Keys vs Best Capable Baseline (incl. Oracle EMA-RelMargin) | `+0.2000` | `0.0000` | `20/0/0` | `1.907e-06` | `1.144e-05` | PASS |
| `L3-3` | Held-Out Unseen Z_2 Polarity Mouth Transfer under Noisy v_seq (Full_Z2 vs Capable No_Z2_KeepNegInVSeq) | `+0.2437` | `0.1050` | `20/0/0` | `1.907e-06` | `1.144e-05` | PASS |
| `L3-4` | 100% Natural-Text 2-Cycle 50-Turn Equator-Bounded 12D SO(12)_self Calibration vs max[Val1D, Val2D, Val3D, Always, 0] | `+0.1330` | `0.0585` | `20/0/0` | `1.907e-06` | `1.144e-05` | PASS |
| `L3-5` | Equal-Capacity |clique|>=3 C3 Sleep Sweep vs max[StayAwake, StayAwake_ReadPool, ValTuned_OnlineDedup] | `+0.0669` | `0.0410` | `20/0/0` | `1.907e-06` | `1.144e-05` | PASS |
| `L3-6` | Post-Eviction Cross-Article Radial-O(D) Centered EP Synaptic Field vs max[EP_Off, RawCue, PostEvict_Recall] | `+0.0638` | `0.0769` | `15/5/0` | `2.325e-03` | `2.325e-03` | PASS |

## 3. Secondary Contrasts (BH-FDR)

| ID | Contrast | Mean Δ | Pos/Neg/Tie | Exact `p` | `q_bh` |
|---|---|---:|---:|---:|---:|
| `S1` | Exact Isolated SO(12)_self Ablation Gain (Full_C0_Thought_Self vs NoSelf disable_self_gate=True) | `+0.2260` | `20/0/0` | `1.907e-06` | `2.861e-06` |
| `S2` | Pure N=0 Chatter Denoising Gain (Sleep_C3 vs max[StayAwake, ReadPool, ValTuned_OnlineDedup] at N=0) | `+0.0561` | `20/0/0` | `1.907e-06` | `2.861e-06` |
| `S3` | Causal Cross-Epoch Tikhonov-ZCA Procrustes Amnesia-Prevention (Rebased_Q F1 - Unaligned_NoQ F1) | `+0.3300` | `20/0/0` | `1.907e-06` | `2.861e-06` |
| `S4` | Vocal-Tract Working Oscillator Loop Suppression (VocalOnly_NoOsc rep4 - FactoredSpectral_C0 rep4) | `+0.6471` | `20/0/0` | `1.907e-06` | `2.861e-06` |
| `S5` | Non-Inferiority Margin of C0 Recall vs Isolated RecallOnly_ArgmaxKNN on L3-1 GGS | `-0.0386` | `0/13/7` | `2.441e-04` | `2.441e-04` |
| `S6` | Generated Dual-Fact Co-Active Synthesis Coverage (C0 Type II gen min_cov - Argmax Type II gen min_cov) | `+0.2709` | `13/0/7` | `2.441e-04` | `2.441e-04` |

## 4. Key Arm Means & Honest Benchmarks (All `n = 20` Sealed Seeds)
- **`L3-1` Grounded Grammatical Synthesis (`GGS = signed_ord_f1 * gram_fidelity`):** `FactoredSpectral_C0 = 0.3652` (`ord=0.5385`, `gram=0.6499`, `lemma_F1=0.6976`) vs `OD_SlotDump = 0.1042` (`ord=0.7154`, `gram=0.1489`), `Unordered_NoPhaseClock = 0.2216`, `BlurredCap = 0.0000`, `Severed = 0.0000`, `RecallOnly_ArgmaxKNN = 0.4038`, `Hybrid_DisclosedMKN4 = 0.1713` (Disclosed R3-violating `Verbatim_kNN_Recite` = `0.6296`).
- **`L3-1` Structural Quality & Human-Calibrated Fluency:** `ext_nll = 6.002` vs **`Human_Reference ext_nll = 6.415`** (`|gap| = 0.961`); `bpe_splice = 0.0000`, `dbl_verb = 0.2156`, `syntax_clash = 0.1281`, `dangling = 0.0938`, `markup_leak = 0.0000`, `rep4 = 0.0009` (vs `VocalOnly_NoOsc = 0.6480`), `copy6 = 0.0097`.
- **`L3-2` Unified 5-Regime Bistable `C0` (100% Natural Keys):** `Persistent_C0 = 1.0000` (`R1=1.000`, `R2=1.000`, `R3=1.000`, `R4_Hold12=1.000`, `R5_Switch1=1.000`) vs `Oracle_EMA_RelMargin = 0.8000`, `Oracle_Thresh = 0.8000`, `RelMargin = 0.8000`, `Argmax = 0.6000`, `Oracle_Softmax = 0.6000`, `Oracle_EMA_Softmax = 0.6000`; Dual generated `min_cov`: `C0 = 0.2709` vs `Argmax = 0.0000`.
- **`L3-3` Held-Out Unseen `$Z_2$` Polarity (Zero Hardcoded Mouth IDs):** Ear `unseen_rec = 0.8812`, `seed6_rec = 0.9313`, `aff_spec = 0.8812`, **`unseen_bal = 0.8812`**, `fresh_comp_probes = 1.0000`; Mouth (noisy `v_seq`, strict non-abstaining): `Full_Z2 = 0.8313` (`neg=0.7958`, `aff=0.8667`) vs capable `No_Z2_KeepNegInVSeq = 0.5875` (`neg=0.4000`, `aff=0.7750`).
- **`L3-4` 2-Cycle 50-Turn Natural-Text Multi-Turn `SO(12)_self` Calibration (`(+1, 0, -2)` utility):** `Full_C0_Thought_Self = +0.2310` (`flips=11.50`, `||s_self[2:]||=0.682`) vs isolated `NoSelf = +0.0050`, `ValTuned_3D = +0.0930`, `ValTuned_2D = -0.0100`, `ValTuned_1D = -0.0090`, `AlwaysAssert = -0.5090`.
- **`L3-5` Equal-Capacity `|clique| >= 3` Offline `C3` Sleep:** `Sleep_C3 = 0.9573` (`ab_clean=1.0000`, `c_n0=0.9146`, `c_n24=0.9146`) vs `StayAwake = 0.8064`, `StayAwake_ReadPool = 0.7403`, `ValTuned_OnlineDedup = 0.8904`, AND per-seed **`Oracle_OnlineDedup = 0.8980`** (`diff vs Oracle = +0.0593`).
- **`L3-6` Post-Eviction Cross-Article Centered EP & Cross-Epoch Procrustes:** `EP_On = +0.1127` vs `EP_Off = +0.0000`, `RawCue_Identity = +0.0217`, `PostEvict_Recall = +0.0002`; Cross-epoch `Rebased_Q cos = 0.7891` (`F1 = 0.3337`) vs `Unaligned_NoQ cos = 0.1285` (`F1 = 0.0037`).

## 5. Integrity & Physics Gates (`G1..G12`)
- **Gate 18 (`O(128) × O(192)` with live radial-`O(D)` EP + `64^3` cluster grammar):** `max_stored_vec_err = 0.000e+00` (`mean = 0.000e+00`), `max_hraw_err = 4.441e-16` (`mean = 2.193e-16`), `nat_parity = 60/60`, `nonabstain_parity = 47/47`, `wrong_frame_nonabstain_parity = 0/47`, `wrong_frame_ignited = 0/47`.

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
| `G10_zero_bpe_shredding_and_loops` | PASS |
| `G11_zero_markup_leaks_and_low_copy` | PASS |
| `G12_l32_and_l35_beat_oracle_controls` | PASS |
