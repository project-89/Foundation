# Cold-Start Read-Only R1 Independent Scientific & Code-Forensics Audit — Stage S20 (`d460_pure_physics_language3_v6`)

**Audit Mode:** Strictly read-only (`PYTHONDONTWRITEBYTECODE=1`, `pytest -p no:cacheprovider`); zero files created, modified, or deleted across `foundation`, `living-mind`, `coherence-compression`, or `coherence-lattice`.

---

## 1. Independent Verification Results (Checklist 1–4)

### 1.1 Cryptographic Lock, Git HEADs & Chronology — **PASS**
- **Locked files (`PREREG_LOCK.json`):** Recomputed SHA-256 and byte sizes of all **26/26** locked files (`foundation`, `living-mind`, `coherence-compression`) — **0 mismatches**.
- **Binary/JSON caches & sealed test:** Recomputed SHA-256 of all **7/7** `binary_cache_expected_sha256` artifacts (`d460_spectral_manifold.npz`, `d460_epoch0_fixture.npz`, `d460_org_mkn4.npz`, `d460_ext_fluency_mkn4.npz`, `d460_corpus_tokens.npz`, `d460_val_episodes.json`, `d460_ext_human_cal.json`) plus `cache/d460_test_episodes_SEALED.json` (`432bde075cc7d36b...`) — **0 mismatches**.
- **Git HEADs & status:**
  - `living-mind`: HEAD `de936b933a1bee32be12dcd3285f9547e0e0fe8a` (**MATCH**, clean `0` porcelain lines).
  - `coherence-compression`: HEAD `7360afc65d4c542310e21cf5a8397f338065b765` (**MATCH**, clean `0` porcelain lines).
  - `foundation`: HEAD `72740286da71621dde51ef7f86112c2b529a0358` (**MATCH**; `17` working-tree porcelain items: `2` unrelated modified Lean files plus untracked docs/studies `d453..d460`, noted as Minor).
- **Filesystem mtime chronology:** All 10 study source/prereg/tuning/gallery files, all 12 `cache/*` files, and all locked `living-mind` + `coherence-compression` files satisfy `mtime <= PREREG_LOCK.json` (`-2818.4s` to `-2.6s`). All 3 confirmatory outputs (`results_d460.json`, `REPORT.md`, `SPEECH_GALLERY.md`) satisfy `mtime > PREREG_LOCK.json` (`+1805.5s`) — **0 chronology violations**.

### 1.2 Corpus Zero-Overlap & Leakage Forensics — **PASS**
- **Prior study exclusion (`d457`, `d458`, `d459`):** Directly loaded all 6 prior episode caches (`2,026` unique pooled `doc_id`s). Confirmed **0 overlap** with `d460_val_episodes.json` (`368` docs) and **0 overlap** with `d460_test_episodes_SEALED.json` (`362` docs).
- **Split & novel isolation:** `val_dev` (`239` `source_id`s) and `test_sealed` (`238` `source_id`s) have **0 `doc_id`** and **0 `source_id`** overlap. Confirmed untouched Gutenberg eval novels (`val_dev`: `austen-emma`; `test_sealed`: `melville-moby_dick`).
- **Direct 8-gram isolation audit against `d460_corpus_tokens.npz`:**
  - **BPE-token 8-grams:** **0 exact hits** across all 5 evaluation split pairs (`train_wt103`, `train_new_domains`, `train_combined`, `ext_fluency_ref` vs `val_dev` & `test_sealed`; and `val_dev` vs `test_sealed`).
  - **Word 8-grams:** **0 exact hits** under `d460_corpus._WORD_NORM_RE` (`[a-z0-9']+`) across all 5 evaluation pairs. (Under stricter apostrophe/hyphen-splitting `[a-z0-9]+`, 3 possessive/hyphenated 7-word phrases like `"released as the band's first single in"` split into 8 alnum tokens — noted as Minor, benign.)
