# Stage S23 (`d463_pure_physics_language3_v9`) — Post-R1 Audit Addendum (`REPORT_ADDENDUM.md`)

**Date:** `2026-12-04`
**Purpose:** Candid, strictly non-mutating post-R1 addendum resolving **Claude Opus 5.5 (`xhigh`) R1 Majors `M1` and `M2`** and transparently documenting all Minor errata/caveats (`m1`–`m14` from [r1_opus_5_5_xhigh_verbatim.md](reviews/r1_opus_5_5_xhigh_verbatim.md) and `m1`–`m6` from [r1_neon_xhigh_verbatim.md](reviews/r1_neon_xhigh_verbatim.md)).
**Custody Guarantee:** **ZERO locked files in `PREREG_LOCK.json` (`27/27` files + `8/8` binary/JSON caches + `d463_test_episodes_SEALED.json`), `results_d463.json`, `REPORT.md`, and `SPEECH_GALLERY.md` were modified.** All new analyses below come from the strictly additive, clearly labelled exploratory post-audit script `d463_exploratory_m1_m2.py` -> `results_d463_exploratory_m1_m2.json`.

---

## 1. Explicit Milestone Scope & Honest Claim Qualification (Resolves Opus `M2`)

> **EXPLICIT `LANGUAGE-3` MILESTONE INTERPRETATION:**
> Stage S23 (`d463`, `6/6` preregistered primaries passing Holm–Bonferroni, `14/14` integrity & physics gates, `3-seed python3 == python3 -O` bit-parity `True`) establishes that **every pure-physics organ on ONE unified canonical organism spine (`living-mind v0.0.5-dev`, commit `de936b93`) is causally necessary relative to physical ablations and weak / scalar / per-page baselines** — specifically:
> 1. Phase-clock + spherical-cap synthesis beats unordered, blurred-cap, severed, and slot-dump ablations (`L3-1`, `+0.0992`, `20/0/0`);
> 2. Continuous `C0` bistability beats all non-hysteretic recall baselines (`L3-2`, `+0.2000`, `20/0/0`);
> 3. Dual-chart `$Z_2$` polarity channel beats `No_Z2_KeepNegInVSeq` at zero noise (`L3-3`, `+0.1021`, `18/1/1`);
> 4. `12D` directional `SO(12)_self` generalizes unseen-page source distrust where per-page lookup tables (`-0.4849`), all `val_dev`-tuned scalar/EMA/3-scalar-EMA baselines (`<= +0.0021`), and even per-session oracle scalar baselines (`Oracle_1EMA_c = +0.0229`, `Oracle_3D = +0.0198`) fail (`L3-4`, `+0.1125`, `15/3/2`);
> 5. `|clique| >= 3` offline `C3` sleep beats awake, read-time pooling, val-tuned online dedup, and per-seed `Oracle_OnlineDedup` (`L3-5`, `+0.0760`, `19/1/0`);
> 6. Bipartite Centered EP beats 1-step Hebbian and post-eviction baselines (`L3-6`, `+0.0190`, `16/4/0`);
> 7. Exact `$O(128) \times O(192)` improper-reflection (`det = -1`) equivariance holds live with `THOUGHT` active to `<= 9.56e-15` (`60/60` text parity, `0/53` wrong-frame).
>
> **What `LANGUAGE-3` does *NOT* claim:**
> - It does **NOT** claim that these constrained pure-physics mechanisms outperform the strongest tuned discrete or unconstrained higher-dimensional baselines. Specifically, **`Full_12D_SO12` (`+0.1167`) LOSES on the locked 271-doc test set to the `10.7×`-larger unconstrained 128D continuous baseline `ValTuned_VectorEMA_128D` (`+0.1568`, Δ = `-0.0401`, `6/11/3`, `p = 0.1556`)** (and trails by `-0.0047` on the clean 226-doc subset below). Similarly, `FactoredSpectral_C0` trails `ValTuned_ArgmaxKNN` (`-0.0038` on `comb24`; significantly worse on stored-only `S5` `-0.0088`, `q_bh = 0.031`) and `Matched_ArgmaxKNN` (`-0.0063`, `p = 0.148` on `271` docs; significantly worse `-0.0064`, `0/11/9`, `p = 9.77e-4` on `clean226`), `Persistent_C0` ties fixed `Schmitt_Trigger_kNN(0.30, 0.45)` (`+0.0000`), and `Bipartite_Centered_EP` is statistically level with `Ridge_Offline(lambda=2.0)` (`+0.0072`, `p = 0.053`).
> - It does **NOT** claim fluent prose: `FactoredSpectral_C0` emits **grounded telegraphic / proto-syntactic continuations** (`G14` composite structural proxy `0.457` vs `Human = 0.830`, `Shuffled_Human = 0.316`, `OD_SlotDump = 0.308`; see `SPEECH_GALLERY.md`).

