# Cold-Start Read-Only External Referee Audit — Round 2 (R2) Verification of Stage S23 (`d463_pure_physics_language3_v9`)

**Role:** Cold-Start, Hostile, Strictly Read-Only External Scientific Referee (Round 2)  
**Target Milestone:** `LANGUAGE-3` (under the explicitly qualified scope in `REPORT_ADDENDUM.md` §1)  
**Study Directory:** `/Users/parzival/workspace/oneirocom/project89/coherence-lattice/foundation/experiments/lm_core/organism/studies/d463_pure_physics_language3_v9`  
**Canonical Organism Spine (`living-mind`):** `/Users/parzival/workspace/oneirocom/project89/coherence-lattice/living-mind` (`de936b933a1bee32be12dcd3285f9547e0e0fe8a`)  
**Read-Only Verification:** Zero files created, modified, or deleted anywhere in the workspace. All Python commands executed with `PYTHONDONTWRITEBYTECODE=1` and in-memory verification only. Post-audit verification confirmed `living-mind` dirty lines = `0`, `coherence-compression` dirty lines = `0`, study directory entry count unchanged (`20`), and `__pycache__` untouched (pre-lock mtimes `1796393296.353` / `1796398206.211`).

---

## Executive Summary

Both Round 1 Majors raised by Claude Opus 5.5 (`xhigh`) — **`M1`** (prior `d455`/`d456`/`d460_ext_human_cal` sentence/doc overlap in `d463_test_episodes_SEALED.json`) and **`M2`** (overbroad milestone framing and omission of explicit `Full_12D_SO12 − ValTuned_VectorEMA_128D` and strong-baseline paired contrasts) — have been **fully, candidly, and numerically resolved** without mutating a single byte of any locked file, cache, or confirmatory artifact.

Every verification pillar was independently live-checked against disk and raw execution:
- **0 Blockers (0B)**
- **0 Majors (0M)**
- **4 Minors (4m)** (non-blocking R2 addendum/telemetry/provenance hygiene caveats)

---

## Pillar-by-Pillar Live Verification Results

### 1. Zero Tampering of Locked Custody — **PASS (0B / 0M)**

| Custody Check | Independently Verified Result |
|---|---|
| `PREREG_LOCK.json` (`27` locked files: SHA-256 + `size_bytes`) | **`27/27` exact match**, `0` mismatches, `0` post-lock mtimes (all strictly `<= lock_mtime = 1796399610.655`, `locked_at_unix = 1796399610.615`). |
| `d463_test_episodes_SEALED.json` | **Exact SHA-256 match** (`c4844d288e789b6c3baf47a974856cc8d8705e8c0778e7852bb864b5ea9333b3`), mtime `-7107.02s` pre-lock. |
| `8/8` binary & JSON caches in `PREREG_LOCK.json` | **`8/8` exact SHA-256 matches** (`d463_spectral_manifold.npz`, `d463_epoch0_fixture.npz`, `d463_org_mkn4.npz`, `d463_ext_fluency_mkn4.npz`, `d463_corpus_tokens.npz`, `d463_val_episodes.json`, `d463_ext_cal_holdout.json`, `d463_train_lexicon.json`), all strictly pre-lock (`-7107.28s` to `-629.48s`). |
| `results_d463.json`, `REPORT.md`, `SPEECH_GALLERY.md` | **100% intact & untouched**: mtimes identical to R1 (`1796401513.688`, `1796401513.689`, `1796401513.688`, `+1903.03s` post-lock); `results_d463.json` SHA-256 (`0125968188cefc72...`) matches `results_d463_exploratory_m1_m2.json["locked_results_sha256"]`; in-memory replay of locked `run_d463._write_report_md` and `_write_gallery_md` on `results_d463.json` reproduces both `REPORT.md` and `SPEECH_GALLERY.md` **byte-for-byte**. |
| Upstream git repos | `living-mind`: `de936b933a1bee32be12dcd3285f9547e0e0fe8a` (**0 dirty lines**); `coherence-compression`: `7360afc65d4c542310e21cf5a8397f338065b765` (**0 dirty lines**); `foundation`: `72740286da71621dde51ef7f86112c2b529a0358` (matches lock). |

---

### 2. Audit of `M1` Resolution (`d463_exploratory_m1_m2.py`, `results_d463_exploratory_m1_m2.json`, `REPORT_ADDENDUM.md`) — **PASS (0B / 0M)**

