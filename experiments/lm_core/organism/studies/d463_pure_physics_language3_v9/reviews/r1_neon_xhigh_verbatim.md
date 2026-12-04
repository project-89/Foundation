# Cold-Start Read-Only External Referee Audit — Stage S23 (`d463_pure_physics_language3_v9`)

**Role:** Independent, Hostile, Strictly Read-Only External Scientific Referee  
**Target Milestone:** `LANGUAGE-3`  
**Study Directory:** `/Users/parzival/workspace/oneirocom/project89/coherence-lattice/foundation/experiments/lm_core/organism/studies/d463_pure_physics_language3_v9`  
**Canonical Spine (`living-mind`):** `/Users/parzival/workspace/oneirocom/project89/coherence-lattice/living-mind`  
**FoldCore Archive (`coherence-compression`):** `/Users/parzival/workspace/oneirocom/project89/coherence-lattice/coherence-compression`  
**Read-Only Verification:** All commands executed with `PYTHONDONTWRITEBYTECODE=1` (and `pytest -p no:cacheprovider`). Verified post-audit: `living-mind` dirty lines = `0`, `coherence-compression` dirty lines = `0`, study file count unchanged (`19` entries).

---

## Executive Summary

Every pillar of Stage S23 (`d463_pure_physics_language3_v9`) was independently live-verified directly against disk artifacts, source code, raw binary token/manifold caches, and fresh execution under `python3 -O`. **Zero Blockers (0B)** and **Zero Majors (0M)** were found. Six non-blocking **Minor (6m)** documentation/hygiene/interpretive caveats are catalogued below (most notably a stale `q_w = 0.9945` typo in one bullet of `REPORT.md:13` / `run_d463.py:931` despite `q_w = 0.9935` being accurately recorded in `PREREGISTRATION_D463.md`, `VAL_DEV_TUNING_LOG.json`, `d463_spectral_manifold_meta.json`, `d463_atlas.py:641`, and `REPORT.md:11,33`; stale `d459`–`d461` docstrings/comments across study `.py` files; and small-sample `n=2` power in the sealed compositional-affirmative subset).

All `6/6` primary confirmatory contrasts pass exact `2^20` two-sided Wilcoxon signed-rank tests under Holm–Bonferroni correction (`p_holm <= 8.308e-3`), all `14/14` preregistered integrity & physics gates pass, improper-reflection (`det = -1`) live-THOUGHT Gate 18 equivariance holds to `<= 1.33e-15` on a fresh independent Haar draw, and live `python3 -O` execution of confirmatory Seed `46311` reproduces the exact 64-character SHA-256 hash (`b410fef8107db696a815346d7c85b83d9aadc5a3d34b063fd362c154d9ae3118`).

---

## Pillar-by-Pillar Live Verification Results

### 1. Cryptographic Custody & Chronology — **PASS (0B / 0M)**
- **27/27 Locked Files (`PREREG_LOCK.json` vs disk):** All 27 entries verified for exact SHA-256 and `size_bytes` (`mismatches = 0`). Independently verified lock coverage: `0` unlocked `.py` files in `d463_pure_physics_language3_v9/`, `0` unlocked `.py` files in `living-mind/living_mind/`, and `0` unlocked files in `cache/`.
- **Sealed Test & 8/8 Binary/JSON Caches (`PREREG_LOCK.json` vs disk vs `PREREGISTRATION_D463.md` vs `d463_corpus_manifest.json`):**
  - `d463_test_episodes_SEALED.json`: `c4844d288e789b6c3baf47a974856cc8d8705e8c0778e7852bb864b5ea9333b3` — exact match across disk, `PREREG_LOCK.json`, `d463_corpus_manifest.json`, and `PREREGISTRATION_D463.md`.
  - All 8 caches (`d463_spectral_manifold.npz`, `d463_epoch0_fixture.npz`, `d463_org_mkn4.npz`, `d463_ext_fluency_mkn4.npz`, `d463_corpus_tokens.npz`, `d463_val_episodes.json`, `d463_ext_cal_holdout.json`, `d463_train_lexicon.json`): `8/8` exact SHA-256 matches against both `PREREG_LOCK.json` and `PREREGISTRATION_D463.md`, all strictly pre-lock.