- **`d460_ext_human_cal.json` provenance & calibration:** Confirmed `96` sentences drawn strictly from `ext_fluency_ref` (`1,405` BPE-8-gram hits in `ext_fluency_ref`; `0` `doc_id`, word-8-gram, or BPE-8-gram overlap with `val_dev` or `test_sealed`). Independently recomputed human calibration score matches `VAL_DEV_TUNING_LOG.json` to 5 decimals (`with_src = 0.95184`, `no_src = 0.88679`).

### 1.3 AST Purity, Physics Honesty & Parameter Accounting — **PASS (with Minor disclosure omissions)**
- **AST Gate:** `ci/check_ast_invariants.py` on `living_mind/` + `d460_pure_physics_language3_v6/`: **0 violations** across 10 core files + 7 study scripts.
- **Test Suite:** `living-mind/` `pytest`: **29/29 passed** under both `python3` and `python3 -O`.
- **`.npz` Parameter Accounting (`cache/d460_spectral_manifold.npz`):** Independently verified all 23 arrays: **`35,757,091`** continuous float elements + **`100,770`** discrete/metadata elements (`is_cont_mask=50,257`, `uni_cnt=50,257`, `pivot_ids=256`) = **`35,857,861`** total elements (`136.91 MiB`). Confirmed **0 explicit word n-gram count tables** and verified `G2_poison_mkn4_zero_access = True` live.
- **Discrete-selector AST scan across all files:** `foldcore_vault.py` has **0** `argmax`/`argmin`/`argsort`/`sort`/`sorted`/`max(key=)` calls. In `living_mind/`, `argmax` occurs ONLY inside `_run_stateless_recall_comparator`. However, `REPORT.md`'s "Complete 11-Item Disclosed Discrete Structural Operations" omits a few non-ODE discrete operations in `d460_voice.py` / `organism.py` (see Minor #1).

### 1.4 Live Reproducibility & Exact Statistics — **PASS**
- **Live Seed `46011` `python3 -O` reproduction:** Executed `run_d460.py --one-seed-hash 46011 test_sealed` under `PYTHONDONTWRITEBYTECODE=1 python3 -O`. Output hash **`84dcefab8601892f8bf3d68f68e041e24e47ba4325a9760e299b6891d1b53e8a`** matches `results_d460.json["pyo_hashes_first3"][0]` bit-for-bit.
- **Exact statistics & gate recomputation:** Independently recomputed all 6 primaries (exact `2^20` DP **two-sided** Wilcoxon + Holm–Bonferroni), all 6 secondaries (BH-FDR), and all 14 gates (`G1..G14`) directly from `results_d460.json["rows"]`: **100% match to `< 1e-15`**. Regenerating `_write_report_md(results_d460.json)` in memory matches `REPORT.md` on disk byte-for-byte.

---

## 2. Adversarial Mechanism Audits (Checklist 5)

### 2.1 `L3-1` & `G14` — **1 MAJOR CONFOUND FOUND** (`d460_evaluators.py` & `G14` PASS cleanly)
- **Evaluator Fairness Audit (`d459_evaluators.py` vs `d460_evaluators.py` on identical `d460` outputs, 48 prompts across seeds `46011..46013`):**
  - `Human_Reference`: `gram_fidelity` `0.8974 -> 0.9656 (+0.0682)` (genuine human false-positive fixes: `clash 0.062->0.021`, `bpe 0.021->0.000`, `verbless 0.021->0.000`).
  - `FactoredSpectral_C0`: `gram_fidelity` `0.6256 -> 0.5983 (-0.0274)`, `ggs` `0.3912 -> 0.3803 (-0.0109)` (`clash` **increased** `0.104 -> 0.229` due to phonological `a`/`an` clash detection).
  - `RecallOnly_ArgmaxKNN`: identical `-0.0274` `gf` / `-0.0110` `ggs` delta. `OD_SlotDump`: `+0.0550` `gf` / `+0.0358` `ggs`.
  - **Conclusion on `d460_evaluators.py` & `G14`:** Completely fair — stricter on `FactoredSpectral_C0` while fixing human false positives. `REPORT.md` candidly states `S5 = -0.0488`, `Hybrid_DisclosedMKN4 = 0.5159`, and `Verbatim_kNN_Recite = 0.5747`.