### Exploratory Paired Contrasts vs Strongest Tuned / Unconstrained Baselines (`n = 20`, Exact `2^20` DP Wilcoxon)

| Dataset | Exploratory Contrast | Mean A | Mean B | Mean Δ (`A - B`) | SD | Pos/Neg/Tie | Exact `p` | Honest Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---|
| Locked `271` docs | **`Full_12D_SO12 − ValTuned_VectorEMA_128D`** | `+0.1167` | `+0.1568` | **`-0.0401`** | `0.1105` | `6/11/3` | `1.556e-01` | **`12D` loses to `10.7×`-larger `128D` EMA** |
| Locked `271` docs | `FactoredSpectral_C0 − ValTuned_ArgmaxKNN` (`comb24`) | `+0.4848` | `+0.4886` | `-0.0038` | `0.0152` | `2/8/10` | `1.934e-01` | Parity / slight deficit |
| Locked `271` docs | `FactoredSpectral_C0 − Matched_ArgmaxKNN` (`comb24`) | `+0.4848` | `+0.4911` | `-0.0063` | `0.0165` | `2/6/12` | `1.484e-01` | Parity / slight deficit |
| Locked `271` docs | `Persistent_C0 − Schmitt_Trigger_kNN(0.30, 0.45)` | `+1.0000` | `+1.0000` | `+0.0000` | `0.0000` | `0/0/20` | `1.000e+00` | Exact tie |
| Locked `271` docs | `Bipartite_Centered_EP − Ridge_Offline(lambda=2.0)` | `+0.1173` | `+0.1101` | `+0.0072` | `0.0137` | `14/6/0` | `5.317e-02` | Parity |
| Exploratory `clean226` | **`Full_12D_SO12 − ValTuned_VectorEMA_128D`** | `+0.1359` | `+0.1406` | **`-0.0047`** | `0.0938` | `9/10/1` | `9.920e-01` | Statistical tie / slight deficit |
| Exploratory `clean226` | `FactoredSpectral_C0 − ValTuned_ArgmaxKNN` (`comb24`) | `+0.4571` | `+0.4594` | `-0.0023` | `0.0114` | `1/9/10` | `8.398e-02` | Parity / slight deficit |
| Exploratory `clean226` | `FactoredSpectral_C0 − Matched_ArgmaxKNN` (`comb24`) | `+0.4571` | `+0.4636` | `-0.0064` | `0.0100` | `0/11/9` | `9.766e-04` | `C0` trails `Matched_ArgmaxKNN` |
| Exploratory `clean226` | `Persistent_C0 − Schmitt_Trigger_kNN(0.30, 0.45)` | `+1.0000` | `+1.0000` | `+0.0000` | `0.0000` | `0/0/20` | `1.000e+00` | Exact tie |
| Exploratory `clean226` | `Bipartite_Centered_EP − Ridge_Offline(lambda=2.0)` | `+0.1184` | `+0.1166` | `+0.0018` | `0.0147` | `12/8/0` | `5.706e-01` | Parity |

---

## 2. Full Prior-Eval Reuse Disclosure & Exploratory Strictly-Clean `226`-Doc Sensitivity Analysis (Resolves Opus `M1`)

### Candid Disclosure of Prior-Program Eval Reuse
While `d463`'s internal 5-split train/ext/cal/val/test separation is strictly zero-overlap (`0` doc/source overlap across all 10 split pairs; `0` word/alnum/BPE 8-gram overlap across all eval & `ext_cal_holdout` pairs against `train_combined` and `ext_fluency_ref`), Opus 5.5 R1 accurately identified two omissions in `d463_corpus.py:759-772`'s cross-study exclusion scan:
1. It scanned `d457`–`d462` only, omitting earlier completed `LANGUAGE-3` studies **`d455`** and **`d456`**.
2. It looked for `{tag}_ext_cal_holdout.json`, silently skipping **`d460_ext_human_cal.json`**.

