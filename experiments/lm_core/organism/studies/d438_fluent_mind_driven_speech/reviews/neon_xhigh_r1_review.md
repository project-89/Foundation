# Cold-Start Adversarial Empirical Audit — Stage S7 (`d438_fluent_mind_driven_speech`), Round 1

**Referee:** `gemini-4-neon-xhigh` (Fresh, Clean, Cold-Start Adversarial Audit — Round 1)  
**Target Worktree (Strictly Read-Only):** `/Users/parzival/workspace/oneirocom/project89/wt-d438-fluent-mind-speech`  
**Branch / Commits Audited:** `exp/d438-fluent-mind-speech` (`db9db0540` pre-fresh lock -> `259a27647` sealed fresh outputs)  
**Audit Date (UTC):** `2026-12-02`  
**Live Probe Sandbox:** `/tmp/d438_neon_r1_probes/` (single-threaded BLAS/OpenMP, `<= 4` workers, `0` repository mutations verified via `git status --short`)

---

## 1. Verdict & Issue Counts

| Field | Audit Ruling |
|---|---|
| **Verdict** | **`MAJOR_ISSUES`** (Hold unqualified merge; eligible for merge ONLY as **`STAGE S7 PARTIAL / SCOPE-QUALIFIED`** via strictly read-only additive full-`n = 20` `REPORT_ADDENDUM.md`) |
| **Blockers (`B#`)** | **`2`** (`B1`: `FMS-5`/`D9`/`D10` Living-Mind PPL attribution refuted 40/40 chunks by trivial `0.985` EMA & unigram cache; `B2`: oracle held-out `source_6grams` peeking into decoder altering `7/160` outputs + `3` tautological hard-constrained sanity gates) |
| **Majors (`M#`)** | **`5`** (`M1`: `Z_sem` circularity + unreported `55.3%` 4g / `22.2%` 5g train stitching & `+0.673`-nat PPL fluency penalty; `M2`: `D2` `HotOnly` unfairly halved to `45/12` steps explaining `74.7%` of `Z_sem` gap + unattributed `U_mind` boost; `M3`: `FMS-3` near-identity basis-misaligned `Abelian_SO2` strawman + oracle vs fitted asymmetry + `z_work` blend; `M4`: root-cause of both failed sanity gates — `wrong_memory_swap` harness contamination at `L521` & verbatim-cue POS ambiguity; `M5`: `adaptive_dom_frac = 0.98` mathematically dead/inert in default `LitOnly_DomFrac` path) |
| **Minors (`m#`)** | **`3`** (`m1`: `FMS-4` `OpenLoop` missing cross-sentence Pauli state; `m2`: self-confirming `D4`/`D6` secondary contrasts; `m3`: unlocked 0-byte `clr_runtime/__init__.py` marker & deterministic constant `FMS-3` commutator gates) |

### Executive Bottom Line (Brutal Truth)
1. **What IS genuinely real and survives ruthless empirical attack:**
   - **Pre-registration, lock integrity, zero-`argmax` body purity, and statistical arithmetic are exemplary** (`42/42` SHA-256 lock match, `max |diff| = 0.000e+00` across all 18 exact `2^20` DP Wilcoxon contrasts, literal `0` `argmax`/sort/ranking in `d438_body.py`, `0` `scipy`/ML/autograd/pickle/bare-asserts, exact byte parity of `REPORT.md` & `SPEECH_GALLERY.md`, and honest `STAGE S7 PARTIAL / UNCONFIRMED` headline).
   - **Mind-driven semantic steering (`FMS-1`, `FMS-2`, `D3`) survives decisively OUTSIDE `Z_sem`:** Pure non-`Z_sem` lexical 64-way article classification reaches **`41.9%` Top-1 / `70.0%` Top-5** (vs `5.6%` `Severed_Null`, `4.4%` `Pure_MKN5`, `0.0%` `Wrong_Swap`, chance `1.56%`; `p = 3.81e-06`), TF-IDF cosine is **`3.28x`** higher (`0.0702` vs `0.0214`, `20/0/0`, `p = 1.91e-06`), and `D3` counterfactual memory editing flips pure-lexical preference **`92.5% A -> 86.2% B`** under the exact same cue (`+0.24178` TF-IDF flip, `20/0/0`, `p = 1.91e-06`).
   - **Non-Abelian `S_3` spoken reasoning (`FMS-3`) survives fair commuting comparators and non-`Z_sem` lexical decoding:** `1.0000` independent domain-seed accuracy / `0.8313` train-TF-IDF accuracy (`99.38%` `y_out`-only without `wire.z_work` blend) vs `0.0000` exact $\mathbb{Z}_2$ abelianization and `0.0625` `B_frame`-aligned commuting `SO(2)^32` (`20/0/0`, `p = 1.91e-06`).
   - **Closed-loop 3-hop `MOUTH -> EAR -> BODY/ARCHIVE -> MOUTH` narration & `R3` mid-paragraph reboot (`FMS-4`) are 100% genuine:** `95.0%` Hop 2 / `90.0%` Hop 3 page selection from spoken words alone, `55x` non-`Z_sem` TF-IDF gain over `OpenLoop` (`20/0/0`, `p = 1.91e-06`), and `120/120` bit-exact `R3` reboots (`0.000e+00` diff, `0` traced `pickle` calls).
   - **10K adaptive settling (`FMS-6`) & per-sector online stride (`D11`) are rock-solid:** `100.00%` 1-lit recall at `M = 10,240` under `EXP-NEXT-20 H3b` (`corr = 0.75, 16°`, `n = 20`, `+85.57` ticks saved) and up to `corr = 0.80, 16°` and `corr = 0.75, 20°`; `D11` cures `d437 M1` (`0.0417 -> 0.1688 -> 0.9271`, `20/20` monotonic).
   - **Both failed sanity gates (`27/29`) are benign harness/cue bugs, NOT core physics defects:** Gate 1 (`7/640` pivot splices) came `7/7` from verbatim opening cues of Articles `#44` and `#34`; Gate 2 (`9/20` D12 failures) came `9/9` from `wrong_memory_swap` mutating `adapter` at `d438_probes.py:521` while `adapter_notap` was unmutated (clean `FoldCoreArchive v0.2.2` vault round-trip is `20/20` bit-exact `0.000e+00`, and matched-clone `sha_tap == sha_notap` is `20/20`).