- **MAJOR #1 — Unmatched / Untuned Ignition-Threshold Confound in `L3-1` (`comb24`: `FactoredSpectral_C0` vs `RecallOnly_ArgmaxKNN`):**
  - `d460` specifically redesigned `L3-1` (`comb24` = 16 single-fact stored + 8 natural OOD prompts) to place `RecallOnly_ArgmaxKNN` inside `best_ctrl` (closing `d459` Opus `M2`), reporting `FactoredSpectral_C0 = 0.4555 >> RecallOnly_ArgmaxKNN = 0.4027` (`diff = +0.0529`, `L3_1_diff = +0.0440`, `p_holm = 6.523e-4`).
  - **Root cause in code (`living_mind/organism.py:83-87` vs `483-504, 530`):** `RecallOnly_ArgmaxKNN` gates ignition at the raw asymptotic Hopf parameter `h_raw[best] > h_bar = 0.25`. By contrast, `persistent_c0` starts from `a_0 = 0.035`, integrates `da/dt = (3.4*(h - 0.25) - inh)*a` for `T = 96 * 0.08 = 7.68`, and thresholds `a(T) >= 0.25`. Finite-time exponential growth (`0.035 * exp(7.68 * 3.4 * (h - 0.25)) >= 0.25`) plus self-damping shifts `C0`'s actual physical ignition threshold from `0.25` to **`h_crit ≈ 0.332`**. Across all `480` sealed test prompts (`20 seeds × 24`), `C0`'s minimum ignited `h_peak` is **`0.3319`** and maximum abstained `h_peak` is **`0.3345`**.
  - Unlike every other comparator in `d460` (`VAL_DEV_TUNING_LOG.json` tunes `Schmitt`, `L3-4` baselines, `L3-5` `OnlineDedup`, and `L3-6` `Ridge` on `val_dev`), `RecallOnly_ArgmaxKNN` in `L3-1` was neither threshold-matched to `C0`'s actual cutoff (`0.332`) nor tuned on `val_dev`.
  - **Live 20-seed verification (`val_dev 46001..46005` + ALL 20 sealed seeds `46011..46030`):**
    | Arm | `val_dev` `comb24` (`ggs` / `ood`) | `test_sealed` (20 seeds) `comb24` (`ggs` / `ood`) | `C0 - Arm` (`pos/neg/tie`) |
    |---|---:|---:|---:|
    | `FactoredSpectral_C0` (`h_crit ≈ 0.333`) | `0.5269` (`0.3778` / `0.8250`) | `0.4555` (`0.3489` / `0.6687`) | — |
    | `ArgmaxKNN(th=0.250)` *(unmatched, used in `d460`)* | `0.4594` (`0.4016` / `0.5750`) | `0.4027` (`0.3978` / `0.4125`) | `+0.0529` (`18/2/0`) |
    | **`ArgmaxKNN(th=0.332)` *(0-tuning matched to `C0` cutoff)*** | **`0.5324`** (`0.3987` / `0.8000`) | **`0.4567`** (`0.3539` / `0.6625`) | **`-0.0012` (`5/3/12`)** |
    | `ArgmaxKNN(th=0.340)` | `0.5371` (`0.3931` / `0.8250`) | `0.4694` (`0.3510` / `0.7063`) | `-0.0139` (`5/9/6`) |
    | **`ValTuned_ArgmaxKNN(th=0.420)` *(tuned strictly on `val_dev`)*** | **`0.5536`** (`0.3554` / `0.9500`) | **`0.5091`** (`0.3199` / `0.8875`) | **`-0.0536` (`3/17/0`)** |
  - **Impact:** Once `RecallOnly_ArgmaxKNN` is given either zero-tuning threshold parity with `C0`'s own physical ignition point (`0.332`) or `val_dev` threshold tuning (`0.420`, matching the tuning protocol used for all other comparators), **`FactoredSpectral_C0`'s `L3-1` win over `RecallOnly_ArgmaxKNN` completely disappears and reverses (`-0.0012` matched; `-0.0536`, `3/17/0` `val_dev`-tuned)**! Structurally, `L3-1` has only single-fact stored + OOD prompts (zero dual-fact co-activation prompts), and `C0` spuriously co-ignites `>= 2` pages on `15/320` single-fact prompts (e.g., `SPEECH_GALLERY.md` Seed `46012` `"But it would not"`, `C0 ggs=0.178` vs `ArgmaxKNN ggs=1.000`). Note that `C0` still decisively beats `Unordered_NoPhaseClock` (`0.3677`), `OD_SlotDump` (`0.2423`), `BlurredCap` (`0.2229`), and `Severed` (`0.0000`).