#### 2a. Independent Prior-Eval Overlap Scan (`d455..d462` + pre-`d455`)
Independently enumerated every directory under `foundation/experiments/lm_core/organism/studies/` and scanned all `19` prior eval/cal JSON files across `d455..d462` (`5,093` unique `doc_id`s, `38,918` unique sentences; zero skipped dict-format files):
- Exact per-file hits against `d463_test_episodes_SEALED.json` (`271` docs, `2,154` total / `2,153` unique sentences):
  - `d455_test_episodes_SEALED.json`: `0` `doc_id` hits, `26` sentence hits
  - `d455_val_episodes.json`: `0` `doc_id` hits, `47` sentence hits
  - `d456_test_episodes_SEALED.json`: `5` `doc_id` hits, `44` sentence hits
  - `d456_val_episodes.json`: `14` `doc_id` hits, `132` sentence hits
  - `d460_ext_human_cal.json`: `5` `doc_id` hits, `4` sentence hits
- Breakdown reconciles Opus R1 (`44` docs) vs `REPORT_ADDENDUM.md` (`45` docs): `44` docs have exact sentence overlap (`250` unique overlapping sentences), plus `1` additional doc (`wt103_encyclopedia:f9a166f0993e0e45e9c38ce9`) shares a `doc_id` with `d460_ext_human_cal.json` without an exact sentence match → union = **`45` dropped docs** (`wt103 = 20`, `ptb = 19`, `brown = 4`, `gutenberg = 2`), exact 1:1 match with `m1_overlap_audit["dropped_doc_ids_sorted"]`.
- Remaining clean subset: **`226` docs / `1,825` sentences** (`wt103 = 100 docs / 898 sents`, `ptb = 56 / 314`, `brown = 25 / 250`, `gutenberg = 45 / 363`).
- Independently verified against ALL `19` prior `d455..d462` eval/cal JSONs:
  - Remaining `doc_id` hits = **`0`**
  - Remaining exact sentence hits = **`0`**
  - Remaining alnum-normalized/casefolded sentence hits = **`0`**
  - Remaining alnum-8-gram sentence hits = **`0`**
  - Overlap with ANY earlier study `< d455` (`d001..d454` cache JSONs) = **`0`**.
- Independently verified Gutenberg book reuse across `d455..d463` matches `REPORT_ADDENDUM.md:56`: `chesterton-ball` appeared in `d458` test & `d462` cal; `edgeworth-parents` in `d459` & `d461` test; `austen-persuasion` in `d457` & `d458` val.

#### 2b. Independent Exact `2^20` DP Wilcoxon + Holm–Bonferroni + `14/14` Gates Recomputation (`clean_226_rows`, `n = 20`)
Independently implemented exact `2^m` integer-doubled-rank DP Wilcoxon signed-rank, Holm–Bonferroni, BH-FDR, and all `14` gate bounds directly on `results_d463_exploratory_m1_m2.json["clean_226_rows"]`:

| ID | Recomputed Mean Δ | Recomputed SD (`ddof=1`) | Pos/Neg/Tie | Recomputed Exact `p` | Recomputed `p_holm` | Pass | Matches JSON & `REPORT_ADDENDUM.md` |
|---|---:|---:|---:|---:|---:|---|---|
| `L3-1` | `+0.095161` (`+0.0952`) | `0.038027` (`0.0380`) | `20/0/0` | `1.907349e-06` | `1.144409e-05` | PASS | **EXACT** |
| `L3-2` | `+0.200000` (`+0.2000`) | `0.000000` (`0.0000`) | `20/0/0` | `1.907349e-06` | `1.144409e-05` | PASS | **EXACT** |
| `L3-3` | `+0.137500` (`+0.1375`) | `0.062097` (`0.0621`) | `19/0/1` | `3.814697e-06` | `1.144409e-05` | PASS | **EXACT** |
| `L3-4` | `+0.130729` (`+0.1307`) | `0.109797` (`0.1098`) | `17/3/0` | `7.057190e-05` | `1.411438e-04` | PASS | **EXACT** |
| `L3-5` | `+0.085921` (`+0.0859`) | `0.016948` (`0.0169`) | `20/0/0` | `1.907349e-06` | `1.144409e-05` | PASS | **EXACT** |
| `L3-6` | `+0.016245` (`+0.0162`) | `0.034779` (`0.0348`) | `13/7/0` | `2.148438e-02` | `2.148438e-02` | PASS | **EXACT** |