2. **What FAILS or is overstated and MUST be corrected/scope-qualified before merge:**
   - **`FMS-5` / `D9` / `D10` do NOT demonstrate Living Mind or `FoldCoreArchive` perplexity value:** Plugging `d438_probes.py:1315`'s own already-computed `0.985` document EMA directly into the PoE — deleting `LivingMindS7Body` and `FoldCoreArchive` completely — **strictly beats `CausalLiveMindPoE` `20/0/0` on WT-2 (`-0.00878` nats, `p = 1.91e-06`) AND `20/0/0` on PTB (`-0.01080` nats, `p = 1.91e-06`)**! Matching `Severed_Body_PoE`'s `beta` (`0.85 -> 2.10`) wipes out `82.7%` of `D9` on WT-2 and beats `LiveMind_PoE` `20/0/0` on PTB (`-0.00337` nats). A textbook `O(1)` unigram cache beats `LiveMind_PoE` `20/0/0` by **`-74.3` PPL on WT-2** and **`-20.3` PPL on PTB**.
   - **Oracle `source_6grams` peeking & tautological gates:** Passing full held-out article 6-grams (including unseen continuation tokens!) into `compose_sentence()` altered `7/160` `FMS-1` outputs solely to force `fms1_verbatim_6gram_source_exact_zero == 0.0` (`0.001` without it). Three gates (`fms1_verbatim_6gram_train_exact_zero`, `fms1_verbatim_6gram_source_exact_zero`, `fms1_clean_clause_rate_exact_one`) test hard decoder masks, while `55.3%` train 4-gram and `22.2%` train 5-gram phrase stitching plus a `+0.673`-nat fluency PPL cost (`5.6 -> 11.1`) go undisclosed.
   - **Experimental-design & code-contract flaws:** `D2` halved `HotOnly`'s ODE steps (`45/12` vs `90/24`, accounting for `74.7%` of its `Z_sem` gap); `FMS-3` used a near-identity axis-aligned `Abelian_SO2` comparator (`||R0_ab - I||_F = 0.251`, returning `s_init` on `94.4%` of narratives); and `S7BodyConfig.adaptive_dom_frac = 0.98` is mathematically dead/inert in default mode (`dom_frac = lit_p_sum / lit_p_sum ≡ 1.0`).

---

## 2. Track 1 — Cold Forensics & Statistical Integrity Receipts

All Track 1 checks were executed independently via `/tmp/d438_neon_r1_probes/track1_forensics.py`.

### 2.1 Git & Cryptographic Lock Integrity
- **`git diff --name-status db9db0540 HEAD`:** Strictly **5 additive (`A`) files**, `0` modified/deleted locked files:
  - `A experiments/lm_core/organism/studies/d438_fluent_mind_driven_speech/REPORT.md`
  - `A experiments/lm_core/organism/studies/d438_fluent_mind_driven_speech/SPEECH_GALLERY.md`
  - `A experiments/lm_core/organism/studies/d438_fluent_mind_driven_speech/artifacts/py_pyo_parity.json`
  - `A experiments/lm_core/organism/studies/d438_fluent_mind_driven_speech/audit_extract.json`
  - `A experiments/lm_core/organism/studies/d438_fluent_mind_driven_speech/results_d438.json`
- **`git status --short`:** Clean (empty before and after audit).
- **`PREREG_LOCK.json` SHA-256 verification:** **`42/42` MATCH** (`lock_sha256 = c018ab3677b21c0071c602eece6f58160c0ca0ecf1466ac8177b5db22469ccc0`), `fresh_files_present_at_lock == []`, `test_parsed_at_lock == {"wikitext2_test": false, "ptb_test": false}`.
- **Runtime unlocked local `.py` dependency trace:** `24` workspace modules loaded across `d438_*`, `d425..d437`, `foldcore_archive`, `platonic_zero_nn`. **`0` executable unlocked local `.py` files**; `1` unlocked 0-byte package marker (`coherence-compression/clr_runtime/__init__.py`, verified empty — logged as `m3`).
- **Seed disjointness:** `dev_seeds = [43801..43804]` and `fresh_seeds = [43811..43830]` have `0` self-overlap, `0` overlap with `d431..d437`, and `0` fresh-seed occurrences anywhere in `artifacts/results_dev.json`.
- **`python3 == python3 -O` parity (`artifacts/py_pyo_parity.json`):** Verified `identical = True`, `pooled_vs_parity_exact = True` on Seed `43811`.

### 2.2 Pure-Physics AST & `d438_body.py` Purity Audit
- **33 executed `.py` files scanned** (8 `d438` files + 25 locked external modules):
  - Forbidden imports (`scipy`, `torch`, `jax`, `tensorflow`, `sklearn`, `keras`, `transformers`, `datasets`, `pyarrow`, `pickle`, `dill`, `marshal`, `shelve`, `mlx`, `autograd`, `optax`, `flax`, `nltk`, `spacy`, etc.): **`0` hits**.
  - Bare `ast.Assert`: **`0` hits**.
- **`d438_body.py` line-by-line + AST ranking/sort audit:**
  - Explicit/disguised `argmax`/`argmin`/`argsort`/`argpartition`/`partition`/`sorted`/`.sort()`/`max(..., key=)`/`min(..., key=)`/`max(<gen>)`: **LITERAL `0` hits**.
  - All 24 in-loop inequalities manually audited (`L418, L423, L484-530, L767-892, L918, L1057, L1196-1216, L1744`): strictly scalar diagnostic max/min tracking, power capping, exp clamping, threshold checks, and zero-guard comparisons — **LITERAL `0` manual max-index or sorting loops**.
  - **Config-contract violation caught (`M5`):** `d438_body.py:17` claims "ZERO dead config parameters", yet `S7BodyConfig.adaptive_dom_frac = 0.98` is mathematically inert in default mode (`d438_body.py:907-916`: `denom_p = lit_p_sum` => `dom_frac = lit_p_sum / lit_p_sum ≡ 1.0`).
- **`d438_voice.py` template & closed-class disclosure audit:**
  - Multi-word string literal AST scan confirmed **ZERO canned output templates** (only 2 error strings at `L275, L396`).
  - Closed-class English function-word table (`PUNCT_ALL=8, DETERMINERS=20, PREPOSITIONS=40, COORDINATORS=5, SUBORDINATORS=17, ALL_AUXILIARIES=22, BAD_SENT_END=168`) is explicitly and accurately disclosed in `d438_voice.py:51-110` and `REPORT.md:20-22`. (Note: `SUBJECT_PRONOUNS=6` and `CONTRACTION_FRAGMENTS=13` are also closed-class sets in `d438_voice.py:78-82`, used for unsupervised predicate seeding and vocab filtering.)

