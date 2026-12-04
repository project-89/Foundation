# Stage S16 (`d456_pure_physics_language3_v2`) — Confirmatory Report

## 1. Honest Architectural & Parameter Disclosure
- **Canonical Spine:** `living-mind v0.0.2-dev` (`UnifiedLivingMindOrganism`, zero body fork, radial `$O(D)` Centered EP, competitive `C0`, causal `T_hom`/`SO(12)_self`/entity-grounding, complete-linkage `C3` sleep).
- **Language Manifold (`FactoredSpectral_C0`):** Factored Low-Rank PMI-SVD + Continuous Fiber Manifold (0 Explicit N-Gram Count Tables) — **`35,397,329` continuous parameters (`135.8 MB` fp32)**; verified `0` explicit MKN-4 count-table accesses (`PoisonMKN4 = True`). Deterministic greedy `np.argmax` readout over all `50,257` continuous energies.
- **Corpus:** 4 external public benchmark corpora ONLY (`wt103_encyclopedia` `data/0`, `ptb_wsj_news`, `brown_science_learned`, `gutenberg_fiction`); `0` project-internal docs; `0.00%` 8-gram cross-split overlap across all 6 split pairs in all 4 domains.
- **Runtime & Determinism:** `n = 20` fresh sealed seeds (`45611..45630`), runtime `1059.0s`, `python3 == python3 -O` bit-parity `True` (`caa5e296d01eedc746754001ffc89726cc8054f1c62c8812d1123c5617378341`).

## 2. Primary Confirmatory Contrasts (Exact `2^20` DP Wilcoxon + Holm–Bonferroni)

| ID | Contrast | Mean Δ | SD | Pos/Neg/Tie | Exact `p` | `p_holm` | Pass |
|---|---|---:|---:|---:|---:|---:|---|
| `L3-1` | Signed Ordered Propositional F1 (FactoredSpectral_C0 vs max[Unordered, Blurred, Severed]) | `+0.1926` | `0.0439` | `20/0/0` | `1.907e-06` | `1.144e-05` | PASS |
| `L3-2` | Coupled C0 Composite vs Best Capable Baseline (max[Argmax, OracleThresh, OracleRecency, Softmax]) | `+0.2500` | `0.0000` | `20/0/0` | `1.907e-06` | `1.144e-05` | PASS |
| `L3-3` | Multi-Form Natural-Text Z_2 Polarity Balanced Acc (Full_Z2 vs No_Z2, all subtypes) | `+0.4500` | `0.0707` | `20/0/0` | `1.907e-06` | `1.144e-05` | PASS |
| `L3-4` | 100% Natural-Text Blind-Utility Calibration (Full_C0_Thought_Self vs Best Val/1D-Oracle Ctrl) | `+0.0417` | `0.0634` | `9/1/10` | `1.758e-02` | `1.758e-02` | PASS |
| `L3-5` | Equal-Capacity C3 Sleep Full Chatter Sweep Mean F1 vs max(OnlineDedup, StayAwake) | `+0.3428` | `0.1108` | `20/0/0` | `1.907e-06` | `1.144e-05` | PASS |
| `L3-6` | Held-Out Online Radial-O(D) Centered EP Generalization (EP_On vs EP_Off on unseen sents) | `+0.0474` | `0.0126` | `20/0/0` | `1.907e-06` | `1.144e-05` | PASS |

## 3. Secondary Contrasts (BH-FDR)

| ID | Contrast | Mean Δ | Pos/Neg/Tie | Exact `p` | `q_bh` |
|---|---|---:|---:|---:|---:|
| `S1` | Causal SO(12)_self + Entity Grounding Ablation (Full_C0_Thought_Self vs NoSelf) | `+0.0500` | `11/2/7` | `1.660e-02` | `1.660e-02` |
| `S2` | Pure N=0 Chatter Denoising Gain (Sleep_N0 vs max[OnlineDedup_N0, StayAwake_N0]) | `+0.2675` | `20/0/0` | `1.907e-06` | `2.861e-06` |
| `S3` | Causal Cross-Epoch Procrustes Amnesia-Prevention (Rebased_Q vs Unaligned_NoQ F1) | `+0.0602` | `20/0/0` | `1.907e-06` | `2.861e-06` |
| `S4` | Vocal-Tract Working Oscillator Loop Suppression (VocalOnly_NoOsc rep4 - Full rep4) | `+0.6662` | `20/0/0` | `1.907e-06` | `2.861e-06` |
| `S5` | Non-Inferiority of C0 Recall vs Isolated RecallOnly_ArgmaxKNN on L3-1 Lemma F1 | `-0.0441` | `4/14/2` | `1.045e-03` | `1.254e-03` |
| `S6` | Generated Two-Page Co-Active Synthesis Coverage (C0 Type II min_cov - Argmax Type II) | `+0.3164` | `20/0/0` | `1.907e-06` | `2.861e-06` |