### 2.2 `L3-2` (Unified 5-Regime Hysteretic Bistability) — **PASS**
- Analytically verified linear Cue-EMA impossibility across R4 (`12`-turn `0.46/0.54` hold) vs R5 (`1`-turn switch): any `rho < 0.50` needed for R5 yields `min_t(h_A - h_B) = -0.1125` in R4; `rho = 0.90` needed for R4 yields `h_B - h_A = -0.8835` in R5.
- `Persistent_C0 = 1.0000` achieves smooth zero-`argmax` parity with fixed preregistered `Schmitt_Trigger_kNN(0.30, 0.45) = 1.0000` (zero test-time grid) and beats all non-hysteretic baselines (`<= 0.8000`). `SD = 0` is candidly explained as deterministic structural separation.

### 2.3 `L3-3` & `G9` (Corpus-Measure 4-Block Fisher-LDA `$Z_2$` Polarity) — **PASS**
- Verified strictly closed-form, zero-optimization 4-block `p_uni`-weighted Fisher-LDA (`q_w = 0.9930`, `pol_thresh = 3.09652`).
- Verified **0 overlap** between the 28 `HELDOUT_UNSEEN_NEG_TOKENS` and ALL offline lexical seed lists in `d460_atlas.py`, and **0 overlap** between the 30 `HELDOUT_UNSEEN_AFF_TOKENS` and `POLARITY_MINIMAL_PAIRS`. `AUC = 0.9345` vs 20-draw random-6-pair `max = 0.6845`.
- Verified `Full_Z2` beats capable `No_Z2_KeepNegInVSeq` across **all three noise regimes**:
  1. Primary isotropic 128D noise (`sigma = 0.72`, `suppress_aff=False`): `0.7667` vs `0.5188` (`+0.2479`, `p_holm = 1.907e-5`, 20 seeds).
  2. **Zero-noise control (`sigma = 0.00`, `suppress_aff=False`)**: `0.8604` vs `0.7729` (`+0.0875`, `16/2/2`, 20 seeds).
  3. **Extreme 1D scalar noise stress-test (`sigma_pol = 0.72`, 5 seeds `46011..46015`)**: `0.6917` vs `0.4750` (`+0.2167`).
- Audited `open_class_with_neg_mask` in `d460_voice.py`: 27/28 held-out unseen negation tokens have `shannon_info >= 6.75` and `open_with_neg = True` (only `"'t"` is `is_cont=True`, handled by intraword lock); modifying `open_class_with_neg_mask` does not help `No_Z2` (`0.7750 -> 0.7667` at `sigma=0`).