- **Secondaries (`S1`–`S6` on `clean_226`):** All `6/6` exact match (`S1 = +0.6344`, `S2 = +0.0753`, `S3 = +0.2002`, `S4 = +0.5595`, `S5 = -0.0065` `0/10/10` `q_bh = 2.344e-3`, `S6 = +0.1504` `9/0/11` `q_bh = 3.906e-3`).
- **All `14/14` Gates on `clean_226`:** Independently verified directly against the locked gate criteria in `run_d463.py:769-819` → **`14/14` PASS** (`G1 = 1.0`, `G2 = 0 violations`, `G3 = 0.0`, `G4 = 1.0`, `G5 max = 9.548e-15 < 1e-12`, `G6 = 60/60 & 52/52`, `G7 = 0/52`, `G8 cos = 0.7966 / f1_diff = 0.2002`, `G9 unseen_bal = 0.9313 / noncontr = 0.7778 (14/18) / aff_spec = 0.9167 / comp_aff = 1.0000 (n=2)`, `G10 bpe = 0.0031 / rep4 = 0.0008`, `G11 leak = 0.0000 / copy6 = 0.0078`, `G12 L3_2 = 0.2000 / L3_5_vs_oracle = 0.0694`, `G13 so11_dg = 0.8818 / subrot_dg = 0.8813 / so11_diff = 0.5391 / subrot_diff = 0.5332 / role_a = 0.1417 / role_b = 0.0948 / S1 = 0.6344`, `G14 Human = 0.8324 / Shuffled = 0.3109 / C0 = 0.4433 > OD_SlotDump = 0.3116`). Every arm mean cited in `REPORT_ADDENDUM.md:72` matches to 4 decimal places.

#### 2c. Live Spot-Check of Seed `46311` on `clean_226` + Independent MKN-4 Zero-Access Monitor
Rebuilt `clean_226` from scratch in memory (without importing `d463_exploratory_m1_m2.py`) and executed locked `run_single_seed_d461(seed=46311, split="test_sealed_clean226_exploratory", ...)` with an independent `_StrictMonitorMKN4` wrapper trapping both `log_probs_all_vocab` AND all `__getattr__` lookups whenever `use_mkn4_prior=False`:
- Runtime: `88.6s`.
- Row parity vs `results_d463_exploratory_m1_m2.json["clean_226_rows"][0]`: **`366/366` keys matched, `0` diffs — BIT-IDENTICAL 100% MATCH** (`sha256 = 928bf2e8bec12129885f040c8ad473bb130bfe1030353a75e75a5498ac3f3f7a`).
- MKN-4 isolation on Seed `46311`: **`337`** non-hybrid `generate_continuation(..., use_mkn4_prior=False)` calls executed with **`0` MKN-4 accesses (`0` `log_probs_all_vocab` calls, `0` attribute accesses, `0` violations)**; `Hybrid_DisclosedMKN4` executed `24` `generate_continuation(..., use_mkn4_prior=True)` calls invoking `log_probs_all_vocab` `315` times.

#### 2d. Disclosure & Exploratory Labelling Check (`REPORT_ADDENDUM.md` §2)
- Candidly discloses both the `45`-doc / `250`-sentence overlap across `d455`, `d456`, and `d460_ext_human_cal.json` AND Gutenberg book-level reuse across `d455..d463`.
- Explicitly revises the test-set description from "globally fresh" to **"internally train/test zero-overlap and zero-overlap against `4,216` `d457`–`d462` eval IDs"**.
- Explicitly labels the `226`-doc rerun as **`EXPLORATORY POST-AUDIT SENSITIVITY (NOT PREREGISTERED)`** in the script docstring, JSON `"analysis_type"`, and `REPORT_ADDENDUM.md:58`.

---

### 3. Audit of `M2` Resolution (`REPORT_ADDENDUM.md` & `results_d463_exploratory_m1_m2.json`) — **PASS (0B / 0M)**

#### 3a. Independent Recomputation of All `10` Exact `2^20` DP Wilcoxon Paired Contrasts
Recomputed directly from `results_d463.json["rows"]` (`271` docs) and `results_d463_exploratory_m1_m2.json["clean_226_rows"]` (`226` docs):