### 2.3 Independent Exact `2^20` DP Statistical Recomputation & Verbatim Parity
Independently recomputed all 6 Primary Holm (`m = 6`, `alpha = 0.05`) and all 12 Secondary BH-FDR (`m = 12`, `q = 0.05`) contrasts from raw per-seed arrays in `results_d438.json` (plus independent Simpson integration for $t_{0.975, 19} = 2.093024054408330$, diff `6.71e-14` vs locked constant):

| Family | Contrasts Verified | Exact `2^20` DP Wilcoxon `p`, Holm/BH, Mean, SD, 95% Student-t CI, W/T/L `max |diff|` | Verdict Match |
|---|---:|---:|---|
| Primary Holm (`FMS-1..FMS-6`) | `6/6` | **`0.000e+00`** | `6/6 PASS` |
| Secondary BH-FDR (`D1..D12`) | `12/12` | **`0.000e+00`** | `12/12 CONFIRMED_DIRECTIONAL` (`0` reversals) |
| `REPORT.md` vs `results_d438.json` | Full file | **Exact byte-for-byte match (`True`)** | `STAGE S7 PARTIAL / UNCONFIRMED` (conditional!) |
| `SPEECH_GALLERY.md` vs `results_d438.json` | Full file | **Exact byte-for-byte match (`True`)** | `0` cherry-picking / `0` post-edits |

### 2.4 Audit of All 29 Sanity Gates
- **24 non-tautological gates** (hygiene, parity, DP unit check, body invariants, archive drift/PR/top2-hit, `FMS-3` outer drift & Noether norm, `FMS-4` `R3` reboot diffs/strings, `FMS-5` prob norm & causal prefix invariance, `FMS-6` 10K recall & `D11` monotonicity, `D12` byte-exactness): 23 PASS, 1 FAIL (`fms6_d12_goc_tap_byte_exact_all_seeds`, caused by harness bug `M4`).
- **3 tautological hard-constrained decoder gates (`B2`):**
  1. `fms1_verbatim_6gram_train_exact_zero` (`== 0.0`): hard-blocked by `if a.train_6grams.contains_6gram(...): continue` (`d438_voice.py:1256-1257`).
  2. `fms1_verbatim_6gram_source_exact_zero` (`== 0.0`): hard-blocked by oracle `if source_6grams.contains_6gram(...): continue` (`d438_voice.py:1258-1259`).
  3. `fms1_clean_clause_rate_exact_one` (`== 1.0`, FAILED at `0.96875`): tests the exact deterministic `ClauseChargeGauge` DFA hard-masked inside the decoder (`d438_voice.py:1238-1248`), failing strictly on 2 verbatim opening cues (`M4`).
- **2 deterministic algebraic-identity gates (`m3`):** `fms3_nonabelian_commutator_gt` (`3.464102 = 2\sqrt{3}`, identical every seed) and `fms3_abelian_commutator_lt` (`8.31e-17`).

---

## 3. Track 2 — Live Adversarial Probe Results (`Probe 1..Probe 5`)

All 5 probes were executed independently across **ALL `n = 20` fresh seeds (`43811..43830`)** importing locked `d438` modules strictly read-only, achieving **`0.000e+00`** bit-exact reproduction of sealed `results_d438.json` metrics before applying adversarial ablations.

### 3.1 Probe 1 (`FMS-1` & `FMS-2`): Non-`Z_sem` Lexical Grounding, 4/5/6-Gram Copy Audit, Fluency PPL, `U_mind` vs `y_out`, `D2` Step Matching, `D3` Lexical Shift, & Failed Gate 1 Root Cause
Script: `/tmp/d438_neon_r1_probes/probe1_parallel.py` -> `/tmp/d438_neon_r1_probes/probe1_results.json` (`n = 20` fresh seeds = `160` passages = `640` sentences per arm; exact repro `max |diff| = 0.000e+00`).

#### A. Full 11-Arm Table (Independent Train-Only Lexical Metrics, ZERO `Z_sem`!)
| Arm | `Z_sem` Cos | Pure TF-IDF Cos | Lex F1 | Jaccard | 64-Way Top-1 | 64-Way Top-5 | 4g Train | 5g Train | 4g Src | 5g Src | 6g Src | MKN-5 NLL (PPL) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`full_livemind`** (`y_out + U_mind`) | `0.7638` | **`0.0702`** | **`0.0625`** | **`0.0326`** | **`41.9%`** | **`70.0%`** | **`0.553`** | **`0.222`** | `0.024` | `0.004` | `0.000` | `2.405` (`11.1`) |
| `livemind_nosrc6g` (no oracle 6g mask) | `0.7637` | `0.0706` | `0.0629` | `0.0329` | **`43.8%`** | `70.0%` | `0.552` | `0.222` | `0.024` | `0.005` | **`0.001`** | `2.407` (`11.1`) |
| `livemind_yout_only` (NO `U_mind`) | `0.7661` | `0.0609` | `0.0574` | `0.0300` | `25.6%` | `66.2%` | `0.585` | `0.247` | `0.021` | `0.001` | `0.000` | `2.280` (`9.8`) |
| `livemind_umind_only` (NO `y_out`) | `0.6288` | `0.0312` | `0.0505` | `0.0261` | `18.8%` | `30.6%` | `0.758` | `0.403` | `0.031` | `0.005` | `0.000` | `1.744` (`5.7`) |
| `hot_only_matched_90` (`90/24` steps!) | `0.7348` | `0.0495` | `0.0534` | `0.0279` | `27.5%` | `51.2%` | `0.621` | `0.257` | `0.021` | `0.002` | `0.000` | `2.234` (`9.3`) |
| `hot_only_d438_45` (`45/12` steps) | `0.6490` | `0.0456` | `0.0429` | `0.0223` | `20.0%` | `45.6%` | `0.601` | `0.247` | `0.016` | `0.001` | `0.000` | `2.291` (`9.9`) |
| `severed_null` (`y_out=0, U_mind=0`) | `0.5225` | `0.0214` | `0.0476` | `0.0245` | `5.6%` | `14.4%` | `0.783` | `0.424` | `0.032` | `0.003` | `0.000` | `1.731` (`5.6`) |
| `wrong_memory_swap` | `0.1558` | `0.0038` | `0.0097` | `0.0050` | `0.0%` | `0.0%` | `0.518` | `0.204` | `0.015` | `0.002` | `0.000` | `2.564` (`13.0`) |
| `pure_mkn5_nomind` | `0.4052` | `0.0202` | `0.0171` | `0.0087` | `4.4%` | `18.8%` | `0.927` | `0.888` | `0.049` | `0.011` | `0.002` | `1.194` (`3.3`) |
| `no_clause_charge` | `0.7496` | `0.0649` | `0.0525` | `0.0273` | `38.1%` | `75.6%` | `0.534` | `0.215` | `0.022` | `0.002` | `0.000` | `2.476` (`11.9`) |
| `no_pauli` | `0.7029` | `0.0509` | `0.0330` | `0.0170` | `25.0%` | `58.8%` | `0.673` | `0.453` | `0.024` | `0.007` | `0.002` | `2.051` (`7.8`) |