- **Monotonic Chronology (Unix mtimes):**
  - `1796392503.632` `cache/d463_test_episodes_SEALED.json` (`-7107.02s` pre-lock)
  - `1796392503.764` `cache/d463_corpus_manifest.json`
  - `1796398981.057` `cache/d463_spectral_manifold.npz` (`-629.60s` pre-lock)
  - `1796399107.653` `VAL_DEV_TUNING_LOG.json`
  - `1796399524.293` `GALLERY_DEV_VAL.md`
  - `1796399602.883` `PREREGISTRATION_D463.md` (latest locked file, `-7.77s` pre-lock)
  - `1796399610.655` `PREREG_LOCK.json` (`locked_at_unix = 1796399610.614690`, diff `+0.04s`)
  - `1796401513.688` `results_d463.json`, `SPEECH_GALLERY.md` (`+1903.03s` post-lock)
  - `1796401513.689` `REPORT.md` (`+1903.03s` post-lock)
  - Zero post-lock mutations of any locked file.
- **Upstream Git HEADs & Cleanliness:**
  - `living-mind`: `de936b933a1bee32be12dcd3285f9547e0e0fe8a` — exact match with `PREREG_LOCK.json` & `PREREGISTRATION_D463.md`, `0` dirty lines (completely unmodified).
  - `coherence-compression`: `7360afc65d4c542310e21cf5a8397f338065b765` — exact match with `PREREG_LOCK.json` & `PREREGISTRATION_D463.md`, `0` dirty lines.
  - `foundation`: `72740286da71621dde51ef7f86112c2b529a0358` — exact match with `PREREG_LOCK.json` & `PREREGISTRATION_D463.md` (untracked study directory only).

---

### 2. Corpus Zero-Overlap & Provenance — **PASS (0B / 0M)**
Independently audited directly on `cache/d463_corpus_tokens.npz`, `cache/d463_val_episodes.json`, `cache/d463_test_episodes_SEALED.json`, `cache/d463_ext_cal_holdout.json`, `cache/d463_corpus_manifest.json`, `d463_corpus.py`, and all 14 prior eval JSONs from `d457`–`d462`:
- **5 Disjoint Splits & Counts:** `val_dev` (`303` docs, `2,379` sents: `wt103=120, ptb=74, brown=36, gutenberg=73`), `test_sealed` (`271` docs, `2,154` sents: `wt103=120, ptb=75, brown=29, gutenberg=47`), `ext_cal_holdout` (`70` sents across `30` docs: `wt103=19, ptb=18, brown=30, gutenberg=3`), `train_combined` (`28,140,737` tokens), `ext_fluency_ref` (`6,432,081` tokens).
- **Zero Prior `d457`–`d462` Eval Overlap:** Independently scanned `14` prior eval/cal JSON files across `d457..d462` (`4,216` unique `doc_id`s); exact overlap with `d463`: `cal = 0`, `val = 0`, `test = 0`.
- **Zero Doc & Source Overlap:** Independently verified `0` `doc_id` overlap and `0` `source_id` overlap across all 4 domains between `val_dev`, `test_sealed`, and `ext_cal_holdout`, and `0` across all 10 split pairs in `d463_corpus_manifest.json` & `d463_corpus.py`.
- **100% Pure Book-Disjoint Gutenberg Fiction & Clean Nonfiction Brown:**
  - Verified directly from `source_id`s: `val_dev = ['gutenberg_fiction:gutenberg_book:edgeworth-parents']`, `test_sealed = ['gutenberg_fiction:gutenberg_book:chesterton-ball']`, `ext_cal_holdout = ['gutenberg_fiction:gutenberg_book:austen-persuasion']`; `train_org` uses 6 distinct novels and `ext_fluency_ref` uses `melville-moby_dick` + `carroll-alice` (zero Brown fiction mixed in).
  - Brown nonfiction uses 9 expository categories split strictly by source file ID (`val=18, test=15, cal=5` distinct files, `0` pairwise overlap).
  - Verified `wt103` reads `data/0` only (`data/2` test untouched) and `0` internal project docs exist in `d463_corpus.py` or eval/cal files.
