# Stage 3B Side Experiment (`d417_zmath_working_context_curiosity`): Real Wikidata `Z_math` × Living Mind Cognitive Organs

## 1. Executive Summary, Scope & Protocol-Deviation Disclosure

- **Scope & Corpus Audit:** Self-contained Stage 3B side experiment isolated inside `d417_zmath_working_context_curiosity/`. Reads frozen Coherence Lattice v4 Wikidata + `Z_math` (`Z_L3_fc_lohe_g10`, `Z_NULL_haar_random`) strictly **READ-ONLY**. From `raw_v4_items = 3304`, `198` items without a matching Wikidata entry in `wd_all` were excluded and `0` duplicate QIDs were dropped, retaining `3106` unique Wikidata QIDs (`1761` direct QID + `1345` label-fallback). **Match-mode × split cross-tab:** `fresh_test`: direct=1761/fallback=0, `test`: direct=0/fallback=347, `train`: direct=0/fallback=785, `val`: direct=0/fallback=213 (`ambiguous_labels_in_wd_all = 1`, `retained_label_fallback_with_ambiguous_wd_label = 1`). Because `fresh_test` is 100% direct-QID matched while `train+val+test` is 100% label-fallback matched, the canonical fixed split (§5) also tests transfer across differently matched cohorts (a label-homonym risk on train/val/test, not data leakage).
- **Implementation Constraints:** Zero ML/NN framework imports (`forbidden_ml_imports = 0`); `0` bare `ast.Assert` statements across all `9` `.py` files (including `reviews/`). Standard analytical linear-algebra/statistical algorithms (PCA, ridge regression, softmax cross-entropy) are implemented directly in NumPy alongside coupled continuous-time Stuart–Landau / Landau–Ginzburg and reciprocal U(1) oscillator dynamics.
- **Preregistration & Determinism:** `PREREG_LOCK.json` was locked at `2026-11-28T21:16:15Z` strictly prior to fresh execution (`2026-11-28T21:16:25Z` -> `2026-11-28T21:19:42Z`, runtime `197.1s`). **`4/5` locked files match in-place bit-for-bit** (`d417_data.py`, `d417_engine.py`, `run_d417.py`, `results_dev.json`); `1/5` (`generate_report.py`) was modified post-hoc with its pre-fresh locked copy preserved verbatim at `reviews/generate_report_locked_827d88ef.py` (`archive_verified = True`) and unified diff at `reviews/generate_report_locked_to_final.diff`. Raw `results_d417.json` has no pre-execution digest; its integrity is supported indirectly because `results_d417.json['prereg_lock'] == PREREG_LOCK.json`, seed `41711` matches 3 ways (`python3` == `python3 -O` == `raw_runs[0]`, `True`, `sha256=65069b1ee29b0bee1147b16d709d2701ea82560466a697f42007a4d1695ec1e7`), and pre-flip subgroups, all `6` eval cap hits, and canonical diagnostics reproduce identically from locked code.
- **Dev/Fresh Data Overlap Disclosure:** Although dev seeds `[41701, 41702, 41703]` and fresh seeds `41711..41730` are disjoint RNG streams, both drew stratified 50/50 splits from the same out-of-sample pool (`val+test+fresh_test`). Consequently, **`568/664` (`85.54%`)** of canonical `ZM1/ZM2` `fresh_test` entities and **`393/458` (`85.81%`)** of canonical `ZM3` `fresh_test` entities appeared in at least one dev test half during calibration. Disjoint seeds are therefore **not** disjoint data relative to dev calibration. All three unlocked dev scratch scripts predate the lock timestamp `2026-11-28T21:16:15Z` by filesystem mtime (`dev_proto_d417.py`: `2026-11-28T20:58:27Z`, `dev_proto_zm3.py`: `2026-11-28T21:00:00Z`, `dev_calibrate_d417.py`: `2026-11-28T21:01:42Z`) and are hashed in §7C.
- **PROTOCOL DEVIATION (ZM3 Eval Settling QC Gate):** Two preregistered QC checks in the pre-fresh locked `generate_report.py` failed on the fresh cohort: `total_eval_caps == 0` (observed: **`6/87360`**, `0.00687%`) and `max_g_eval <= eval_tol = 1e-06` (observed: **`1.372e-03`**, a `1372x` excess on 1 Haar `ep_perm_sr` settle). Both gates were relaxed post-hoc (`<0.1%`, `<5e-3`) in `generate_report.py` without touching locked execution code. **10x-Step Sensitivity Rerun (`reviews/run_r1_diagnostics.py`):** Re-running all `6` capped evaluation settles at `10x` the step limit (`150,000` steps; each 15k arm verified equal to `raw_runs` to `< 1e-12`) yields **`0` remaining caps** (max residual `1.000e-06 < 1e-06`) and **`0` prediction flips** (`max |macro_delta| = 0.0`; primary `Z_L3` selective arms affected: `1` — `seed 41713 Z_L3 ep_mf at 1.24e-06`).
- **EP Estimator Check & Replay Schema:** `40/40` central-difference (`eps = 1e-6`, `tol = 1e-12`, 1 entity × 2 checkpoints per fresh seed on `Z_L3`) vs centered `±β` deterministic gradient-flow EP checks passed (`min_cos = 0.999999999783`, mean $O(\beta^2)$ error ratios `0.004/0.002 = 4.0001`, `0.002/0.001 = 4.0009`; this certifies the EP estimator at tight settling, not production `tol = 1e-5` gradients where `train_caps = 454/11097600` = `0.0041%`). All `84` observatory replay frames passed read-only `d414::normalize_frame_record` schema validation.