Scanning all `19` prior eval/cal JSON files across **`d455`–`d462`** (`5,093` unique `doc_id`s, `38,918` unique sentences) reveals exact overlap in `d463_test_episodes_SEALED.json` (`271` docs, `2,154` sentences):
- `d455_test_episodes_SEALED.json`: `0` `doc_id` hits, `26` sentence hits;
- `d455_val_episodes.json`: `0` `doc_id` hits, `47` sentence hits;
- `d456_test_episodes_SEALED.json`: `5` `doc_id` hits, `44` sentence hits;
- `d456_val_episodes.json`: `14` `doc_id` hits, `132` sentence hits;
- `d460_ext_human_cal.json`: `5` `doc_id` hits, `4` sentence hits.
- **Total overlapping docs in `d463_test_episodes_SEALED.json`:** **`45` of `271` docs** (`250` unique overlapping sentences; `wt103 = 20`, `ptb = 19`, `brown = 4`, `gutenberg = 2`).
- **Book-level & source-file reuse across the 9-iteration program (`d455`–`d463`):** Because NLTK Gutenberg contains only 11 suitable full-length English narrative novels across 9 sequential studies, Gutenberg books rotated across studies: `d463`'s test book **`chesterton-ball`** also supplied `77` docs of `d458` test, `7` docs of `d456` val/test, and `5` docs of `d462` cal; `d463`'s val book **`edgeworth-parents`** was used in `d459` & `d461` test; `d463`'s cal book **`austen-persuasion`** was used in `d457` & `d458` val; and one Brown source file (`cc11`) is shared with `d456` test. Within `d463` itself, all 5 splits remain 100% book-disjoint and strictly disjoint from `train_org` and `ext_fluency_ref`. Accordingly, `d463`'s locked `271`-doc sealed test should be described as **internally train/test zero-overlap and zero-overlap against the `4,216` scanned `d457`–`d462` eval IDs** (the full `d457`–`d462` pool including `d460_ext_human_cal.json` is `4,289` IDs, with `5` `doc_id` hits via `d460_ext_human_cal.json`), NOT globally fresh across `d455`–`d462` at the sentence, Brown-file, or Gutenberg-book level.

### EXPLORATORY POST-AUDIT SENSITIVITY (NOT PREREGISTERED): Dropping ALL `45` Overlapping Docs → `226` Doc/Sentence-Clean Docs
Running the exact locked `d463` organism and probes (`d463_exploratory_m1_m2.py`, `results_d463_exploratory_m1_m2.json`, `n = 20` seeds `46311..46330`) after dropping **every single one of the `45` overlapping docs** leaves **`226` docs / `1,825` sentences** (`wt103 = 100 docs / 898 sents`, `ptb = 56 / 314`, `brown = 25 / 250`, `gutenberg = 45 / 363`) that are **strictly zero-overlap at the document, exact-sentence, normalized-sentence, and 8-gram levels** across ALL `19` prior `d455`–`d462` eval/cal files (while retaining book-level reuse of `chesterton-ball` and Brown file `cc11` noted above).

Every single one of the **`6/6` primaries** and **`14/14` gates** holds (`L3-3`, `L3-4`, `L3-5` strengthen; `L3-6` weakens modestly from `16/4/0, p=8.31e-3` to `13/7/0, p=2.15e-2` while still passing Holm–Bonferroni):

| ID | Exploratory `clean226` Mean Δ | SD | Pos/Neg/Tie | Exact `p` | `p_holm` | Pass |
|---|---:|---:|---:|---:|---:|---|
| `L3-1` | `+0.0952` | `0.0380` | `20/0/0` | `1.907e-06` | `1.144e-05` | PASS |
| `L3-2` | `+0.2000` | `0.0000` | `20/0/0` | `1.907e-06` | `1.144e-05` | PASS |
| `L3-3` | `+0.1375` | `0.0621` | `19/0/1` | `3.815e-06` | `1.144e-05` | PASS |
| `L3-4` | `+0.1307` | `0.1098` | `17/3/0` | `7.057e-05` | `1.411e-04` | PASS |
| `L3-5` | `+0.0859` | `0.0169` | `20/0/0` | `1.907e-06` | `1.144e-05` | PASS |
| `L3-6` | `+0.0162` | `0.0348` | `13/7/0` | `2.148e-02` | `2.148e-02` | PASS |