- **Triple Zero 8-Gram Overlap (Independently Recomputed Against Raw Binary Streams & Eval JSONs):**
  - Eval-vs-eval (`val_dev`, `test_sealed`, `ext_cal_holdout`): `0` word-8-gram, `0` alnum-8-gram, and `0` BPE-8-gram overlap across all 3 pairs.
  - Against `train_combined` (`28,140,737` tokens): `0` BPE-8-gram hits and `0` word/alnum-8-gram hits for `val_dev` (`42,017` 8-grams / `2,379` sents), `test_sealed` (`37,572` / `2,154`), and `ext_cal_holdout` (`1,198` / `70`).
  - Against `ext_fluency_ref` (`6,432,081` tokens): `0` BPE-8-gram hits and `0` word/alnum-8-gram hits for `val_dev`, `test_sealed`, and `ext_cal_holdout` (confirming `ext_cal_holdout` is `0%` in-sample for `ext_fluency_mkn4`).

---

### 3. Physics Purity, AST Gate, Dual-Mode `living-mind` Tests, `.npz` Accounting & `PoisonMKN4` — **PASS (0B / 0M)**
- **AST Gate:** Ran `PYTHONDONTWRITEBYTECODE=1 python3 ci/check_ast_invariants.py --extra-dir .../d463_pure_physics_language3_v9`:
  - Output: `AST_AND_PURITY_GATE_PASS: 0 violations across 10 living_mind/ core files (strict function-scoped argmax/np.sort check); + 7 extra CLI file(s) verified for PII/ML-import/bare-assert purity (selector check applies to living_mind/ core only)`.
  - Verified zero `SyntaxWarning` across all 7 study `.py` files.
- **Dual-Mode `living-mind` Pytest:**
  - `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider -q`: **`29 passed in 8.72s`**.
  - `PYTHONDONTWRITEBYTECODE=1 python3 -O -m pytest -p no:cacheprovider -q`: **`29 passed in 8.87s`**.
- **Exact `.npz` Parameter & Dtype Accounting (`cache/d463_spectral_manifold.npz`, `136.977710 MiB`):**
  - `float32`: `35,738,402` (`U_cent` 6,432,896 + `W_cent` 6,432,896 + `U_syn` 9,649,344 + `W_syn` 9,649,344 + `B_lag2` 36,864 + `piv_left` 1,572,864 + `piv_right` 1,572,864 + `centers_syn` 24,576 + `B_syn_2` 4,096 + `G_syn` 262,144 + `log_p1` 50,257 + `shannon_info` 50,257).
  - `float64`: `27,265` (`Q_rebase` 16,384 + `w_pol` 3,840 + `w_pol_syn` 2,304 + `w_pol_u` 1,920 + `w_pol_usyn` 1,152 + `mu_x_freq` 640 + `pol_thresh` 1 + `e_pol_fold` 128 + `w_corr_curr` 640 + `u_junc` 128 + `v_pred_orth` 128).
  - **Live continuous total:** `35,738,402 + 27,265 = 35,765,667` (exact match).
  - **Discrete/metadata total:** `100,770` (`pivot_ids` 256 int32 + `uni_cnt` 50,257 int64 + `is_cont_mask` 50,257 uint8) (exact match).
  - **Grand total:** `35,866,437` elements (exact match with `PREREGISTRATION_D463.md`, `REPORT.md`, and `d463_spectral_manifold_meta.json`).