| Dataset | Contrast | Mean A | Mean B | Mean Δ | SD (`ddof=1`) | Pos/Neg/Tie | Exact `p` | Matches JSON & Addendum |
|---|---|---:|---:|---:|---:|---:|---:|---|
| Locked `271` | `Full_12D_SO12 − ValTuned_VectorEMA_128D` | `+0.1167` | `+0.1568` | `-0.0401` | `0.1105` | `6/11/3` | `1.556e-01` | **EXACT** |
| Locked `271` | `FactoredSpectral_C0 − ValTuned_ArgmaxKNN` | `+0.4848` | `+0.4886` | `-0.0038` | `0.0152` | `2/8/10` | `1.934e-01` | **EXACT** |
| Locked `271` | `FactoredSpectral_C0 − Matched_ArgmaxKNN` | `+0.4848` | `+0.4911` | `-0.0063` | `0.0165` | `2/6/12` | `1.484e-01` | **EXACT** |
| Locked `271` | `Persistent_C0 − Schmitt_Trigger_kNN(0.30, 0.45)` | `+1.0000` | `+1.0000` | `+0.0000` | `0.0000` | `0/0/20` | `1.000e+00` | **EXACT** |
| Locked `271` | `Bipartite_Centered_EP − Ridge_Offline(lambda=2.0)` | `+0.1173` | `+0.1101` | `+0.0072` | `0.0137` | `14/6/0` | `5.317e-02` | **EXACT** |
| Clean `226` | `Full_12D_SO12 − ValTuned_VectorEMA_128D` | `+0.1359` | `+0.1406` | `-0.0047` | `0.0938` | `9/10/1` | `9.920e-01` | **EXACT** |
| Clean `226` | `FactoredSpectral_C0 − ValTuned_ArgmaxKNN` | `+0.4571` | `+0.4594` | `-0.0023` | `0.0114` | `1/9/10` | `8.398e-02` | **EXACT** |
| Clean `226` | `FactoredSpectral_C0 − Matched_ArgmaxKNN` | `+0.4571` | `+0.4636` | `-0.0064` | `0.0100` | `0/11/9` | `9.766e-04` | **EXACT** |
| Clean `226` | `Persistent_C0 − Schmitt_Trigger_kNN(0.30, 0.45)` | `+1.0000` | `+1.0000` | `+0.0000` | `0.0000` | `0/0/20` | `1.000e+00` | **EXACT** |
| Clean `226` | `Bipartite_Centered_EP − Ridge_Offline(lambda=2.0)` | `+0.1184` | `+0.1166` | `+0.0018` | `0.0147` | `12/8/0` | `5.706e-01` | **EXACT** |

#### 3b. Honest Milestone Scope Wording Check (`REPORT_ADDENDUM.md` §1)
- Explicitly states `LANGUAGE-3` establishes **causal necessity relative to physical ablations and weak / scalar / per-page baselines** on one unified `living-mind` spine.
- Explicitly states what `LANGUAGE-3` does **NOT** claim: does **NOT** beat the strongest tuned discrete or unconstrained higher-dimensional baselines — candidly reporting that `Full_12D_SO12` **loses** to `ValTuned_VectorEMA_128D` (`-0.0401`, `6/11/3`, `p = 0.1556` on locked `271`; `-0.0047` on `clean226`), `C0` trails `ValTuned_ArgmaxKNN` (including stored-only `S5`, `q_bh = 0.031`) and `Matched_ArgmaxKNN` (including `p = 9.766e-4` on `clean226`), `Persistent_C0` ties `Schmitt_Trigger_kNN`, `EP` is level with `Ridge_Offline`, and utterances are **grounded telegraphic / proto-syntactic continuations**, NOT fluent prose.

---

### 4. Audit of AST Purity & R1 Minor Disclosures — **PASS (0B / 0M / 4m)**

- **AST Purity Gate (`living-mind/ci/check_ast_invariants.py`):**
  - Directory check (passed positionally, without the nonexistent `--extra-dir` flag): `AST_AND_PURITY_GATE_PASS: 0 violations across 10 living_mind/ core files (strict function-scoped argmax/np.sort check); + 8 extra CLI file(s) verified for PII/ML-import/bare-assert purity`.
  - Direct single-file check on `d463_exploratory_m1_m2.py`: `AST_AND_PURITY_GATE_PASS: 0 violations ... + 1 extra CLI file(s) verified`.