#### B. Key Paired Exact `2^20` DP Wilcoxon Receipts (`n = 20`)
- **`Full` vs `Severed` (Non-`Z_sem` TF-IDF Cos):** `+0.04877 ± 0.01872`, `20/0/0`, `p = 1.9073e-06` (`3.28x` higher).
- **`Full` vs `Severed` (64-Way Lexical Top-1):** `+36.25 pp ± 15.66 pp`, `19/1/0`, `p = 3.8147e-06` (`41.9%` vs `5.6%`, chance `1.56%`).
- **`Full` vs `Severed` (Lex F1):** `+0.01490 ± 0.01599`, `16/0/4`, `p = 3.2234e-04`.
- **`Full` vs `WrongSwap` / `PureMKN5` (TF-IDF Cos):** `+0.06635` / `+0.04996`, BOTH `20/0/0`, `p = 1.9073e-06`.
- **`y_out`-Only vs `Severed` (NO `U_mind`):** `Z_sem = +0.24364` (`20/0/0`, `p = 1.91e-06`), TF-IDF `= +0.03947` (`19/0/1`, `p = 3.81e-06`).
- **`Full` vs `y_out`-Only (`U_mind` Marginal Contribution):** `Z_sem = -0.00235` (`p = 0.189` n.s.), **BUT TF-IDF `= +0.00930` (`19/0/1`, `p = 1.34e-05`) and 64-way Top-1 `+16.3 pp` (`25.6% -> 41.9%`)!**
- **`D2` Step-Budget Confound (`HotOnly_Matched90` vs `HotOnly_d438_45`):** Matching `HotOnly` from `45/12` to `90/24` steps jumps `Z_sem` by **`+0.08579 ± 0.06772` (`19/0/1`, `p = 2.67e-05`)**, erasing **`74.7%`** of `D2`'s reported `+0.11478` `Z_sem` gap (`Full - HotOnly_Matched90` drops to `+0.02899`, `16/0/4`, `p = 1.21e-03`, while TF-IDF stays `+0.02072`, `18/0/2`, `p = 1.34e-05` largely via `U_mind`).
- **Oracle `source_6grams` Mask Impact:** Actively changed outputs on **`7/160` (`4.4%`) queries**; removing it causes `v6_src = 0.001` (failing `== 0.0`) while leaving grounding slightly higher (`43.8%` Top-1, `0.0706` TF-IDF).
- **Local Fluency Cost (`Full` vs `Severed` MKN-5 NLL):** **`+0.67346 ± 0.06159` nats** (`20/0/0`, `p = 1.91e-06`, PPL `5.6 -> 11.1`).
- **`D3` Counterfactual Edit Independent Lexical Shift:** Exact same cue before/after edit verified; pure TF-IDF flip = **`+0.24178`** vs unedited `-0.00000` (`20/0/0`, `p = 1.91e-06`), Lex-F1 flip = `+0.17205` (`20/0/0`), 2-way lexical preference flips **`92.5% A -> 86.2% B`**.

#### C. Root Cause of Failed Gate 1 (`fms1_clean_clause_rate_exact_one` — ALL `7/640` Failing Sentences)
Every single one of the `7/640` pivot splices occurs at `sent_idx = 0` inside just **2 verbatim held-out opening cues** (zero generated-token `ClauseChargeGauge` defects!):
1. **Article `#44` (2x: seeds `43816 qi=6`, `43829 qi=4`):** Cue `['come', 'what', 'may', 'is']` -> `"Come what may[FIN_AUX] is[FIN_AUX] stevens acoustic guitar hero world tour, dylan albums chart."` (Title word `"may"` classified as modal `FIN_AUX` immediately preceding `"is"` `FIN_AUX`).
2. **Article `#34` (5x: seeds `43819 qi=6`, `43821 qi=5`, `43824 qi=4`, `43826 qi=0`, `43830 qi=2`):** Cue `['the', 'heads', 'are', 'at']` -> `"The heads[PRED] are[FIN_AUX] at byron center avenue intersection with ny and[COORD] the highway intersects[PRED] sr."` (Plural noun `"heads"` after `"the"` misclassified as finite verb `PRED` by POS-free unsupervised discovery, immediately preceding `"are"` `FIN_AUX`).

---

### 3.2 Probe 2 (`FMS-3`): Non-Abelian `S_3` (`SO(64)`) Reasoning -> Spoken Report Fairness Audit
Script: `/tmp/d438_neon_r1_probes/probe2_fms3_nonabelian.py` -> `/tmp/d438_neon_r1_probes/probe2_results.json` (`n = 20` fresh seeds = `160` narratives).

- **Why `Abelian_SO2_Mind_Voice` scored `0.0000` (`0/160`):**
  1. `perm0 = (1, 0, 5, 4, 3, 2)` is an involution (`R0_na^T = R0_na` symmetric!) embedded in a random 64D frame `B_frame` (`57/64` eigenvalues `+1`). Fitting axis-aligned 2x2 `SO(2)^32` blocks (`_fit_abelian_so2_blocks`, `d438_probes.py:750-762`) collapses both operators near identity: **`||R0_ab - I||_F = 0.2514 ± 0.0485`** (vs `4.0000` true) and **`||R1_ab - I||_F = 0.4813 ± 0.0598`** (vs `3.4641` true), causing `Abelian_SO2` to output the initial state `s_init` on **`151/160` (`94.4%`)** narratives.
  2. **Algebraic identity on $S_3$:** The anti-automorphism $\psi(w) = a w^{-1} a$ fixes both generators $a=(01), b=(012)$, so $w^{\text{rev}} = a w^{-1} a$. Consequently, filtering `s_fwd != s_rev` (`d438_probes.py:965`) restricts EVERY narrative to $w \in \{(02), (12)\}$ (both odd permutations $\neq e, (01)$), making `s_fwd == s_init` impossible (`0/160`!) and guaranteeing `0.0000` for any near-identity OR exact-$\mathbb{Z}_2$ comparator as well as `order_shuffled` (`D6`).