- **`PoisonMKN4` Zero-Access Guarantee:**
  - Code-level audit of `d463_voice.py` confirms `self.mkn4_prior` is only ever referenced at line 57 (`__init__`) and lines 564–565 (`if use_mkn4_prior and self.mkn4_prior is not None:`), and all pure-physics arms in `d463_probes.py` pass `use_mkn4_prior=False`.
  - Live test: executed `verify_poison_mkn4_zero_access` (`True`) AND ran a full 24-prompt (`16` stored + `8` OOD) `FactoredSpectral_C0` Seed `46311` pass with `mkn4_prior=_PoisonMKN4()` (`24/24` succeeded with `0` accesses), AND confirmed `_PoisonMKN4()` genuinely raises `RuntimeError("POISON_MKN4_VIOLATION...")` when `use_mkn4_prior=True`.

---

### 4. Protocol Honesty & Tuning Parity (`val_dev` → `test_sealed`) — **PASS (0B / 0M / 6m)**
- **100% `VAL_DEV_TUNING_LOG.json` ↔ `d463_probes.py` Parity:** Programmatically verified exact equality (`best_val_dev == registered == code`) across all 16 registered constants:
  - `L3-1`: `VAL_TUNED_L31_C0_HBAR = 0.28`, `VAL_TUNED_L31_ARGMAX_THRESH = 0.36`, `VAL_TUNED_L31_MATCHED_ARGMAX_THRESH = 0.365` (exact midpoint of `0.35618` & `0.37397`).
  - `L3-2`: Fixed `VAL_TUNED_SCHMITT_THETA = 0.30`, `VAL_TUNED_SCHMITT_DELTA = 0.45` (zero test-time grid).
  - `L3-4`: `Val1D = 0.95`, `Val2D = [0.95, 0.0]`, `Val3D = [0.95, 0.0, 0.65]`, `Val_1EMA_c = [0.7, 0.005, 0.65]`, `Val_1EMA_1gd = [0.7, 0.001, 0.65]`, `Val_1EMA_abs = [0.85, 0.005, 0.9]`, `Val_3Scalar_EMA = [0.0, 0.0, 0.5, 0.01, 0.78]`, `ValTuned_PerPageTable = [0.5, 0.002]`, `ValTuned_VectorEMA_128D = [0.96, 0.05]`.
  - `L3-5`: `VAL_TUNED_ONLINEDEDUP_THRESH = 0.54`.
  - `L3-6`: `VAL_TUNED_L36_RIDGE_LAMBDA = 2.0`.
- **Dual-Chart Smooth 6-Pair `tanh` Consensus Polarity Dipole & `L3-3` Zero-Noise Primary:**
  - Independently recomputed directly from `d463_spectral_manifold.npz`: `pol_thresh(q_w=0.9935) = 3.40229884` (matches stored `3.40229883`, `diff = 7.01e-9` float32/float64 rounding), `pol ⊥ corr` residual = `1.301e-18` (`1.084e-19` build-time), held-out unseen negation `AUC = 0.95119048` (`28` unseen vs `30` aff; `0` extra seeds beyond the 6 minimal pairs), `corr(' only') = +1.0136`, `corr(' just') = +0.8871`, `corr(' merely') = +0.7875`, `corr(' exactly') = +0.4483` (cleanly separated by `corr_thresh = 0.60`).
  - Verified `d463_voice.py` restricts right-clitic `pol_z_u_all` strictly to `is_clitic_cont_mask` (`s.startswith("'")`), applies identical `open_idx = self.open_class_with_neg_mask` to both Mouth arms, and `d463_probes.py` runs `L3-3` primary at `sigma_vseq = 0.0`, `pol_noise_mode = "none"`, `suppress_aff_polarity = False`. Verified all 27 non-clitic held-out unseen negation tokens satisfy `shannon_info >= 9.145 >= 6.75` and `open_class_with_neg_mask == True`.