## 2. Primary Confirmatory Results (`m = 4` Holm-Bonferroni Family, `n = 20` Fresh Seeds `41711..41730`)

> **Repeated-Split Correlation Note:** Because the 20 seeds share the fixed `v4_train` base and ~50% overlapping out-of-sample test halves, the exact `2^20` DP Wilcoxon and sign tests assume independence that does not strictly hold across repeated splits. We therefore report **Nadeau–Bengio (2003) variance-corrected paired-t `p`-values (`p_NB`, `df = 19`, Holm-adjusted across `m = 4`)** right alongside every contrast. **All 4 primary contrasts survive Holm under Nadeau–Bengio correction (`max Holm p_NB = 0.006205`).** Note also that `ZM2a` (`+0.3822`) and `ZM2b` (`+0.3820`) measure the same latch retention mechanism against two nulls.

| Primary Contrast | Mean Δ | SD | 95% Boot CI | Pos/Neg/0 | Exact DP `p` | Holm DP `p` | Nadeau–Bengio `p_NB` | **Holm `p_NB`** | Worst LOO `p` |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|
| `ZM1_SNR_Minus_Random_AllEntities` | `+0.1022` | `0.0189` | `[+0.0946, +0.1108]` | `20/0/0` | `1.907e-06` | `7.629e-06` | `1.443e-06` | **`2.885e-06`** | `3.815e-06` |
| `ZM2a_Latch_Minus_Passive_Zmath` | `+0.3822` | `0.0350` | `[+0.3672, +0.3975]` | `20/0/0` | `1.907e-06` | `7.629e-06` | `2.122e-11` | **`6.703e-11`** | `3.815e-06` |
| `ZM2b_Latch_Minus_MidDelayWCZero_Zmath` | `+0.3820` | `0.0345` | `[+0.3673, +0.3970]` | `20/0/0` | `1.907e-06` | `7.629e-06` | `1.676e-11` | **`6.703e-11`** | `3.815e-06` |
| `ZM3_EPSR_Minus_EPMF_SelectiveMacro` | `+0.1701` | `0.0700` | `[+0.1411, +0.2005]` | `20/0/0` | `1.907e-06` | `7.629e-06` | `0.006205` | **`0.006205`** | `3.815e-06` |

## 3. Secondary Contrasts (`m = 14`, BH/BY FDR + Nadeau–Bengio `p_NB`, `q_NB_BH`, `q_NB_BY`)