- **HOWEVER, the core non-Abelian claim SURVIVES fair commuting comparators, `y_out`-only ablation, and non-`Z_sem` lexical classification:**

| Arm | `Z_sem` Joint Acc | Independent Lex-Seed Acc | Independent Train-TF-IDF Acc | MKN-5 NLL (PPL) |
|---|---:|---:|---:|---:|
| **`full_nonabelian`** (`0.65 y_out + 0.35 z_work`) | **`1.0000`** | **`1.0000`** | **`0.8313`** | `2.689` (`14.7`) |
| **`na_yout_only`** (NO `z_work` blend!) | **`0.9938`** | **`0.9938`** | **`0.8812`** | `2.571` (`13.1`) |
| `na_zwork_only` (NO `BODY` `y_out`) | `0.9938` | `0.9938` | `0.8812` | `2.571` (`13.1`) |
| `abelian_so2_d438` (axis-aligned strawman) | `0.0000` | `0.0063` | `0.0813` | `2.497` (`12.1`) |
| **`abelian_z2_exact`** (exact $\mathbb{Z}_2$ abelianization, `[R0,R1]=0`) | **`0.0000`** | **`0.0000`** | **`0.0000`** | `2.734` (`15.4`) |
| **`abelian_bframe_so2`** (`SO(2)^32` aligned in `B_frame`, `comm=4.3e-15`) | **`0.0625`** | **`0.0125`** | **`0.1313`** | `2.308` (`10.1`) |
| `order_shuffled` (`D6`) | `0.0000` | `0.0000` | `0.0000` | `2.718` (`15.2`) |
| `severed_wire` (`D7`) | `0.1437` | `0.0500` | `0.1062` | `1.654` (`5.2`) |

- `Full_NA` vs `Abelian_BFrame_SO2` (`Z_sem`): `+0.93750 ± 0.08603`, `20/0/0`, `p = 1.9073e-06`.
- `Full_NA` vs `Abelian_Z2_Exact` (`LexTFIDF`): `+0.83125 ± 0.11666`, `20/0/0`, `p = 1.9073e-06`.
- `y_out_only` vs `Abelian_Z2_Exact` (`Z_sem`): `+0.99375 ± 0.02795`, `20/0/0`, `p = 1.9073e-06`.

---

### 3.3 Probe 3 (`FMS-4`): Closed-Loop `MOUTH -> EAR -> BODY/ARCHIVE -> MOUTH` & `R3` Reboot Authenticity
Script: `/tmp/d438_neon_r1_probes/probe3_fms4_closedloop_reboot.py` -> `/tmp/d438_neon_r1_probes/probe3_results.json` (`n = 20` fresh seeds = `120` episodes).

- **Closed-loop authenticity verified:** Code (`d438_probes.py:1160-1177`) and live trace confirm `EAR` encodes strictly the actual spoken words of Sentence 1 (`z_s1 = atlas.ear_encode_tokens(sent1)`) -> wakes Hop 2 Page 0 on **`95.0%`** (`114/120`) of episodes -> speaks Sentence 2 -> `EAR` encodes spoken words of Sentence 2 -> wakes Hop 3 Page 1 on **`90.0%`** (`108/120`) of episodes among 14 folded pages (zero oracle index!).
- **Mid-paragraph `R3` reboot verified independently:** `max_body_diff = 0.000e+00`, `max_procrustes = 0.000e+00`, **`120/120` exact string matches**, **`0` `pickle` calls** traced via `sys.setprofile`.
- **Oracle `source_6grams` & `OpenLoop` Pauli check:** Removing oracle `h2/h3` `source_6grams` changed **`0/120`** episodes (`closed_loop_nosrc6g` identical to 4 decimals); fixing `OpenLoop`'s missing Pauli history (`open_loop_pauli`) leaves `FMS-4` completely intact:

| Arm | Hops 2–3 `Z_sem` Cos | Independent TF-IDF Cos | Independent Lex F1 |
|---|---:|---:|---:|
| **`closed_loop`** (`d438`) | **`0.7867`** | **`0.0823`** | **`0.0434`** |
| `closed_loop_nosrc6g` | `0.7867` | `0.0823` | `0.0434` |
| `open_loop_d438` | `0.1761` | `0.0015` | `0.0029` |
| `open_loop_pauli` (fair Pauli) | `0.1960` | `0.0014` | `0.0027` |
| `scrambled_ear` (`D8`) | `0.3019` | `0.0104` | `0.0064` |

- `ClosedLoop` vs `OpenLoop_Pauli` (TF-IDF): **`+0.08096 ± 0.01631`, `20/0/0`, `p = 1.9073e-06`** (`59x` ratio!).
- `ClosedLoop` vs `Scrambled` (TF-IDF): **`+0.07189 ± 0.01999`, `20/0/0`, `p = 1.9073e-06`** (`7.9x` ratio!).

---

### 3.4 Probe 4 (`FMS-5` & `D9`/`D10`): Strictly Causal Perplexity, Normalization, & Ruthless EMA/Cache Refutation (`B1`!)
Script: `/tmp/d438_neon_r1_probes/probe4_fms5_causality_ema.py` -> `/tmp/d438_neon_r1_probes/probe4_results.json` (`n = 20` fresh chunks on BOTH WT-2 and PTB; `repro_diff = 0.000e+00`).

- **Causality & Probability Normalization Verified Exact:**
  - `+50`-token future-tail mutation: **`max |prefix_nll_diff| = 0.0e+00`** on BOTH WT-2 and PTB!
  - Full-vocabulary probability normalization: **`max_norm_err = 2.10e-14`** (WT-2) and **`7.86e-15`** (PTB) (`< 1e-12`).
- **DEVASTATING COMPARATOR ATTACK — LIVING MIND OSCILLATORS & `FoldCoreArchive` DEGRADE NLL ON 40/40 HELD-OUT CHUNKS VS TRIVIAL EMA (`B1`):**