## 4. Key Arm Means & Honest Benchmarks (All `n = 20` Sealed Seeds)
- **`L3-1` Signed Ordered Propositional Pair F1:** `FactoredSpectral_C0 = 0.4307` vs `Unordered_NoPhaseClock = 0.2381` vs `BlurredCap = 0.0000` vs `Severed = 0.0000` vs `RecallOnly_ArgmaxKNN = 0.4567` vs `Hybrid_DisclosedMKN4 = 0.5343` (Disclosed R3-violating raw-string `Verbatim_kNN_Recite` ceiling = `0.9250`).
- **`L3-1` Content-Lemma Overlap & Calibrated Fluency:** `lemma_prec = 0.7078`, `lemma_F1 = 0.6371` (vs `RecallOnly_ArgmaxKNN = 0.6812`); `ext_nll = 6.204` vs **`Human_Reference ext_nll = 6.423`** (`|gap| = 0.951`); `dbl_verb = 0.3156`, `markup_leak = 0.0000`, `rep4 = 0.0000` (vs `VocalOnly_NoOsc = 0.6662`), `copy6 = 0.0043`.
- **`L3-2` Coupled `C0` vs Capable Baselines:** `C0 composite = 0.7849` vs `BestCapableCtrl = 0.5349` (`VC C0 = 0.5698` [Type I prec `0.8232`, Type II ACTUAL GENERATED `min_cov = 0.3164`] vs `Argmax = 0.4281`, `ValThresh = 0.2376`, `OracleThresh = 0.4116`, `Softmax = 0.5698`; `Hyst C0 = 1.0000` vs `Argmax = 0.5000`, `OracleRecency = 0.5000`).
- **`L3-3` Multi-Form Natural-Text `$Z_2$` Polarity:** Mouth `Full_Z2 = 0.9450` (`neg=0.9150`, `aff=0.9750`) vs `No_Z2 = 0.4950`; Ear `all_neg = 1.0000`, **`non_not_neg = 1.0000`**, `aff = 1.0000`, **`Opus 5-probe = 5.00/5`**.
- **`L3-4` 100% Natural-Text Blind Calibration (`k_cue == prompt`):** `Full_C0_Thought_Self = +0.1792` vs `NoSelf_Ablation = +0.1292`, `ValTuned_2D = +0.1167`, `ValTuned_1D = +0.1083`, `Oracle_1D = +0.1708`, `AlwaysAssert = -0.4833` (Transparently logged `Oracle_2D = +0.1792`).
- **`L3-5` Equal-Capacity `C3` Sleep Sweep (`N=0,6,12,18,24`, noisy `v_seq`):** Sweep mean `Sleep_C3 = 0.5330` vs `OnlineDedup = 0.1902` vs `StayAwake = 0.1828` (`N=0` pure denoising: `0.5338` vs `0.2663` / `0.2600`; `N=24`: `0.5192` vs `0.0214` / `0.0057`).
- **`L3-6` Held-Out Radial-`O(D)` EP & Causal Cross-Epoch Procrustes:** Held-out EP `On = 0.2887` vs `Off = 0.2413`; Cross-epoch retrieval `Rebased_Q cos = 0.6681` (`F1 = 0.0617`) vs `Unaligned_NoQ cos = -0.0561` (`F1 = 0.0015`).

## 5. Integrity & Physics Gates (`G1..G12`)
- **Gate 18 (`O(128) × O(192)` with live radial-`O(D)` EP):** `max_stored_vec_err = 2.498e-16` (`mean = 1.756e-16`), `max_hraw_err = 4.441e-16`, `nat_parity = 60/60`, `nonabstain_parity = 52/52`, `wrong_frame_nonabstain_parity = 0/52`.

| Gate | Status |
|---|---|
| `G1_behavioral_all3_pass` | FAIL |
| `G2_poison_mkn4_zero_access` | PASS |
| `G3_r3_tensor_diff_zero` | PASS |
| `G4_r3_text_parity_100pct` | PASS |
| `G5_gate18_exact_od_lt_1e13` | PASS |
| `G6_gate18_nat_parity_100pct` | PASS |
| `G7_gate18_wrong_frame_fails_nonabstain` | PASS |
| `G8_procrustes_cross_epoch_cos_ge_060` | PASS |
| `G9_ear_multiform_and_opus5_ge_90pct` | PASS |
| `G10_loop_suppression_rep4_lt_002` | PASS |
| `G11_zero_markup_leaks_and_non_copy` | PASS |
| `G12_l32_beats_all_capable_baselines` | PASS |