| Secondary Contrast | Mean Δ | 95% Boot CI | Pos/Neg/0 | Exact DP `p` | BH `q` | BY `q` | `p_NB` | BH `q_NB` | BY `q_NB` |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| `ZM1s_SNR_Minus_BareDeltaUnit_All` | `+0.0228` | `[+0.0162, +0.0297]` | `19/0/1` | `3.815e-06` | `4.45e-06` | `1.447e-05` | `0.08024` | `0.09361` | `0.3044` |
| `ZM1s_SNR_Minus_BareDeltaRaw_All` | `-0.0016` | `[-0.0035, +0.0004]` | `6/10/4` | `0.155` | `0.155` | `0.504` | `0.6804` | `0.6804` | `1` |
| `ZM1s_SNR_Minus_Blind_All` | `+0.0659` | `[+0.0604, +0.0715]` | `20/0/0` | `1.907e-06` | `2.67e-06` | `8.683e-06` | `3.557e-06` | `9.959e-06` | `3.238e-05` |
| `ZM1s_SNR_Zmath_Minus_Haar_All` | `+0.3765` | `[+0.3664, +0.3868]` | `20/0/0` | `1.907e-06` | `2.67e-06` | `8.683e-06` | `3.492e-14` | `4.889e-13` | `1.59e-12` |
| `ZM1s_SNR_Minus_Random_Top2` | `+0.1800` | `[+0.1665, +0.1954]` | `20/0/0` | `1.907e-06` | `2.67e-06` | `8.683e-06` | `1.844e-06` | `6.455e-06` | `2.099e-05` |
| `ZM1s_SNR_Minus_BareDeltaUnit_Top2` | `+0.0403` | `[+0.0286, +0.0524]` | `19/0/1` | `3.815e-06` | `4.45e-06` | `1.447e-05` | `0.07921` | `0.09361` | `0.3044` |
| `ZM1s_NoLang_SNR_Minus_Random_All` | `+0.0755` | `[+0.0673, +0.0830]` | `20/0/0` | `1.907e-06` | `2.67e-06` | `8.683e-06` | `4.99e-05` | `8.733e-05` | `0.000284` |
| `ZM1s_NoLang_SNR_Minus_BareDeltaUnit_All` | `+0.0088` | `[+0.0012, +0.0164]` | `13/7/0` | `0.04256` | `0.04583` | `0.149` | `0.5403` | `0.5819` | `1` |
| `ZM2s_Latch_Minus_SlowPassive_NoShield` | `+0.4097` | `[+0.3947, +0.4247]` | `20/0/0` | `1.907e-06` | `2.67e-06` | `8.683e-06` | `7.452e-12` | `5.216e-11` | `1.696e-10` |
| `ZM2s_Latch_Zmath_Minus_Haar` | `+0.3795` | `[+0.3640, +0.3952]` | `20/0/0` | `1.907e-06` | `2.67e-06` | `8.683e-06` | `5.279e-11` | `2.464e-10` | `8.011e-10` |
| `ZM3s_EPSR_Minus_PermSR_SelectiveMacro` | `+0.3458` | `[+0.2739, +0.4155]` | `20/0/0` | `1.907e-06` | `2.67e-06` | `8.683e-06` | `0.0178` | `0.02492` | `0.08103` |
| `ZM3s_EPSR_Zmath_Minus_Haar_SelectiveMacro` | `+0.2754` | `[+0.2491, +0.2973]` | `20/0/0` | `1.907e-06` | `2.67e-06` | `8.683e-06` | `7.009e-06` | `1.635e-05` | `5.317e-05` |
| `ZM3s_EPSR_Minus_EPMF_FlippedLangs` | `+0.2917` | `[+0.2650, +0.3211]` | `20/0/0` | `1.907e-06` | `2.67e-06` | `8.683e-06` | `2.502e-05` | `5.004e-05` | `0.0001627` |
| `ZM3s_EPSR_Minus_EPMF_FullFlipMacro` | `+0.4059` | `[+0.3517, +0.4568]` | `20/0/0` | `1.907e-06` | `2.67e-06` | `8.683e-06` | `0.000495` | `0.0007699` | `0.002504` |
| `PostHoc_ZM1_BareDeltaRaw_Minus_BareDeltaUnit_All` *(unpreregistered)* | `+0.0244` | `[+0.0181, +0.0312]` | `19/0/1` | `3.815e-06` | `—` | `—` | `0.05712` | `—` | `—` |

## 4. Detailed Arm-Level Means & Strict Claim Boundaries (`n = 20` Fresh Seeds)