- **`L3-4` 8-Session Domain-Symmetric Unseen-Page Generalization:**
  - Verified live on Seed `46311` (`8 × 12 = 96` Phase-2 turns): Phase-2 `best_pid` overlap with Phase-1 = **`0/96`**; Phase-2 `U` vs `R` distributions are identically symmetric (`entity_grounding`: `1.0000` vs `1.0000`, min `1.0000`; `peak_coherence`: `0.6803` vs `0.6803`; `runner_up_margin`: `0.3403` vs `0.3403`). Thus neither `ValTuned_PerPageTable` (`-0.4849`) nor any scalar/EMA comparator can separate `U` from `R`, whereas `Full_12D_SO12` transfers directional distrust via `U_oja` (`risk_dir(U)=0.371` vs `risk_dir(R)=0.163`, `+0.1167` utility, Role A `+0.1344`, Role B `+0.0990`). Unconstrained 128D `ValTuned_VectorEMA_128D` (`+0.1568`) is candidly disclosed.
- **`L3-5`, `L3-6`, `G14`, `REPORT.md`, & `SPEECH_GALLERY.md`:**
  - Verified `L3-5` beats `ValTuned_OnlineDedup` (`0.8557`) and per-seed `Oracle_OnlineDedup` (`0.8654`) by `+0.0786`; `L3-6` beats `Hebbian_1Step` (`+0.0977` vs `+0.1173`, `+0.0196`) and is at parity with `Ridge_Offline(lambda=2.0)` (`+0.1101`, `+0.0072`).
  - Verified `G14` `syn_pmi` logistic `1 / (1 + exp(-1.8 * syn_pmi))` is strictly zero-MI centered and source-blind; verified `(pos - 1 == start)` BPE fix clears interior scientific syllables (`Cortinariaceae`, `Peniophoraceae` → `False`) while still flagging word-initial function splices (`theumin`, `alsoctic`, `Shectic` → `True`), duplicated sub-stems (`Mervilleerville` → `True`), and suffix splices (`activityers` → `True`).
  - Verified `SPEECH_GALLERY.md` and `REPORT.md` match `_write_gallery_md(rows)` and `_write_report_md(summary)` byte-for-byte, and `L3_1_Human_Reference_ext_nll == L3_1_FactoredSpectral_C0_human_nll == 6.347722` (`diff = 0.0`).

---

### 5. Independent Statistical & Live Execution Verification — **PASS (0B / 0M)**
- **Independent Exact `2^m` Brute-Force Enumeration Wilcoxon Signed-Rank + Holm–Bonferroni + BH-FDR (recomputed from `results_d463.json["rows"]`, `n = 20` seeds `46311..46330`):**

| ID | Mean Δ | SD (`ddof=1`) | Pos/Neg/Tie | Exact `p` | `p_holm` / `q_bh` | Matches JSON & `REPORT.md` |
|---|---:|---:|---:|---:|---:|---|
| `L3-1` | `+0.099245` | `0.043252` | `20/0/0` | `1.907349e-06` | `1.144409e-05` (`p_holm`) | **EXACT** |
| `L3-2` | `+0.200000` | `0.000000` | `20/0/0` | `1.907349e-06` | `1.144409e-05` (`p_holm`) | **EXACT** |
| `L3-3` | `+0.102083` | `0.069558` | `18/1/1` | `2.288818e-05` | `6.866455e-05` (`p_holm`) | **EXACT** |
| `L3-4` | `+0.112500` | `0.105453` | `15/3/2` | `3.509521e-04` | `7.019043e-04` (`p_holm`) | **EXACT** |
| `L3-5` | `+0.075972` | `0.038055` | `19/1/0` | `9.536743e-06` | `3.814697e-05` (`p_holm`) | **EXACT** |
| `L3-6` | `+0.019035` | `0.027768` | `16/4/0` | `8.308411e-03` | `8.308411e-03` (`p_holm`) | **EXACT** |
| `S1` | `+0.608333` | — | `20/0/0` | `1.907349e-06` | `3.814697e-06` (`q_bh`) | **EXACT** |
| `S2` | `+0.063818` | — | `17/3/0` | `2.670288e-05` | `4.005432e-05` (`q_bh`) | **EXACT** |
| `S3` | `+0.220903` | — | `20/0/0` | `1.907349e-06` | `3.814697e-06` (`q_bh`) | **EXACT** |
| `S4` | `+0.554151` | — | `20/0/0` | `1.907349e-06` | `3.814697e-06` (`q_bh`) | **EXACT** |
| `S5` | `-0.008833` | — | `1/8/11` | `2.734375e-02` | `3.125000e-02` (`q_bh`) | **EXACT** |
| `S6` | `+0.095703` | — | `6/0/14` | `3.125000e-02` | `3.125000e-02` (`q_bh`) | **EXACT** |