| Arm (ALL Strictly Causal & Exact Normalized) | WT-2 NLL (PPL) | WT-2 Gain vs MKN5 | WT-2 vs LiveMind (`W/T/L`, `p`) | PTB NLL (PPL) | PTB Gain vs MKN5 | PTB vs LiveMind (`W/T/L`, `p`) |
|---|---:|---:|---|---:|---:|---|
| `Pure_MKN5` | `5.72968` (`316.37`) | `+0.00000` | `-0.04973` (`0/0/20`) | `5.15542` (`181.22`) | `+0.00000` | `-0.02409` (`0/0/20`) |
| `Severed_085` (`d438` `D9` arm, `beta=0.85`) | `5.70798` (`309.87`) | `+0.02170` | `-0.02803` (`0/0/20`) | `5.14099` (`178.61`) | `+0.01443` | `-0.00966` (`0/0/20`) |
| `Severed_Matched210` (just `beta=2.10`!) | `5.68480` (`303.15`) | `+0.04488` | `-0.00485` (`3/0/17`, `4.77e-5`) | **`5.12796` (`176.28`)** | `+0.02746` | **`+0.00337` (`20/0/0`, `1.91e-6`)** |
| **`LiveMind_d438`** (Body + Archive) | `5.67995` (`301.75`) | `+0.04973` | `0.00000` (ref) | `5.13132` (`176.87`) | `+0.02409` | `0.00000` (ref) |
| **`Direct_DocEMA`** (0 osc, 0 archive, same `L1315` `doc_vec`!) | **`5.67117` (`299.17`)** | **`+0.05850`** | **`+0.00878` (`20/0/0`, `1.91e-6`)** | **`5.12053` (`174.99`)** | **`+0.03489`** | **`+0.01080` (`20/0/0`, `1.91e-6`)** |
| **`Direct_DocEMA_Lag1`** (1-stride lagged EMA!) | **`5.67272` (`299.62`)** | **`+0.05696`** | **`+0.00723` (`19/0/1`, `3.81e-6`)** | **`5.12265` (`175.37`)** | **`+0.03277`** | **`+0.00868` (`20/0/0`, `1.91e-6`)** |
| **`Pure_DocEMA_180`** (single `0.985` EMA, `beta=1.80`) | **`5.67176` (`299.32`)** | **`+0.05792`** | **`+0.00819` (`19/0/1`, `3.81e-6`)** | **`5.12157` (`175.18`)** | **`+0.03385`** | **`+0.00976` (`20/0/0`, `1.91e-6`)** |
| **`Simple_Unigram_Cache_MKN5`** (`O(1)` lexical cache!) | **`5.40464` (`227.42`)** | **`+0.32504`** | **`+0.27531` (`20/0/0`, `1.91e-6`)** | **`5.01514` (`156.58`)** | **`+0.14028`** | **`+0.11618` (`20/0/0`, `1.91e-6`)** |

**Exact Mechanism:** `d438_probes.py:1315, 1324` computes a slow `0.985` document topic EMA `doc_vec` and stores `0.5 * chunk_vec + 0.5 * doc_vec` into the body/archive, then adds `beta_body = 1.25 * (Z @ y_out)` on top of `Severed_Body_PoE`'s weak `beta_ctx = 0.85 * (Z @ c_vec)` (`decay = 0.68`, half-life `1.8` tokens!). Simply matching `Severed_Body_PoE`'s `beta` to `2.10` captures **`82.7%`** of `D9` on WT-2 and **beats `LiveMind_PoE` `20/0/0` on PTB**; directly using `doc_vec` (zero oscillators, zero archive!) beats `LiveMind_PoE` **`20/0/0` on BOTH WT-2 and PTB**, and a textbook unigram cache delivers **`6.5x`** (WT-2) / **`5.8x`** (PTB) larger NLL gain!

---

### 3.5 Probe 5 (`FMS-6`, `10K` Tight-Crowding Stress Test, & Failed Gate 2 Exact Root Cause)
Script: `/tmp/d438_neon_r1_probes/probe5_fms6_10k_and_failed_gates.py` -> `/tmp/d438_neon_r1_probes/probe5_results.json`.

#### A. Root Cause of Failed Gate 2 (`fms6_d12_goc_tap_byte_exact_all_seeds`, `11/20` Passed, `9/20` Failed)
| Dissection Track (`n = 20` fresh seeds) | Exact Match Rate | Max Internal / `y_out` Diff | Diagnosis |
|---|---:|---:|---|
| Matched clones `sha_tap == sha_notap` (`b_t1` vs `b_t2`) | **`20/20`** (`100%`) | `0.000e+00` | Passive GoC tap is **100% byte-exact non-interfering** |
| Pre-query `FoldCoreArchive` incremental vs `vault_reimport` (`centroids`, `W`, `bath_mean`, `_w_radar`) | **`20/20`** (`100%`) | `0.000e+00` | `FoldCoreArchive v0.2.2` vault codec is **100% bit-exact** |
| Clean incremental `ad_clean_inc` vs clean vault `ad_vault` (NO `wrong_memory_swap`) | **`20/20`** (`100%`) | `0.000e+00` | **Zero** vault round-trip divergence across all 20 seeds |
| `d438` polluted `adapter` (`wrong_memory_swap` at `L521`) vs unpolluted `ad_vault` | **`11/20`** (`9/20` fail) | `3.857e-01` | Reproduces the **EXACT 9 failing seeds** `[43813, 43815, 43818, 43820, 43821, 43824, 43825, 43826, 43827]` (`first_qi >= 2`)! |

**Exact Bug (`d438_probes.py:465-526`):** The author isolated `wrong_memory_swap` for `sha_tap == sha_notap` at `L609-627`, **but forgot that `tap_text_exact_all` at `L492` still compared the `wrong_memory_swap`-polluted `adapter` (whose `body.w` and `archive._w_radar` retain `exp(-7.2) ≈ 7.5e-4` residual history after `L521`) against the unpolluted `adapter_notap`!**