### 4A. `ZM1` — Active Questioning Over Real Wikidata

| Arm | Mean Accuracy | SD |
|---|---:|---:|
| `SNR_Active_Zmath (all)` | `0.6169` | `0.0171` |
| `BareDeltaRaw_Zmath (all)` | `0.6184` | `0.0183` |
| `BareDeltaUnit_Zmath (all)` | `0.5940` | `0.0232` |
| `NoProbe_Blind_Zmath (all)` | `0.5510` | `0.0185` |
| `Random_Informative_Zmath (all)` | `0.5146` | `0.0234` |
| `MinSNR_Worst_Zmath (all)` | `0.4123` | `0.0272` |
| `SNR_Active_Haar (all)` | `0.2404` | `0.0175` |
| `NoProbe_Blind_Haar (all)` | `0.1661` | `0.0148` |
| `SNR_Active_Zmath (top2)` | `0.9317` | `0.0166` |
| `BareDeltaRaw_Zmath (top2)` | `0.9343` | `0.0112` |
| `BareDeltaUnit_Zmath (top2)` | `0.8914` | `0.0323` |
| `NoProbe_Blind_Zmath (top2)` | `0.8158` | `0.0187` |
| `Random_Informative_Zmath (top2)` | `0.7517` | `0.0328` |
| `SNR_Active_Haar (top2)` | `0.9108` | `0.0247` |
| `NoLang8_SNR_Zmath (all)` | `0.5701` | `0.0185` |
| `NoLang8_BareDeltaUnit_Zmath (all)` | `0.5613` | `0.0207` |
| `NoLang8_Random_Zmath (all)` | `0.4946` | `0.0150` |
| `Majority_Class_Baseline (France / Q142)` | `0.3592` | `0.0000` |

- **SNR Tertile Calibration (Top-2 Probe Observations across 20 seeds):** Low SNR (`mean=0.027`) -> `0.5777`, Mid SNR (`mean=0.214`) -> `0.7630`, High SNR (`mean=10.886`) -> `0.9648`.
- **Strict Mechanism Boundary (Unresolved Decomposition Across Split Designs):** Across the 20 repeated splits, `SNR` (`0.6169`) and `BareDeltaRaw` (`0.6184`) are statistically indistinguishable (`SNR - BDR = -0.0016 [-0.0035, +0.0004]`, `6/10/4`, `p_NB = 0.6804`, per-split range `[-0.0089, +0.0067]`). Both beat `BareDeltaUnit` (`0.5940`) in sign across seeds (`SNR - BDU = +0.0228`, `19/0/1`; post-hoc `BDR - BDU = +0.0244`, `19/0/1`), but neither reaches `0.05` under Nadeau–Bengio correction (`p_NB = 0.08024` and `p_NB = 0.05712`). By contrast, on the single canonical fixed split (`n = 664`, §5), `SNR` beats both `BareDeltaRaw` (`+0.0271`, `n10/n01 = 20/2`, McNemar `p = 0.0001211`) and `BareDeltaUnit` (`+0.0346`, `27/4`, McNemar `p = 3.395e-05`), while post-hoc `BDR - BDU` is only `+0.0075` (`7/2`, McNemar `p = 0.1797`). Because the canonical `SNR - BDR` (`+0.0271`) lies well outside the entire 20-split range (`[-0.0089, +0.0067]`), the two split designs disagree structurally (note the `direct_qid` vs `label_fallback` cohort boundary in §1). While the exact unit-sphere sample-variance identity `||mu_raw||^2 = 1 - ((n - 1)/n) * v` explains why un-normalization can down-weight high-spread probes, **we do NOT claim either un-normalization or Fisher debiasing/denominator alone as the established source of the gain over `BareDeltaUnit`**; that decomposition depends on split design and remains unresolved.
- **Language-Exclusion & Noise-Null Boundaries:** Excluding language probes (`P1412, P103`) preserves the gain over `Random_Informative` (`+0.0755`, `20/0`, `p_NB = 4.99e-05`), **not** a reliable gain over `BareDeltaUnit` (`+0.0088`, `13/7`, sign `p = 0.2632`, BY `q = 0.149`, worst LOO `p = 0.07817`, `p_NB = 0.5403`). Because PCA/ridge are rotation-invariant and `Z_NULL_haar_random` carries no country information (sitting at the no-information level; blind `0.1661` exceeds `1/8` because no-intercept ridge favors higher-count classes on noise), `Z_L3 - Z_HAAR` (`+0.3765`) establishes only that `Z_L3` is country-decodable while the noise null is not. On the conditional Top-2 subset, `SNR_Active_Haar` (`0.9108`) also scores high because `val_emb[(p, v)]` preserves discrete Wikidata `(property, value)` co-occurrence.