- **All 14/14 Gates (`G1..G14`):** Independently recomputed from `results_d463.json["rows"]` + live `verify_poison_mkn4_zero_access` → **`14/14 PASS`**, exact match with `results_d463.json` and `REPORT.md`.
- **Independent Live Improper-Reflection (`det = -1`) Gate 18 Equivariance Test:**
  - Fresh Haar improper reflections (`det(Q128) = -1.000000`, `orth_err = 1.22e-15`; `det(Q192) = -1.000000`, `orth_err = 1.33e-15`), from-scratch independent ingestion of 4 sealed episodes + live EP + polar Oja Stiefel + live `update_homeostat_and_thought=True`:
  - `K_err = 4.441e-16`, `W_ep_err = 4.120e-16`, `U_oja_err = 9.064e-16`, `h_raw_err = 2.776e-16`, `s_self_err = 1.332e-15`, `g_speak_err = 8.882e-16` (all `< 1e-12` by ~3 orders of magnitude).
  - Exact text parity = `4/4`, `nonabstain = 2`, wrong-frame `ignited = 0`, wrong-frame `parity = 0`.
- **Independent Live `python3 -O` Seed `46311` Reproduction:**
  - Executed: `PYTHONDONTWRITEBYTECODE=1 python3 -O .../run_d463.py --one-seed-hash 46311 test_sealed`
  - Observed SHA-256: `b410fef8107db696a815346d7c85b83d9aadc5a3d34b063fd362c154d9ae3118`
  - Stored `results_d463.json` (`py_hashes_first3[0]` & `pyo_hashes_first3[0]`): `b410fef8107db696a815346d7c85b83d9aadc5a3d34b063fd362c154d9ae3118`
  - Reported `REPORT.md`: `b410fef8107db696...` — **EXACT 64/64 HEX BIT-PARITY**.

---

## Classified Findings

### Blockers (B)
- **None (0).**

### Majors (M)
- **None (0).**