#### B. `M = 10,240` Tight-Crowding Stress Test (`EXP-NEXT-20 H3b` & Harder Regimes) + Inert `adaptive_dom_frac` Proof
- **Inert config parameter proof (`M5`):** Under `all_osc_dom_frac_ablation = False`, `adaptive_dom_frac = 0.98` vs `0.01` yields identical `t_stop = 44 vs 44`, **`max_abs_state_diff = 0.000e+00`** (because `dom_frac = lit_p_sum / lit_p_sum ≡ 1.0` whenever `n_lit_cur == 1`).
- **Live `M = 10,240`, `N = 180` stress test (single-lit suprathreshold persistence law `n_lit == 1 & p_lit >= 0.65` for `k_hold = 4`):**

| Regime (`M = 10,240`, `N = 180`) | `n` Seeds | `t_stop` (`LitOnly` vs `AllOsc`) | Ticks Saved | `1-lit` Recall (`LitOnly` [min] vs `AllOsc`) |
|---|---:|---:|---:|---|
| `d438` (`corr = 0.75, 14°`) | `8` | `86.28` vs `180.00` | `+93.72` | **`100.00%`** (`100.0%`) vs `100.00%` |
| **`EXP-NEXT-20 H3b` (`corr = 0.75, 16°`)** | **`20`** | **`94.43`** vs `180.00` | **`+85.57`** | **`100.00%`** (`100.0%`) vs `100.00%` |
| Hard (`corr = 0.75, 18°`) | `8` | `106.84` vs `180.00` | `+73.16` | **`100.00%`** (`100.0%`) vs `100.00%` |
| Hard (`corr = 0.75, 20°`) | `8` | `129.22` vs `180.00` | `+50.78` | **`100.00%`** (`100.0%`) vs `100.00%` |
| Tight (`corr = 0.80, 14°`) | `8` | `86.48` vs `180.00` | `+93.52` | **`100.00%`** (`100.0%`) vs `100.00%` |
| Tight (`corr = 0.80, 16°`) | `8` | `95.09` vs `180.00` | `+84.91` | **`100.00%`** (`100.0%`) vs `100.00%` |

---

## 4. Itemized Findings (`B#`, `M#`, `m#`) & Exact Read-Only `REPORT_ADDENDUM.md` Remediation Spec

### Blockers
- **`B1` — `FMS-5` / `D9` / `D10` Living-Mind Perplexity Attribution Refuted (`d438_probes.py:1311-1339`):**
  - *Mechanism & Proof:* `Severed_Body_PoE` (`beta=0.85, decay=0.68`) is scale-crippled relative to `LiveMind_PoE` (`beta=0.85+1.25=2.10` storing a `0.985` running document EMA `doc_vec`). Matching `beta=2.10` (`Severed_Matched210`) erases `82.7%` of `D9` on WT-2 (`+0.02803 -> +0.00485`) and beats `LiveMind_PoE` `20/0/0` on PTB (`-0.00337` nats). Directly using `L1315`'s `doc_vec` (`Direct_DocEMA`, zero oscillators/archive) beats `LiveMind_PoE` **`20/0/0` on WT-2 (`-0.00878` nats, `p = 1.91e-06`) AND `20/0/0` on PTB (`-0.01080` nats, `p = 1.91e-06`)**; `Direct_DocEMA_Lag1` beats it `19/0/1` (WT-2) & `20/0/0` (PTB); a textbook `O(1)` unigram cache beats it `20/0/0` by `-0.27531` nats (`-74.3` PPL) on WT-2 and `-0.11618` nats (`-20.3` PPL) on PTB.
  - *Remediation (`REPORT_ADDENDUM.md`, `D4_R2`):* Run full-`n = 20` causal PPL benchmark adding `Severed_Matched210`, `Direct_DocEMA`, `Direct_DocEMA_Lag1`, `Pure_DocEMA_180`, and `Simple_Unigram_Cache_MKN5` on BOTH WT-2 and PTB; explicitly **downgrade `FMS-5` / `D9` / `D10` to `SCOPED / CAUSAL-POE-ONLY (NO OSCILLATOR/ARCHIVE PPL ADVANTAGE OVER DIRECT EMA)`**!

- **`B2` — Oracle Held-Out `source_6grams` Peeking Into Decoder & 3 Tautological Hard-Constrained Sanity Gates (`d438_probes.py:343,479,1140,1167,1175`; `d438_voice.py:1238-1259`; `run_d438.py:118-121`):**
  - *Mechanism & Proof:* `Exact6GramTable` of the full held-out article (including unseen continuation tokens!) is passed into `compose_sentence()` and actively altered **`7/160` (`4.4%`) `FMS-1` queries**; removing it raises `v6_src` from `0.000` to `0.001` (failing `== 0.0`). Three gates (`fms1_verbatim_6gram_train_exact_zero`, `fms1_verbatim_6gram_source_exact_zero`, `fms1_clean_clause_rate_exact_one`) evaluate hard decoder exclusion constraints as "Non-Tautological Sanity Gates".
  - *Remediation (`REPORT_ADDENDUM.md`, `D1_R2`):* Explicitly **retract the 3 tautological hard-masked gates** from the non-tautological gate tally (re-baselining to **non-tautological gates only**); report full-`n = 20` `source_6grams=None` clean zero-peeking outputs (`FMS-1` & `FMS-4`) proving grounding is uninflated (`43.8%` Top-1, `0.0706` TF-IDF, `v6_src = 0.001`).

### Majors
- **`M1` — `Z_sem` Circularity, Unreported `55.3%` 4g / `22.2%` 5g Train Stitching, & `+0.673`-nat Fluency PPL Penalty (`d438_voice.py:1300-1317`; `REPORT.md:56-65`):**
  - *Mechanism & Proof:* `compose_sentence()` optimizes `2.8 * cos(ear_encode(generated), y_out)` in the exact `Z_sem` metric used for evaluation. Outside `Z_sem`, `Full_LiveMind` still decisively wins (`41.9%` vs `5.6%` 64-way lexical Top-1, `0.0702` vs `0.0214` TF-IDF, `20/0/0`, `p = 1.91e-06`), **but** relies on `55.3%` verbatim train 4-grams and `22.2%` train 5-grams right below the hard-banned 6-gram wall and pays `+0.67346` nats (`5.6 -> 11.1` MKN-5 PPL, `20/0/0`).
  - *Remediation (`REPORT_ADDENDUM.md`, `D1_R2`):* Add full-`n = 20` non-`Z_sem` lexical grounding table (TF-IDF cos, Lex F1, Jaccard, 64-way Top-1/Top-5, `D3` lexical flip), 3/4/5/6-gram overlap vs train & source, and external MKN-5 fluency PPL across all arms; qualify prose claims honestly as **mind-steered sub-6-gram phrase-stitched English**, not free-form semantic composition.