### 4B. `ZM2` — Hand-Specified Autonomous 8-Slot Primacy Bistable Latch Across Distractors & Silence

| Arm | Mean 8-Way Recall Accuracy | SD |
|---|---:|---:|
| `Latch_ON_Zmath` | `0.5060` | `0.0316` |
| `Immediate_Ceiling_Zmath` | `0.5230` | `0.0321` |
| `Passive_Decay_Zmath` | `0.1237` | `0.0290` |
| `SlowPassive_NoShield_Zmath` | `0.0962` | `0.0206` |
| `MidDelay_WCZero_Zmath` | `0.1240` | `0.0293` |
| `Latch_ON_Haar` | `0.1265` | `0.0207` |
| `Passive_Decay_Haar` | `0.1215` | `0.0264` |
| `MidDelay_WCZero_Haar` | `0.1253` | `0.0273` |
| `Majority_Class_Baseline (France / Q142)` | `0.3592` | `0.0000` |
| `Uniform_Random_Chance (1/8)` | `0.1250` | `0.0000` |

- **Strict Claim Boundary:** A hand-specified 8-slot bistable Landau–Ginzburg latch with lateral inhibition and occupancy gating (`no cue flag` in the ODE) retains the cue-time linear decode of `Z_L3` across 3 other-country distractor inputs and `9.0 tu` silence (`0.5060` vs `0.5230` immediate readout ceiling, **`96.7%` retention**; `+0.1468` above the `0.3592` majority-class `France` baseline). Fast passive decay (`0.1237`) and causal mid-delay `wc[:] = 0.0` ablation (`0.1240`) both collapse to uniform-random chance (`0.1250`), confirming retained information resides in `wc` rather than residual sensory state; `SlowPassive_NoShield` (`0.0962`) drops below chance due to distractor overwrite.
- **Explicit Non-Claims:** Because occupancy shielding is never released and the cue always arrives first (order never varied), this is a **primacy-only latch** holding an 8-way linear channel index — it does **not** demonstrate separating cues from distractors regardless of order, holding abstract semantic concepts independent of the linear decoder, or context release/updating. `Z_L3 - Z_HAAR` (`+0.3795`) reflects country-decodable input vs uninformative noise.

### 4C. `ZM3` — Centered `±β` EP + 2-Hop SR Selective Language Revaluation (Critic OFF at Eval)

| Arm (Held-Out Unseen Entities, SR Critic OFF at Eval) | Mean Macro Accuracy (chance `0.5000`) | SD |
|---|---:|---:|
| `PreFlip_Zmath (macro 4-lang)` | `0.7370` | `0.0455` |
| `PreFlip_Zmath (Fr/En on pre-flip targets)` | `0.6035` | `0.0515` |
| `Stale_PreFlip_Zmath (Fr/En on post-flip targets = 1 - pre)` | `0.3965` | `0.0515` |
| `PreFlip_Zmath (Fi/Ru unchanged targets)` | `0.8704` | `0.0584` |
| `PreFlip_Haar (macro 4-lang)` | `0.5011` | `0.0357` |
| `Sel_EP_SR_Zmath (macro 4-lang)` | `0.7724` | `0.0390` |
| `Sel_EP_MF_Zmath (macro 4-lang)` | `0.6023` | `0.0584` |
| `Sel_EP_PermSR_Zmath (macro 4-lang)` | `0.4266` | `0.1723` |
| `Sel_EP_SR_Haar (macro 4-lang)` | `0.4970` | `0.0366` |
| `Sel_EP_SR_Zmath (flipped Fr/En)` | `0.6933` | `0.0503` |
| `Sel_EP_MF_Zmath (flipped Fr/En)` | `0.4017` | `0.0545` |
| `Sel_EP_PermSR_Zmath (flipped Fr/En)` | `0.4839` | `0.1343` |
| `Sel_EP_SR_Zmath (unchanged Fi/Ru)` | `0.8515` | `0.0621` |
| `Sel_EP_MF_Zmath (unchanged Fi/Ru)` | `0.8029` | `0.1133` |
| `Sel_EP_PermSR_Zmath (unchanged Fi/Ru)` | `0.3692` | `0.2617` |
| `FullFlip_EP_SR_Zmath (macro 4-lang)` | `0.7012` | `0.0863` |
| `FullFlip_EP_MF_Zmath (macro 4-lang)` | `0.2953` | `0.0572` |
| `FullFlip_EP_PermSR_Zmath (macro 4-lang)` | `0.4710` | `0.1193` |
| `FullFlip_EP_SR_Haar (macro 4-lang)` | `0.5053` | `0.0407` |