- **Exploratory `clean226` Integrity Gates:** **`14/14` PASS** (`G14`: `Human = 0.8324`, `Shuffled = 0.3109`, `C0 = 0.4433 > OD_SlotDump = 0.3116`; `G9`: `unseen_rec = 0.9458`, `noncontr = 0.7778` on the `18`-sentence reduced pool `14/18` vs `19/24` on `271` docs, `aff_spec = 0.9167`, `unseen_bal = 0.9313`, `comp_aff = 1.0000` `n=2`; `L3-3` Mouth `Full_Z2 = 0.9146` vs `No_Z2 = 0.7771`; `L3-4` `Full = +0.1359`, Role A `+0.1646`, Role B `+0.1073` vs `ValTuned_PerPageTable = -0.4719`; `L3-5` `Sleep_C3 = 0.9536` vs `Oracle_OnlineDedup = 0.8842`; `L3-6` `EP = +0.1184` vs `Hebbian = +0.0986`).
- **Full 20-Seed Runtime `PoisonMKN4` Verification (Addresses Opus `m7`):** On `clean226`, `G2` was evaluated using the stronger live runtime wrapper `_AuditedMKN4Wrapper` (rather than the locked 1-sentence smoke test), monitoring all **`6,732`** non-hybrid `generate_continuation(..., use_mkn4_prior=False)` utterance-level calls across all `20` seeds and verifying **`0` MKN-4 access violations** (while `Hybrid_DisclosedMKN4` triggered `5,508` token-step `log_probs_all_vocab()` lookups).

---

## 3. Errata & Candid Disclosures Addressing R1 Minors (Opus `m1`–`m14` & Neon `m1`–`m6`)