### Minors (m)
- **`m1` — Stale bullet prose in `REPORT.md:13` (`run_d463.py:931`):** Bullet `(a)` under "Transparent Disclosure of `d460`/`d461`/`d462`-Informed Updates" prints `q_w = 0.9945` and omits the `+ 0.30*Σ_384_syn` / `+ 0.30*Σ_192_usyn` dual-chart blend, the `d463_voice.py` `is_clitic_cont_mask`/unified `open_idx`/`corr_thresh=0.60` updates, and the `(pos - 1 == start)` BPE fix. Non-blocking because the actual locked code (`d463_atlas.py:641`), `.npz` (`pol_thresh = 3.40230`), `d463_spectral_manifold_meta.json`, `VAL_DEV_TUNING_LOG.json`, `PREREGISTRATION_D463.md` (Section 1 & 3), and `REPORT.md:11,33` all accurately specify `q_w = 0.9935` and the dual-chart architecture.
- **`m2` — Stale `d459`–`d461` docstrings/comments/helper names across study scripts:** Non-executing docstrings/comments retain legacy stage descriptions in `d463_atlas.py:6-14,462` (`q_w = 0.9930`, `35,857,861`, `$O(192)×O(192)`), `d463_voice.py:5-10,152` (`q_w = 0.9930`, nonexistent `pol_bidir_scale`), `d463_corpus.py:3-21,164,508` (`austen-emma`/`melville-moby_dick`, Brown fiction, `d463_ext_human_cal.json`), `d463_evaluators.py:5-6` (`d463_ext_human_cal.json`), `d463_probes.py:6-37,797,949-958,1767` (`RecallOnly_ArgmaxKNN` inside `best_ctrl`, 4-session/8+16-turn comment, `run_single_seed_d461`), and `run_d463.py:505` (`t_i >= 8` comment above `t_i >= 12` code). Zero runtime impact.
- **`m3` — Small sample sizes in two secondary/sub-split pools:** On `test_sealed`, `comp_aff_pool` inside `G9` contains only `n = 2` sentences (both scored correctly → `1.0000`, candidly disclosed as `n=2` in `REPORT.md:64`), and after strict exclusion of `4,216` prior `d457..d462` eval `doc_id`s, `ext_cal_holdout` contains `70` sentences with `n = 3` in `gutenberg_fiction` (candidly disclosed in `d463_corpus_manifest.json` & `VAL_DEV_TUNING_LOG.json`). Primary pools (`unseen_pool = 89`, `noncontr_unseen_pool = 24`, `test_sealed` Gutenberg = `47` docs / `381` sents) are well-powered.
- **`m4` — Minor regex hygiene in `_CORE_NONCONTR_UNSEEN_RE` (`d463_probes.py:727`):** The regex lists `unable` (a seed-6 token, harmless because `classify_negation_heldout_status == "heldout_unseen_neg"` excludes seed-6 tokens; independently verified `0/24` `unable` hits in `noncontr_unseen_pool`) and omits `neither` and `failed` (which are in `_EVAL_HELDOUT_UNSEEN_NEG`, though `neither...nor` items still match via `nor`).
- **`m5` — Interpretive nuance on zero-noise `L3-3` Mouth gain & `L3-4` half-sample Role B variance:** In `L3-3` (`sigma = 0.00`), `Full_Z2` gains `+0.2750` on `neg` (`0.9542` vs `0.6792`) at a `-0.0708` specificity cost on `aff` (`0.8417` vs `0.9125`, net `+0.1021`); Seed `46311` inspection confirms `No_Z2_KeepNegInVSeq` genuinely emits unseen negations from `v_seq`, with misses primarily occurring when the negation appears late in longer sentences relative to `max_tokens = 20` or as capitalized stems (`Wouldn't`), whereas `Full_Z2`'s folded `$Z_2$` channel realizes `' not'` within `step <= 10`. In `L3-4`, both counterbalanced roles have positive full utility (`role_a = +0.1344`, `p = 3.83e-4`; `role_b = +0.0990`, `p = 2.74e-2`) and positive mean diffs (`role_a_diff = +0.1146`, `p = 1.46e-3`; `role_b_diff = +0.0750`, `12/8/0`, `p = 0.065`), with combined `L3-4` cleanly passing (`+0.1125`, `15/3/2`, `p_holm = 7.019e-4`).
- **`m6` — Minor naming/precision notes:** The confirmatory JSON artifact on disk is named `results_d463.json` (not `results_d463_confirmatory.json`, confirmed `split == 'test_sealed'`, `seeds 46311..46330`); and `PREREGISTRATION_D463.md:21` cites `<= 1.22e-15` for polarity field improper-reflection error whereas a fresh random Haar draw observed `7.08e-15` (still float64 machine precision, `> 100×` below the `1e-12` Gate 18 bound).

---

## Final Verdict
Counts: 0 Blocker / 0 Major / 6 Minor
Disposition: APPROVE LANGUAGE-3