- **Strict Claim Boundary:** In a 96-bond coupled U(1) oscillator body trained by deterministic gradient-flow centered `±β` EP, feeding `32` terminal language reward updates (`8 × 4` languages) as the post-flip information source through the learned country→language EMA map `M2_hat` and executing **`25` epochs × `544` entities × 3 settles of offline EP replay** produces a held-out, critic-OFF policy with selective macro 4-language accuracy **`0.7724`**. On flipped languages (`Fr/En`), `EP_SR` reaches **`0.6933`** vs the like-for-like stale pre-flip policy scored on inverted post-flip targets (`1 - 0.6035 = 0.3965`) and `EP_MF` (`0.4017`, consistent with no revaluation); on unchanged languages (`Fi/Ru`), `EP_SR` scores `0.8515` vs pre-flip `0.8704` (like-for-like delta `-0.0189`). The matched-compute MF arm (`0.6023`) receives **no post-flip entity information by design** (`w_MF` is never updated after the flip; matched compute, NOT matched information), yielding `+0.1701` across 20 seeds (`p_NB = 0.006205`).
- **Permuted-SR & Canonical-Split Limits:** `EP_SR` beats random-derangement `EP_PermutedSR` on average across 20 derangements (`+0.3458`, `p_NB = 0.0178`, BH `q_NB = 0.02492`, BY `q_NB = 0.08103`), **but does NOT replicate on the single canonical fixed split** (`raw -0.0284`, `p = 0.4066`; `macro +0.0892 [-0.0043, +0.1789]`, where `PermSR` has across-derangement SD `0.1723`). On the canonical fixed split, the preregistered macro `EP_SR - EP_MF` gain is marginal (`+0.0725 [+0.0038, +0.1382]`, from a single training draw).

## 5. Single Non-Overlapping Canonical Fixed-Split Audit (`train+val+test -> fresh_test`)

Single non-overlapping split (`ZM1/ZM2`: `n_tr = 582`, `n_fresh = 664`; `ZM3`: `n_tr = 398`, `n_fresh = 458`). Note: relative to dev calibration (`[41701, 41702, 41703]`), `85.54%` of `ZM1/ZM2` and `85.81%` of `ZM3` `fresh_test` entities appeared in at least one dev test half (§1), and `train+val+test` vs `fresh_test` also spans the `label_fallback` vs `direct_qid` boundary. Majority-class (`France`) baseline on canonical `fresh_test` is **`0.3584`**; canonical `ZM2` immediate-readout ceiling is **`0.4202`** vs `Latch_ON = 0.4172` (`99.28%` retention).