1. **Erratum to `REPORT.md:13` & Stale Locked-Script Docstrings (`Opus m1, m2` / `Neon m1, m2`):** Because locked `run_d463.py:931` retained earlier Run-1 bullet prose, `REPORT.md:13` mistakenly writes `q_w = 0.9945` and omits the dual-chart `0.30 * Σ_384_syn` / `0.30 * Σ_192_usyn` blend, the `d463_voice.py` `is_clitic_cont_mask` / unified Mouth `open_idx` / `corr_thresh = 0.60` fixes, and the `d463_evaluators.py` `(pos - 1 == start)` BPE guard. Non-executing docstrings/comments in the locked scripts (`d463_atlas.py:7,12`, `d463_probes.py:949-958`, etc.) also retain legacy `d459`–`d461` stage notes (kept unedited to preserve `PREREG_LOCK.json` custody). The authoritative executed configuration — matching `d463_atlas.py`, `d463_spectral_manifold_meta.json`, `VAL_DEV_TUNING_LOG.json`, `PREREGISTRATION_D463.md` (§1, §3), and `REPORT.md:11,33` — is **Dual-Chart (`0.70 * Σ_640 + 0.30 * Σ_384_syn`) Smooth 6-Pair `tanh` Consensus (`tau = 3.5`, `q_w = 0.9935`, `pol_thresh = 3.40230`, `pol ⊥ corr` residual `1.084e-19`)**, `corr_thresh = 0.60`, `is_clitic_cont_mask`, unified Mouth `open_idx`, and `(pos - 1 == start)`.
2. **Hyperparameter Disclosure (`Opus m3`):** While the polarity axes and threshold quantile (`q_w = 0.9935`) use zero gradient optimization or iterative training, the scalar hyperparameters `q_w` (`0.9930 → 0.9940 → 0.9935` across `d461`–`d463`), `tau = 3.5`, dual-chart weight `0.70/0.30`, `corr_thresh = 0.60`, `open_shannon_floor = 6.75`, `cap_boost = 9.5`, and `gamma_scope = 0.22` were manually chosen on `val_dev` (not recorded as formal grids in `VAL_DEV_TUNING_LOG.json`).
3. **Evaluator, Sub-Split & Interpretive Caveats (`Opus m4, m5, m6, m9, m10, m11, m12` / `Neon m3, m4, m5, m6`):**
   - Both evaluator changes after `d462` (removing the `-0.15` PMI offset and adding `(pos - 1 == start)` to `has_bpe_subword_splice`) moved in the lenient direction while `G14` thresholds remained fixed, and `ext_cal_holdout` contains only `n = 3` Gutenberg sentences.
   - `gram_fidelity` (`G14`) is a **composite structural-proxy heuristic**, NOT a true grammaticality metric (as shown in `SPEECH_GALLERY.md`, awkward telegraphic sentences such as `"The liberum veto (Latin and his Latin free of the veto of which were parliamentary to a device..."` can score `0.773`).
   - Measured `bpe_splice = 0.0031` (`1/320`) is a near-zero mask residual, NOT a strict `0.0` invariant.
   - `G9`'s sealed compositional-affirmative pool contains only `n = 2` fixed sentences (`2/2 = 1.0000`), and its non-contraction pool is the same `24` fixed sentences across seeds on `271` docs (`19/24 = 0.7917`; `14/18 = 0.7778` on `clean226`; note `_CORE_NONCONTR_UNSEEN_RE` includes harmless `unable` and omits `neither`/`failed`).
   - `L3-2` is deterministic (`+0.2000`, `SD = 0.0000` across `20` identical replicates; `p = 1.91e-6` reflects structural separation, not stochastic sampling variance).
   - "Zero explicit word `n`-gram tables" applies specifically to **`n >= 2`** word count tables: `d463_spectral_manifold.npz` stores the `50,257`-entry unigram count vector `uni_cnt` (discrete/metadata) and rank-32 factorized trigram pivot tensors (`piv_left`, `piv_right`) for `256` pivot tokens.
   - For PTB, a "source" is a 6-sentence block (`d463_corpus.py:481-485`), so adjacent blocks from the same WSJ article may fall in different splits (though triple zero 8-gram overlap still holds).
   - Fresh random Haar improper-reflection draws for the polarity field can reach `~7.08e-15` (vs `1.22e-15` cited in `PREREGISTRATION_D463.md:21`, still float64 machine precision `> 100×` below `1e-12`).
4. **AST CLI Flag, Git Anchoring & `-O` Determinism Caveat (`Opus m8, m13, m14`):**
   - `living-mind/ci/check_ast_invariants.py` will be hardened to reject unknown flags (like `--extra-dir`) explicitly during the `living-mind v0.1.0` cutover (after `d463` R2 completion, keeping `living-mind` untouched at `de936b93` during `d463` audit).
   - All `d453`–`d463` study receipts and `PREREG_LOCK.json` files are committed & pushed to `Foundation/main` upon `d463` R2 approval, and future studies (`LANGUAGE-4+`) will commit `PREREG_LOCK.json` prior to running confirmatory seeds.
   - `results_d463.json` does not log whether the parent process used `-O`; because all bare `assert`s are forbidden by the AST gate and there are no `__debug__` branches, the `python3 == python3 -O` check is weak by construction (though live `python3` and `python3 -O` reruns independently confirm exact bit-parity).

---

## 4. Unanimous Dual-Family R2 Approval

- **Claude Opus 5.5 (`xhigh`) R2** (`reviews/r2_opus_5_5_xhigh_verbatim.md`): **`0 Blocker / 0 Major / 6 Minor — APPROVE LANGUAGE-3`** (editorial R2 Minors `m1`, `m2`, `m4`, `m6` incorporated directly into this addendum above; `m5` AST flag + git commit resolved immediately in `Foundation` commit and `living-mind v0.1.0` cutover).
- **Fresh Cold-Start Neon (`xhigh`) R2** (`reviews/r2_neon_xhigh_verbatim.md`): **`0 Blocker / 0 Major / 4 Minor — APPROVE LANGUAGE-3`**.
- **Final Verified Disposition:** **`LANGUAGE-3: PASS (UNANIMOUS DUAL-FAMILY 0B / 0M)`** under the explicitly qualified scope in §1.