- **`M2` — `D2` `HotOnly_NoArchive` Half-Step Handicap (`45/12` vs `90/24`) & Unattributed `U_mind` Decomposition (`d438_probes.py:379,396,472,542`):**
  - *Mechanism & Proof:* Matching `HotOnly` to `90/24` ODE steps jumps its `Z_sem` from `0.6490 -> 0.7348` (`+0.08579`, `19/0/1`, `p = 2.67e-05`), showing `74.7%` of `D2`'s reported `Z_sem` margin was a step-count mismatch. Furthermore, `U_mind` contributes `+16.3 pp` to 64-way Top-1 (`25.6% -> 41.9%`, `p = 1.34e-05`) while `HotOnly` received `U_mind=None`.
  - *Remediation (`REPORT_ADDENDUM.md`, `D1_R2`):* Report full-`n = 20` `y_out`-only vs `U_mind`-only vs `y_out + U_mind` attribution AND matched-step `HotOnly_Matched90` (`90/24`) vs `Full_LiveMind` and `y_out`-only!

- **`M3` — `FMS-3` Basis-Misaligned Near-Identity `Abelian_SO2` Comparator, Oracle vs Fitted Asymmetry, & `wire.z_work` Blend (`d438_probes.py:750-762,820-830,915-916`):**
  - *Mechanism & Proof:* Axis-aligned `_fit_abelian_so2_blocks` yields `||R0_ab - I||_F = 0.251`, `||R1_ab - I||_F = 0.481`, returning `s_init` on `151/160` (`94.4%`) narratives; `s_fwd != s_rev` on $S_3$ restricts $w \in \{(02), (12)\}$ (`0/160` `s_fwd == s_init`); and `Full_NonAbelian` uses oracle `R0_na, R1_na` + `0.35 * wire.z_work` blend.
  - *Remediation (`REPORT_ADDENDUM.md`, `D2_R2`):* Report full-`n = 20` fair commuting comparators (`Abelian_BFrame_SO2 = 0.0625`, `Abelian_Z2_Exact = 0.0000`), pure `y_out`-only (`0.9938`), and non-`Z_sem` lexical classification (`1.0000` LexSeed / `0.8313` LexTFIDF) + MKN-5 PPL (`14.7`), transparently noting oracle-operator scope.

- **`M4` — Root-Cause Diagnostics for Both Failed Sanity Gates (`d438_probes.py:465-526,627`; `d438_voice.py:1417-1460,1522-1575`):**
  - *Mechanism & Proof:* Failed Gate 2 (`11/20`) is 100% `d438_probes.py:521` `wrong_memory_swap` contamination (clean `FoldCoreArchive` vault round-trip is `20/20` `0.000e+00`, `sha_tap == sha_notap` is `20/20`). Failed Gate 1 (`7/640`) is `7/7` verbatim opening cues of Article `#44` (`come what may is`) and Article `#34` (`the heads are at`), `0/640` generated-token defects.
  - *Remediation (`REPORT_ADDENDUM.md`, `D5_R2`):* Include full-`n = 20` clean unpolluted GoC tap + vault round-trip verification (`20/20` `0.000e+00`) and full listing of all `7/640` verbatim-cue pivot splices + generated-token-only compliance (`640/640 = 100.0%`).

- **`M5` — Inert `S7BodyConfig.adaptive_dom_frac = 0.98` Contract Violation (`d438_body.py:17,132,904-916`):**
  - *Mechanism & Proof:* `dom_frac = lit_p_sum / lit_p_sum ≡ 1.0` when `all_osc_dom_frac_ablation = False` (`0.98` vs `0.01` gives `max_diff = 0.000e+00`).
  - *Remediation (`REPORT_ADDENDUM.md`, `D5_R2`):* Disclose accurately that the `10K` halting law is **single-lit suprathreshold persistence (`n_lit == 1 & p_lit >= theta_settle` for `k_hold = 4` ticks)** with `adaptive_dom_frac` active ONLY in the legacy `AllOsc` ablation, and attach full-`n = 20` `EXP-NEXT-20 H3b` (`corr = 0.75, 16°`, `100.00%` recall, `+85.57` ticks) + `corr = 0.80, 16°` stress-test receipts!

### Minors
- **`m1` (`FMS-4` `OpenLoop` missing Pauli history, `d438_probes.py:1190-1191`):** Include `open_loop_pauli` + non-`Z_sem` TF-IDF/F1 (`D3_R2` in `REPORT_ADDENDUM.md`).
- **`m2` (`D4` & `D6` self-confirming secondary contrasts, `d438_probes.py:569-579,965`):** Explicitly annotate `D4` (hard-mask toggle) and `D6` (deterministic reversed-chain rejection) as mechanistic sanity verifications rather than independent generalization tests.
- **`m3` (Empty `clr_runtime/__init__.py` unlocked marker & deterministic `FMS-3` commutator gates, `d438_data.py:117-120`, `run_d438.py:125-126`):** Note in provenance addendum (lock in future stages).

### Exact Specification for Strictly Read-Only Full-`n = 20` Post-Audit Package (Zero Edits to Locked/Sealed Files!)
Following the `d437` post-audit discipline (`0` locked or sealed files touched; `PREREG_LOCK.json` remains `42/42 ALL MATCH`), add strictly 4 files under `experiments/lm_core/organism/studies/d438_fluent_mind_driven_speech/`:
1. `reviews/neon_xhigh_r1_review.md` — verbatim copy of this R1 audit.
2. `reviews/run_neon_r2_diagnostics.py` — pure stdlib+NumPy (`0` scipy/ML/pickle/bare-asserts) full-`n = 20` diagnostic suite (`D1_R2..D5_R2`) covering every Blocker & Major above (`B1, B2, M1–M5, m1–m3`).
3. `reviews/neon_r2_diagnostics.json` — full-`n = 20` fresh-seed empirical receipts with exact `2^20` DP Wilcoxon + 95% Student-t CIs.
4. `REPORT_ADDENDUM.md` — programmatically rendered superseding addendum (`max |diff| = 0.000e+00` against JSON) declaring **`STAGE S7 PARTIAL / SCOPE-QUALIFIED`** (with `FMS-5`/`D9`/`D10` explicitly scope-downgraded to causal-PoE-only, 3 tautological hard-masked gates retracted, and all `B1, B2, M1–M5` receipts transparently documented).