| Canonical Fixed-Split Contrast | Diff | 95% Entity Boot CI | Wins (`n10/n01`) | Exact McNemar `p` |
|---|---:|---|---:|---:|
| `ZM1: SNR - Random (All fresh_test)` | `+0.0738` | `[+0.0512, +0.0979]` | `57/8` | `3.163e-10` |
| `ZM1: SNR - BareDeltaUnit (All fresh_test)` | `+0.0346` | `[+0.0181, +0.0512]` | `27/4` | `3.395e-05` |
| `ZM1: SNR - BareDeltaRaw (All fresh_test) [post-hoc]` | `+0.0271` | `[+0.0136, +0.0422]` | `20/2` | `0.0001211` |
| `ZM1: BareDeltaRaw - BareDeltaUnit (All fresh_test) [post-hoc]` | `+0.0075` | `[-0.0015, +0.0166]` | `7/2` | `0.1797` |
| `ZM1: SNR - Blind (All fresh_test)` | `+0.0858` | `[+0.0633, +0.1099]` | `64/7` | `1.26e-12` |
| `ZM1: SNR Z_L3 - Haar (All fresh_test)` | `+0.3479` | `[+0.3027, +0.3916]` | `274/43` | `2.606e-42` |
| `ZM2a: Latch - Passive (fresh_test)` | `+0.3087` | `[+0.2651, +0.3524]` | `243/38` | `9.52e-38` |
| `ZM2b: Latch - MidDelay_WCZero (fresh_test)` | `+0.3057` | `[+0.2620, +0.3494]` | `242/39` | `5.965e-37` |
| `ZM2s: Latch - SlowPassive_NoShield (fresh_test)` | `+0.2726` | `[+0.2304, +0.3163]` | `216/35` | `5.158e-33` |
| `ZM2s: Latch Z_L3 - Haar (fresh_test)` | `+0.3027` | `[+0.2590, +0.3464]` | `239/38` | `8.516e-37` |
| `ZM3: EP_SR - EP_MF (raw non-prereg, Fr-weighted)` | `+0.1681` | `[+0.1069, +0.2293]` | `150/73` | `2.765e-07` |
| `ZM3: EP_SR - EP_PermSR (raw non-prereg)` | `-0.0284` | `[-0.0895, +0.0328]` | `98/111` | `0.4066` |
| `ZM3: EP_SR Z_L3 - Haar (raw non-prereg)` | `+0.1135` | `[+0.0590, +0.1681]` | `112/60` | `8.995e-05` |

- **Canonical Fixed-Split Preregistered `ZM3` Macro 4-Language Endpoint (1 training run / 1 derangement):** `EP_SR - EP_MF = +0.0725 [+0.0038, +0.1382]` (marginal; raw `p = 2.765e-07` above is non-preregistered and France-weighted), `EP_SR - EP_PermSR = +0.0892 [-0.0043, +0.1789]` (**fails to replicate**), `EP_SR_Zmath - EP_SR_Haar = +0.1174 [+0.0228, +0.2109]` (means: SR `0.6946`, MF `0.6221`, PermSR `0.6054`, Haar `0.5772`).

## 6. Complete Methodological & Technical Disclosures

1. **Finite-Corpus & Dev/Fresh Overlap:** Repeated 50/50 splits overlap ~50% across seeds (addressed via Nadeau–Bengio `p_NB` and single canonical split), and `85.54%` (`ZM1/ZM2`) / `85.81%` (`ZM3`) of canonical `fresh_test` entities appeared in at least one dev test half (`[41701, 41702, 41703]`). `top8` / `zm3_top8` class vocabularies were chosen from whole-corpus label frequencies (no `Z` values used).
2. **Upstream `Z_L3` Provenance:** Per frozen `v4_frozen_provenance.json`, `Z_L3_fc_lohe_g10` has `0.0%` Wikidata target-label hits and `8.96%` residual Wikipedia target-word hits; leakage-free claims hold conditionally on that frozen upstream manifold.
3. **`ZM1` Train-LOO Details:** Train LOO skips singleton `(p, v)` values (`val_cnt <= 1`) that test observations can use (mild train/test mismatch), and assumes `(p, v)` appears at most once per entity in train claims.
4. **`ZM2` Distractor Independence:** ZM2 trials share distractor entities drawn from the test pool, so entity-level McNemar independence is approximate.
5. **`ZM3` Dynamics & Labeling:** `M2_hat` is an order-dependent EMA (`alpha = 0.15`), language labels take the first-listed Wikidata value on multilingual entities (Canada/Switzerland), and deterministic gradient-flow EP is used (not stochastic Boltzmann sampling).
6. **Observatory Replay (`artifacts/d417_zmath_bridge_replay.jsonl`):** Records `84` frames (`d414` schema-validated) using live `ZM2` ODE trajectories (`42` frames), live `ZM1` probe SNR scores (`20` frames, with visual node-amplitude/edge encodings), and live `ZM3` settled oscillator phases (`22` frames across `21` replay epochs on a separate replay RNG stream, where frames `18–20` are labeled `heldout_critic_off_eval` while continuing epoch steps and `ep_invariant_ok` is a fixed metadata flag).
7. **Supersession of Frozen Locked-Code Docstrings:** Because locked execution files (`d417_data.py`, `d417_engine.py`, `run_d417.py`) cannot be edited after `PREREG_LOCK.json`, this `REPORT.md` formally supersedes earlier phrasing in their docstrings, specifically: `"100% unseen fresh Wikidata cohort"`, `"100% REAL ... zero synthetic"`, `"Boltzmann"`, `"exact finite-difference"`, `"semantic concepts"`, and `"m = 13"` (actual secondary family is `m = 14`).