- **Verification of `REPORT_ADDENDUM.md` §3 Errata & Caveats against Disk:**
  - Confirmed `REPORT.md:13` / `run_d463.py:931` typo (`q_w = 0.9945`) vs authoritative `d463_atlas.py`, `d463_spectral_manifold_meta.json` (`default_pol_thresh_qw9935 = 3.40229883`, `pol_corr_orth_leak = 1.084202e-19`, `tau = 3.5`, `syn_chart_blend_weight = 0.3`), `REPORT.md:11,33` (`q_w = 0.9935`).
  - Confirmed `val_dev`-chosen scalar hyperparameters (`q_w`, `tau = 3.5`, `0.70/0.30`, `corr_thresh = 0.60`, `open_shannon_floor = 6.75`, `cap_boost = 9.5`, `gamma_scope = 0.22`).
  - Confirmed `SPEECH_GALLERY.md:9` verbatim quote (`"The liberum veto (Latin and his Latin free of the veto of which were parliamentary to a device of Polish and Lithuanian Commonwealth."`, `gram_fid = 0.773`), `bpe_splice = 0.0031` (`1/320`), `G9` `comp_aff` `n = 2` & `noncontr = 19/24 = 0.7917` (locked `271`), deterministic `L3-2` (`+0.2000`, `SD = 0`), `uni_cnt` `(50257,) int64` + `piv_left`/`piv_right` `(256, 192, 32)` / `(256, 32, 192)`, and PTB 6-sentence source blocks.

---

## Classified Remaining Findings

### Blockers (B)
- **None (0).**

### Majors (M)
- **None (0).**

### Minors (m)
- **`m1` — Post-run edit mtime on `d463_exploratory_m1_m2.py` (`+29.87s` after `results_d463_exploratory_m1_m2.json`):** `d463_exploratory_m1_m2.py` (`mtime = 1796404126.181`) was touched `29.87s` after `results_d463_exploratory_m1_m2.json` (`mtime = 1796404096.311`), consistent with a post-run AST-gate fix (replacing a bare `assert` at line 135 with `raise RuntimeError`). Non-blocking because live execution of Seed `46311` on `clean_226` with the current code reproduces `clean_226_rows[0]` **366/366 fields bit-identically** (`sha256 = 928bf2e8...`), and all summary/contrast numbers match identically.
- **`m2` — Mixed call-granularity wording in `m7` MKN-4 telemetry (`REPORT_ADDENDUM.md:73`, `d463_exploratory_m1_m2.py:20`):** `REPORT_ADDENDUM.md:73` contrasts `6,732` non-hybrid `generate_continuation(..., use_mkn4_prior=False)` **utterance-level** calls (`0` violations) with "`Hybrid_DisclosedMKN4` executed `5,508` calls," whereas `5,508` (`org_mkn4.total_calls`) actually counts `log_probs_all_vocab()` **token-step** calls inside `Hybrid_DisclosedMKN4` (live Seed `46311` shows `337` non-hybrid utterance calls vs `24` hybrid utterance calls triggering `315` `log_probs_all_vocab` token-step calls, with `0` non-hybrid accesses or attribute lookups). Likewise `d463_exploratory_m1_m2.py:20` docstring says `across all 480 turns` instead of `6,732` calls. The zero-access guarantee itself holds completely.
- **`m3` — Minor cross-reference / enumeration omissions in `REPORT_ADDENDUM.md` §3:** Section 3.4 cites `Opus m8, m13, m14` in its title, but its body addresses `m8` and `m13` without explicitly discussing `Opus m14` (that `results_d463.json` does not record parent `-O` mode and `py == pyO` is weak without asserts/`__debug__`); similarly `Opus m2`/`Neon m2` (stale docstrings in locked scripts) and `Neon m5` (`L3-3` neg/aff trade-off & `L3-4` Role B variance) are cited in headers without dedicated sub-bullets (while `Opus m9` *is* addressed in Bullet 3 sub-bullet 6 despite `m9` being omitted from Bullet 3's parenthetical list). Also note `clean_226` shrinks the fixed `G9` `noncontr_unseen_pool` from `24` to `18` fixed sentences (`14/18 = 0.7778`, `comp_aff` remains `n = 2`).
- **`m4` — Deferred R1 structural hygiene items (preserved to protect locked custody):** Hardening `living-mind/ci/check_ast_invariants.py` to reject unknown CLI flags (`Opus m8`), committing `PREREG_LOCK.json` to git ahead of execution (`Opus m13`), and cleaning stale docstrings/prose in locked scripts (`Opus m1, m2`) remain deferred to post-R2 / `living-mind v0.1.0` and `LANGUAGE-4+`, which is appropriate here to keep `d463`'s locked custody intact.

---

## Final Verdict
Counts: 0 Blocker / 0 Major / 4 Minor
Disposition: APPROVE LANGUAGE-3