### 2.4 `L3-4` & `G13` (Directional 12D `SO(12)_self` via Live `$O(128)`-Equivariant `U_oja`) — **PASS**
- **Genuine multi-dimensional directional tracking confirmed:** Across all 20 sealed seeds (80 Forward + Literal Reversed palindromic interleaved sessions), Rounds 1–2 directional risk separates interleaved unreliable `A_hi` (`mean risk_dir = 0.3943`) from reliable `B_id` (`mean risk_dir = 0.1658`) symmetrically in BOTH Forward (`+0.1727`) and Reversed (`+0.1703`) orders.
- **Shatters both rotation ablations:** `SO(11)` (`max|Δg| = 0.8668`, `diff = +0.1009`, `p = 1.62e-4`) and norm-preserving within-subspace `SO(3)×SO(3)×SO(5)` (`max|Δg| = 0.8481`, `diff = +0.0980`, `p = 1.77e-4`).
- **Global test-oracle stress-test (all 20 seeds = 80 sessions):** `Full_12D_SO12 (+0.1715)` not only passes exact two-sided Wilcoxon `p_holm = 0.04066` against the per-seed `best_ctrl` max (`+0.1316`) and beats per-seed `Oracle_1EMA_c` (`+0.1313`, `p = 0.0494`), it also decisively beats the **20-seed global test-set-oracle fixed 3D rule** (`+0.1234` at `pk>=0.35, gd>=0.94`) and **global test-set-oracle fixed `3Scalar_EMA` (including `rho = 0.98`)** (`+0.1016`). (`Oracle_3D = +0.1762` only exceeds `+0.1715` because `d460_probes.py:1127-1131` fits `(p_t, g_t)` separately on each individual 32-turn session — 80 separate per-session overfits.)

### 2.5 `L3-5` (Equal-Capacity `|clique| >= 3` Offline `C3` Sleep) — **PASS**
- Strictly equal fast capacity (`M_fast = 24`) and identical eviction priority (`100 * corrob + 0.01 * age`) for `Sleep_C3`, `ReadTime_Clique3_Pool`, `ValTuned_OnlineDedup`, and `Oracle_OnlineDedup`. Clean separation (`Sleep_C3 = 0.9444` vs `Oracle_OnlineDedup = 0.8911`, `diff = +0.0533`; `S2` pure `N=0` denoising `+0.0450`, `17/3/0`).

### 2.6 `L3-6` & Live `$O(128) \times O(192)` Reflection Gate 18 — **PASS**
- Verified bipartite Centered EP update matches local delta-rule `dW` to `cos = 0.9998` (`min = 0.9994`), beats `Hebbian_1Step` (`+0.1490` vs `+0.1156`, `p_holm = 0.0272`), and edges `val_dev`-tuned `Ridge_Offline(lambda=5.0)` (`+0.1454`).
- **Live from-scratch improper-reflection Gate 18 test (`det(Q128) = -1.0` AND `det(Q192) = -1.0`):** Tested both cloned post-sync AND full from-scratch ingestion + live Centered EP + `sync_oja_stiefel_basis()` + 12-turn `L3-4` `s_self`/`g_speak` rollout in Frame A vs reflected Frame B:
  - `U_oja_err = 1.221e-15`, `W_ep_err = 6.167e-16`, `s_self_err = 9.437e-15`, `g_speak_err = 2.554e-15`, `h_raw_err = 2.220e-16`, `pol_score_err = 3.553e-15`, `cluster_diff = 0`, full text parity **`3/3`**.

---

## 3. Structured Summary & Verdict