## 7. Cryptographic Provenance & Digests

### 7A. Pre-Fresh Locked Artifacts Verified Bit-for-Bit Against `PREREG_LOCK.json` (`4/5` in-place + `1/5` archived verbatim)

| Locked Artifact | SHA-256 |
|---|---|
| `d417_data.py` | `7245771947ef05a9a4dcd79f44d158e9c56f6d4e132b25da4c486f6e9eeabb37` |
| `d417_engine.py` | `6edba8b438127c08f36d8e59748405d88d93c043147db4f24177c3ffd2363608` |
| `results_dev.json` | `47f50fcea2359b52de986e9702f8d15e2691d9bb39b55bc9bc181ca86efccdac` |
| `reviews/generate_report_locked_827d88ef.py (pre-fresh locked generate_report.py)` | `827d88ef65bd50984254ccf044b98aebcc3f74ca045aa3d90aad41f04b7b39f4` |
| `run_d417.py` | `e670d9b0230252841414ab371d86162f0890d2c461f7629cff7e7a05a5d1c1cb` |

### 7B. Lockfile & Confirmatory Run Outputs

| Confirmatory Artifact | SHA-256 |
|---|---|
| `PREREG_LOCK.json` | `e68c153b61593b594896274a165fb389c26d2fa06b2570864573eaa5dee0cc17` |
| `artifacts/d417_zmath_bridge_replay.jsonl` | `2f464031ecd8b33396a410532303e91458a23b0eeebc09889d3607e4321488f6` |
| `determinism_s41711_py.json` | `65471004584424570267c3586f88f0f7b81577183458e08ace015f6e9597052a` |
| `determinism_s41711_pyO.json` | `46b6fe0eb5e89f2ed1222adf05bc885ae14632850bd9c245fce361c1b108a984` |
| `results_d417.json` | `967cd6e820883411f62a80c3be8f3c12246ec7a8a6f34994862635ee114a9710` |

### 7C. Post-Hoc Reporter, R1 Diagnostics & Unlocked Dev Scratch Digests

| Post-Hoc / Auxiliary Artifact | SHA-256 |
|---|---|
| `dev_calibrate_d417.py (unlocked dev scratch; mtime 2026-11-28T21:01:42Z)` | `aac075af5f8e483a5cf8a0d32c550d289b9e00046ef582284695af53963724ce` |
| `dev_proto_d417.py (unlocked dev scratch; mtime 2026-11-28T20:58:27Z)` | `e348dd86ba2b9d8e9d9990d067e116bc8e1c0c793301ca187035600cb8ac1464` |
| `dev_proto_zm3.py (unlocked dev scratch; mtime 2026-11-28T21:00:00Z)` | `a9b458e28640ee22b853e0ea6a58929e14c1d81bc10ad263682e90661f66a3ea` |
| `generate_report.py (post-hoc patched reporter)` | `cadc13d4c81d60c0912a0deff58e6e8539cf05a9c5c63b168d530cdd58fad140` |
| `reviews/r1_audit_diagnostics.json` | `259ee50606731cb74ae33b4fb05d378106ee5237ce514d4118f1a3808dfecce8` |
| `reviews/run_r1_diagnostics.py` | `5f2020c2534a7898fa0168b71b40a6dee925d5d068f711c3b9134c4b532dcff9` |