- **`VERDICT`**: **`REQUEST_CHANGES`** *(cannot grant `APPROVE` under the binding `0B/0M` stopping rule due to Major #1 in `L3-1`; all other 5 primaries `L3-2..L3-6`, all 14 gates, lock integrity, zero-overlap isolation, `d460_evaluators.py`, directional `SO(12)_self`, and improper-reflection Gate 18 pass cleanly!)*
- **`BLOCKERS: 0`**
- **`MAJORS: 1`**
  1. **`L3-1` (`comb24`) Unmatched/Untuned Threshold Confound vs `RecallOnly_ArgmaxKNN`:** `RecallOnly_ArgmaxKNN` uses `h_raw > 0.25` (`organism.py:85`), whereas `persistent_c0`'s finite-time ODE (`a_0 = 0.035`, `T = 7.68`, `a_final >= 0.25`) has an effective ignition threshold at **`h_crit ≈ 0.332`** (`min_lit = 0.3319`, `max_abs = 0.3345` across all 480 test prompts). On all 20 sealed seeds, matching `RecallOnly_ArgmaxKNN` to `C0`'s own ignition cutoff (`th = 0.332`, zero tuning) eliminates and reverses `C0`'s lead (`comb24 = 0.4555` vs `0.4567`, `diff = -0.0012`, `5/3/12`), and tuning `RecallOnly_ArgmaxKNN` strictly on `val_dev` (`th = 0.420`) causes `FactoredSpectral_C0` to **lose on 17/20 sealed seeds** (`0.4555` vs `0.5091`, `diff = -0.0536`, `3/17/0`). **Required fix:** Include genuine dual-fact co-active synthesis prompts in `L3-1` (where `C0` has a real physical advantage over single-page `ArgmaxKNN`) AND benchmark against `val_dev`-tuned `ValTuned_ArgmaxKNN` (logged in `VAL_DEV_TUNING_LOG.json`) plus threshold-matched `ArgmaxKNN(th=0.332)` — OR re-scope `L3-1` cleanly around vocal/phase/cap synthesis ablations while leaving `C0` vs `ArgmaxKNN` multi-regime superiority to `L3-2` (without claiming `C0 >> ArgmaxKNN` on single-fact + OOD via an unmatched threshold).
- **`MINORS: 5`**
  1. **Incomplete discrete-ops inventory (`REPORT.md` §1):** The "Complete 11-Item" list omits `d460_voice.py`'s Ear discrete adjacent `neg+corr`/`neg+neg` pair-cancellation `while` loop (`L182-195`), sentence-initial capitalization lowercase re-tokenization (`L155-166`), `np.max` spherical-cap slot aggregation (`L571`), and `organism.py`'s `c_slot` first-match loop (`L689-695`).
  2. **Filename typo (`REPORT.md` line 24 / `run_d460.py:770`):** Cites `living_mind/archive_sleep.py` (does not exist); actual module is `living_mind/archive_dock.py`.
  3. **Zero margin on `G9` `fresh_24` sub-gate (`18/24 = 0.7500 >= 0.75`):** Honest uncurated result, but zero headroom (fails `"not impossible"` because `"impossible"` scores `2.581 < 3.097`, plus 5 sub-threshold low-rank forms `"Nobody"`, `"absent"`, `"rarely"`, `"nowhere"`, `"seldom"`).
  4. **Minor documentation/shingle edge notes:** `d460_corpus.py` docstring/comment says `120` sentences for `d460_ext_human_cal.json` while actual count is `96` (accurately logged in manifest/tuning log); under strict apostrophe-splitting `[a-z0-9]+`, 3 possessive/hyphenated 7-word phrases split into 8 alnum tokens across `train_combined`/`ext_fluency_ref` vs `test_sealed` (`0` hits under `d460`'s `[a-z0-9']+` and `0` BPE-8-gram hits).
  5. **Evaluator `gram_fidelity = 1.000` edge cases & `foundation` dirty tree:** A few telegraphic continuations in `SPEECH_GALLERY.md` (e.g., `"Then they said by way of his doors and the locked."`) score `gram_fidelity = 1.000` (single-hit `"of his"` < bloat threshold `2`), though `REPORT.md` §0 candidly scopes utterances as proto-syntactic; also `foundation` git working tree has 17 uncommitted/untracked items relative to its locked HEAD.
