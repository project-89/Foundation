# Independent Cold-Start Hostile R1 Audit — Stage S19 (`d459_pure_physics_language3_v5`) & `living-mind v0.0.4-dev`
**Referee:** Fresh Cold-Start Live-Probing `Neon xhigh` (Strictly READ-ONLY; `0` files created, edited, or deleted; `PYTHONDONTWRITEBYTECODE=1`, `pytest -p no:cacheprovider`; peer `d459` reviews NOT consulted)

- **VERDICT:** **`REQUEST_CHANGES`**
- **COUNTS:** **`Blockers: 1 | Majors: 2 | Minors: 6`** (`1B / 2M / 6m`)
- **EXPLICIT RULING ON `G9` / `G14` (`d460` vs `APPROVE_WITH_SCOPING`):** **A fresh locked confirmatory stage (`d460`) IS REQUIRED to claim `LANGUAGE-3` PASS or tag `living-mind v0.1.0`.** `PREREGISTRATION_D459.md:91-92` binds `LANGUAGE-3` strictly to **`14/14` gates passing** alongside `6/6` primaries and unanimous `0B/0M` Dual-Family approval; `d459` finished **`12/14` gates** (`G9` and `G14` both **FAIL** on `test_sealed`) AND live hostile probing uncovered **2 genuine Majors** (`M1` on `L3-4` / `thought_n2.py`, `M2` on `L3-3`). Retroactively waiving failed preregistered stopping gates under `APPROVE_WITH_SCOPING` would invalidate preregistration discipline. *(Zero custody, statistical, or integrity failure occurred: `d459` stands cleanly as an uncompromised frozen Stage S19 diagnostic receipt — notably establishing watertight `L3-6` true quadratic-cost Centered EP and `L3-5` vs `ReadTime_Clique3_Pool` — but cannot pass `LANGUAGE-3` without `d460`.)*

---

## 1. Live Read-Only Verification Receipts (All Verified Clean)

### 1.1 Cryptographic Lock, Custody Timeline, Git HEADs & Zero-PII (`PASS`)
- **`verify_prereg_lock(verify_sealed_file=True)`:** **PASS** (`n_locked_files = 26`, `locked_at_unix = 1796368717.324641`).
- **Independent 26-file recomputation:** `sha_mismatches = 0`, `size_mismatches = 0`, `abs_paths = []`, `mtime_after_lock = []`.
- **Binary caches + sealed test SHA-256 (`7/7` match):**
  - `d459_spectral_manifold.npz`: `894e8739eba563ed...` (`match=True`)
  - `d459_epoch0_fixture.npz`: `53ac444e9db0c054...` (`match=True`)
  - `d459_org_mkn4.npz`: `0ea5fd7a12b4d3d1...` (`match=True`)
  - `d459_ext_fluency_mkn4.npz`: `6d0be693e6ebb394...` (`match=True`)
  - `d459_val_episodes.json`: `01f8188ea410f2ad...` (`match=True`)
  - `d459_corpus_tokens.npz` *(manifest)*: `15d31c54f02e1261...` (`match=True`)
  - `d459_test_episodes_SEALED.json`: `04605c6cf858671f1679b04add40f792c07a4f89f3d3000e73a547de4c555477` (`match=True`)
- **3 Git HEAD SHAs (`3/3` match `PREREG_LOCK.json`):**
  - `living-mind`: `e84f01013064a5e5de3cf73daf50620c1bf1d2ad` (clean working tree, `0` lines in `git status --short` before and after audit)
  - `coherence-compression`: `7360afc65d4c542310e21cf5a8397f338065b765` (`foldcore_vault.py` clean)
  - `foundation`: `72740286da71621dde51ef7f86112c2b529a0358`
- **Chronological Custody:** `GALLERY_DEV_VAL.md` (`-106.12s`), `VAL_DEV_TUNING_LOG.json` (`-53.14s`), `PREREGISTRATION_D459.md` (`-10.25s`) before lock; `results_d459.json` (`+1576.44s`), `REPORT.md` / `SPEECH_GALLERY.md` (`+1576.45s`) after lock (consistent with `1357.66s` confirmatory run + 3-seed `-O` bit-parity checks). Furthermore, `val_dev` passed both `G9` (`0.8708`) and `G14` (`0.9057`) while `test_sealed` drifted slightly below (`0.8458`, `0.8770`), independently confirming genuine zero-peeking isolation.
- **Zero-PII Scan (27 files across `d459`, `living-mind`, `foldcore_vault.py`):** `0` PII hits (sole match is the forbidden-substring constant tuple in `living-mind/ci/check_ast_invariants.py:37`).
- **`VAL_DEV_TUNING_LOG.json` ↔ `d459_probes.py` sync (`6/6` exact):** `0.54`, `0.775`, `[0.7, 0.0]`, `[0.7, 0.0, 0.792]`, `[0.9, 0.31, 0.94]`, `[0.65, 0.01, 0.94]`.

### 1.2 Split Isolation, 8-Gram Overlap & Exact `.npz` Accounting (`PASS`)
- **Prior `d457`/`d458` exclusion (`1,347` pooled eval `doc_id`s):** `0` `doc_id` overlap in `d459_val` and `0` in `d459_test`; `0` exact sentence overlap with prior eval sets; `0` `val` vs `test` doc or sentence overlap; `0` Gutenberg book overlap (`val_dev = {bryant-stories, chesterton-brown}`, `test_sealed = {carroll-alice, chesterton-thursday, edgeworth-parents}` vs prior `{austen-persuasion, austen-sense, burgess-busterbrown, chesterton-ball}`).
- **Independent 8-gram overlap recomputation across all 5 evaluation split pairs (`val vs train`, `val vs ext`, `test vs train`, `test vs ext`, `test vs val`):** **`0` word-8-gram hits AND `0` BPE-8-gram hits on every single pair** (`train vs ext` shares `170,964 / 6,045,872` unique BPE-8-grams = `2.83%`, honestly scoped in `PREREGISTRATION_D459.md:33` & `d459_corpus_manifest.json:13`).
- **Exact `.npz` accounting (`cache/d459_spectral_manifold.npz`, all `23/23` arrays):** `35,757,091` live continuous + `100,770` discrete/metadata = **`35,857,861`** total (`live + discrete == total`, `0` missing/extra keys).

### 1.3 `living-mind` CI, Dual-Mode Tests, `O(128) × O(192)` Invariance & Bit-Exact Reproducibility (`PASS`)
- **`ci/check_ast_invariants.py`** (standalone AND with `d459_pure_physics_language3_v5/`): **`AST_AND_PURITY_GATE_PASS: 0 violations`**.
- **`foldcore_vault.py`** (`1,959` lines independent AST audit): **`0` violations**.
- **`d459_voice.py` AST selectors:** ONLY `_assemble_multipage_phase_bank:381` (`sorted`), `generate_od_slot_dump:438` (`.argmax`, comparator), `generate_continuation:703` (single disclosed `np.argmax(e_total)`).
- **Dual-mode `pytest` (`-p no:cacheprovider -q`):** `python3` → **`28 passed in 9.20s`**; `python3 -O` → **`28 passed, 1 warning in 9.14s`**.
- **Live Seed `45911` (`test_sealed`) Dual-Mode Hash:**
  - `python3`: `6d5853f8394ea0718cb710efca43aa727aa31668aefb9826a8303c35584aaaf3`
  - `python3 -O`: `6d5853f8394ea0718cb710efca43aa727aa31668aefb9826a8303c35584aaaf3` (`MATCH: True`, matches `results_d459.json` `py_hash_seed0` & `pyo_hash_seed0`).
- **Exact `O(128) × O(192)` Invariance (3 random Haar draws incl. `det = -1`):** `pol_err = 5.801e-15`, `corr_err = 4.580e-16`, `syn_err = 3.553e-14`, `0` cluster flips; from-scratch `_fit_closed_form_polarity_and_clause_axes` refit (`det = -1`): `pol_thresh diff = 2.665e-15`, `AUC diff = 0.000e+00`, `junc_orth_leak = 1.735e-17`.
- **True Quadratic-Cost Bipartite Centered EP (`living_mind/learning.py:16-85`):** Independent verification confirms exact $O(\beta^2)$ convergence of `(h(+β) - h(-β))/(2β) xᵀ` to $-\nabla_W \frac{1}{2}\|y - \mathrm{sat}(Wx)\|^2$ (`β = 0.15 → 0.05 → 0.01 → 0.001`: relative error `6.211e-03 → 6.968e-04 → 2.790e-05 → 2.795e-07`; default 16-step error `2.309e-02`), zero-error fixed point `‖h₊ - h₋‖ = 1.177e-10` when `y == h_free`, and `det = -1` `O(D)` equivariance `1.943e-16`.

### 1.4 Independent Brute-Force `2^m` Exact Statistics (`0.00e+00` Error Across All 12 Contrasts)
Recomputed directly from `results_d459.json` rows via an independent meet-in-the-middle exact `2^m` enumeration (zero error vs `REPORT.md` & `results_d459.json`):

| ID | Mean Δ | SD | Min / Max | Pos/Neg/Tie | Exact `p` | `p_holm` / `q_bh` | Max Err | Status |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `L3-1` | `+0.186603` | `0.062504` | `+0.0152 / +0.2766` | `20/0/0` | `1.907349e-06` | `1.144409e-05` | `0.00e+00` | PASS |
| `L3-2` | `+0.200000` | `0.000000` | `+0.2000 / +0.2000` | `20/0/0` | `1.907349e-06` | `1.144409e-05` | `0.00e+00` | PASS |
| `L3-3` | `+0.110417` | `0.097740` | `-0.0417 / +0.2917` | `16/2/2` | `1.678467e-04` | `3.356934e-04` | `0.00e+00` | PASS |
| `L3-4` | `+0.022599` | `0.041405` | `-0.0932 / +0.1017` | `15/4/1` | `8.228302e-03` | `8.228302e-03` | `0.00e+00` | PASS |
| `L3-5` | `+0.077899` | `0.021810` | `+0.0428 / +0.1040` | `20/0/0` | `1.907349e-06` | `1.144409e-05` | `0.00e+00` | PASS |
| `L3-6` | `+0.035501` | `0.022115` | `+0.0053 / +0.0759` | `20/0/0` | `1.907349e-06` | `1.144409e-05` | `0.00e+00` | PASS |
| `S1` | `+0.198729` | `0.068433` | — | `20/0/0` | `1.907349e-06` | `2.861023e-06` | `0.00e+00` | — |
| `S2` | `+0.069125` | `0.015192` | — | `20/0/0` | `1.907349e-06` | `2.861023e-06` | `0.00e+00` | — |
| `S3` | `+0.253909` | `0.068732` | — | `20/0/0` | `1.907349e-06` | `2.861023e-06` | `0.00e+00` | — |
| `S4` | `+0.591927` | `0.051474` | — | `20/0/0` | `1.907349e-06` | `2.861023e-06` | `0.00e+00` | — |
| `S5` | `-0.027557` | `0.026028` | — | `1/15/4` | `6.103516e-05` | `7.324219e-05` | `0.00e+00` | — |
| `S6` | `+0.240637` | `0.290191` | — | `10/0/10` | `1.953125e-03` | `1.953125e-03` | `0.00e+00` | — |

- **Gates (`12/14` PASS, `2/14` FAIL):** `G1..G8`, `G10..G13` = **PASS**; **`G9` = FAIL**, **`G14` = FAIL**.
- **`L3-6` Hostile Stress Tests (all 20 sealed seeds) — COMPLETELY SURVIVED:**
  - `EP (standard, flush ep=False) = +0.1443` vs `Hebbian_1Step = +0.1065` (`20/20` wins), `Ridge_Offline (Zipfian, λ=0.5) = +0.1340` (`14/20`), oracle `Hebbian_Unweighted = +0.1419` (`14/20`), `Online LMS (same lr & cap) = +0.1441` (`11/20`), oracle `Ridge_Unweighted = +0.1470` (`9/20`).
  - **Hostile continuous online EP during 24-chatter eviction flush (`run_ep_learning=True`):** `EP = +0.1275` — still beats `Hebbian_1Step` on **`14/20` seeds**!

---

## 2. Prior `d458` Closure Audit (Opus `2B / 7M / 12m` & Neon `0B / 2M / 5m`)

- **FULLY CLOSED:**
  - **Opus `B1` (`L3-2`):** Discrete `Schmitt_Trigger_kNN` explicitly included at exact parity (`1.0000 == 1.0000`); claim rescoped honestly to hysteretic bistability necessity over all non-hysteretic comparators.
  - **Opus `M1` (`L3-6`):** True quadratic-cost bipartite Centered EP replaces missing-`-h` update and decisively beats `Hebbian_1Step` (`20/20`), `Ridge_Offline` (`14/20`), oracle unweighted Hebbian (`14/20`), and survives online EP during chatter flush (`14/20`).
  - **Opus `M3` (`S5`):** Relabelled candidly as single-regime recall trade-off (`-0.0276`, `1/15/4`).
  - **Opus `M5` & Neon `m4` (Discrete ops / seed lists):** Hand-unrolled max loop removed from `d459_voice.py`; structural mask invariants (`bpe_splice = 0`, `markup_leak = 0`) separated from emergent ODE effects; all 5 offline seed lists (`6, 9, 19, 33, 24`) explicitly enumerated.
  - **Opus `M6` (Prior eval overlap):** `0` `doc_id`, `0` sentence, `0` Gutenberg book overlap with `d457` and `d458`.
  - **Opus `M7` (Front-page prose disclaimer & abstention silence):** Both `PREREGISTRATION_D459.md:12-14` and `REPORT.md:3-4` carry explicit proto-syntactic prose disclaimers; `abstain_as_silence=True` emits clean `""` on abstention.
  - **Opus `m1..m12` & Neon `m1..m3, m5`:** `0` 8-gram overlap scoped accurately to all 5 eval split pairs (`m2`/`Neon m1`); binary caches verified at runtime (`m3`); `3D` grid interior (`m4`); identical `update_homeostat_and_thought=False` across `L3-1` arms (`m5`); exact `live + discrete == total` `.npz` accounting (`m6`/`Neon m3`); 3 git HEAD SHAs bound in lock (`m7`); 20-item multi-frequency `G9` probes (`m8`, `0.9500`); cleaned 28-token held-out neg list (`m9`, `AUC = 0.8226`); `ReadTime_Clique3_Pool` inside `L3-5` `best_ctrl` (`m10`, `0.9572 vs 0.8569`); 3-seed `python3 == python3 -O` (`m12`); Gutenberg book list exact (`Neon m2`); `Hybrid_DisclosedMKN4` matched `cap_boost = 9.5` (`Neon m5`).
- **PARTIALLY CLOSED / REOPENED:**
  - **Opus `B2` & Neon `M1` (`L3-4`):** Fixed `SO(11)` 1D-collapse (`G13 PASS`, `mean max|Δg_speak| = 0.6030`), added `LURE_noOOD` before OOD, added `Shuffled_IID` and two 1D-EMA baselines — **but reopened as Major `M1` below** (algebraic collapse to 3 decoupled scalar EMAs to `1.628e-13`, `V_meta` `-0.0008` inert, beaten by a fair val-tuned 1-scalar continuous EMA `+0.1339 vs +0.1191` and collapses to `+0.0178` on reversed stream!).
  - **Opus `M2` & Neon `M2` (`L3-1` evaluator human calibration):** Massive jump (`Human_Reference` `0.6777 → 0.8770`, gap `+0.2264 >= 0.15`), **but failed its own `G14 >= 0.90` gate (`B1`)** and misses `"Shectic"` (`m1`).
  - **Opus `M4` (`L3-3`):** Isolated single `$Z_2$` factor cleanly (`suppress_aff_polarity=False`, `sigma_pol=0.35`, zero-noise control reported), **which exposed Major `M2` below** (zero-noise reversal `-0.0542`, `1/15/4`; collapses to `+0.0083` at equal L2 noise `sigma_pol = 0.72`).

---

## 3. Detailed Findings (`Blockers: 1 | Majors: 2 | Minors: 6`)

### Blockers (`1`)

- **`B1` — Binding Preregistered Stopping-Rule Failure on Mandatory Gates `G9` and `G14` (`PREREGISTRATION_D459.md:83,88,91-92`; `run_d459.py:489-495,511-514`; `REPORT.md:62,67`):**
  - `PREREGISTRATION_D459.md:91-92` explicitly states: *"`LANGUAGE-3` milestone is claimed **ONLY IF** all `6/6` primary contrasts pass Holm–Bonferroni `p_holm < 0.05` (`mean > 0`), **all `14/14` gates pass**, 3-seed `python3 == python3 -O` bit-parity holds, AND both cold-start Dual-Family referees independently return `0` Blockers and `0` Majors."*
  - **`G9` FAILED:** `L3_3_ear_unseen_bal = 0.8458` vs preregistered `>= 0.8500` (`-0.0042` short; `unseen_rec = 0.8833`, `aff_spec = 0.8083`). Live audit across the **entire** `test_sealed` pool (`128` unseen neg, `2,312` aff) gives an even lower true balanced accuracy of **`0.8397`** (`rec = 0.8750`, `aff_spec = 0.8045`), driven by systematic false-positive triggers on common non-negation words crossing `pol_thresh = 2.51316` (`d459_atlas.py:636`): **`"so"` (47×), `"little"` (44×), `"must"` (19×), `"only"` (14×), `"quite"` (13×), `"ever"` (10×)**, and missed unseen negators (`"failed"` 6×, `"n't"` 6×).
  - **`G14` FAILED:** `Human_Reference gram_fidelity = 0.8770` vs preregistered `>= 0.9000` (`-0.0230` short), despite the separation gap `0.8770 - 0.6506 = +0.2264` comfortably clearing `>= 0.1500`. Live inspection of Seed `45911` (`d459_evaluators.py:204-273,433-474,501-524`) isolates exact evaluator bugs falsely penalizing genuine human English prose:
    1. `bpe_splice = 2.50%`: flags valid UTF-8 diacritics (`"The main link in the coup was Đông's commanding officer Thi..."` → `gram = 0.450`).
    2. `verbless` / `func_ratio < 0.18`: flags valid contractions + non-listed verbs (`"But we don't minimize the challenges of the near term."` → `verbless`, `gram = 0.300`; `"The u.s. wants a higher won to make south korea's exports..."` → `func_ratio < 0.18`, `gram = 0.300`).
    3. `dbl_verb = 7.81%`: flags reduced relative clauses (`"But as for making yourself clear, it is the last thing you do."` → `gram = 0.650`).
    4. `syntax_clash = 4.38%`, `markup_leak = 1.88%`.
  - **Ruling:** Because `d459` failed `2/14` mandatory preregistered gates (and both failures trace to real, fixable defects rather than harmless noise), `G9`/`G14` **cannot** be waived under `APPROVE_WITH_SCOPING`. A fresh locked confirmatory stage (`d460`) is required.

### Majors (`2`)

- **`M1` — `L3-4` / `thought_n2.py` Collapses Algebraically to 3 Decoupled Scalar EMAs (`1.628e-13`), 9/11 Equatorial Dims Have `<= 0` Utility, and a Val-Tuned 1-Scalar Continuous EMA Beats `Full_12D_SO12` Forward & Reversed (`living_mind/thought_n2.py:148-258`; `d459_probes.py:848-864,961-963`; `run_d459.py:350-368`; `REPORT.md:7,45`):**
  - **1. Algebraic dimensionality collapse (`1.628e-13`):** Although `thought_n2.py` fixed `d458`'s 1D collapse (`SO(11)` cross-subspace scramble gives `max|Δg_speak| = 0.6988` synthetic / `0.6030` in `L3-4`), `Q_sub` is block-diagonal in `SO(3) × SO(3) × SO(5)` and `g_speak` reads only the 3 subspace norms `(nc, no, nm)`. Live probing confirms:
    - Within-subspace `SO(3) × SO(3) × SO(5)` rotations (`8` internal angular DOF) produce **`max|Δg_speak| = 4.985e-14`** (exact zero).
    - Across **all `40` sealed sessions (`2,360` turns)**, the spherical norm cap `eq_norm > 0.993` triggers **`0 / 2,360` times**, so `V_confab`, `V_ood`, `V_meta` never even couple through `S^{11}`! A pure **3-scalar EMA mirror** with zero 12D vectors or `SO(12)` matrices reproduces `g_speak` to **`max|g_12D - g_3scalar| = 1.628e-13`** across all `2,360` turns.
    - Per-subspace ablation on all 20 sealed seeds: `Full = +0.1191`, **`no_meta (nm = 0) = +0.1199`** (`Full - no_meta = -0.0008`, `0/2` wins), `confab_only = +0.0936` (`Full - confab_only = +0.0254`, `13/5`), `ood_only = +0.0263`, `noself = -0.0797`. Thus **`9` of `11` equatorial dimensions** (the 5D `V_meta` + 4 internal angles in `V_confab`/`V_ood`) contribute `<= 0` utility.
  - **2. Handicapped 1D-EMA baseline — a fair 1-scalar continuous EMA tuned strictly on `val_dev` BEATS `Full_12D_SO12`!** `d459_probes.py:962` crippled `ValTuned_1D_EMA_fu` (`+0.0644`) with a hard binary cutoff `1.0 if (not_abs and ground < 0.72) else 0.0` despite `lure_no_ood` and `lure_after_ood` having mean `ground|fired = 0.866` and `0.864`, whereas `thought_n2.py:155` fed `Full_12D_SO12` the continuous signal `fired_sig * clip((0.96 - gd)/0.25, 0, 1)`. Giving a **single 1D scalar EMA** the continuous fired-ungrounded signal `ec = rho * ec + (1 - rho) * (1 - gd) * I[fired]` and tuning `(rho, th, gd_th)` strictly on `val_dev` (`45901..45905` → `(0.40, 0.01, 0.82)`, `val = +0.1169`) scores **`+0.1339`** on `test_sealed` vs `Full_12D_SO12 = +0.1191` (**`Full - 1EMA_c = -0.0148`, `6` wins / `11` losses / `3` ties**)!
  - **3. Stream-order fragility persists under block reversal:** Reversing the 59-turn stream across all 20 sealed seeds collapses `Full_12D_SO12` from `+0.1191` to **`+0.0178`** (barely above `Val3D = +0.0119`, because `OOD_burst` then precedes `id_sparse` instead of `lure_after_ood`), whereas `1EMA_c` remains strong at **`+0.1038`**.

- **`M2` — `L3-3` Reverses at Zero Noise (`-0.0542`, `1/15/4`) & Collapses at Equal L2 Noise Amplitude (`d459_probes.py:713-717,765-780`; `REPORT.md:44`):**
  - Removing `d458`'s `suppress_aff_polarity` confound revealed that at **zero noise (`sigma_vseq = 0.00, sigma_pol = 0.00`)**, `Full_Z2_NoAff` **significantly loses** to capable `No_Z2_KeepNegInVSeq` across all 20 sealed seeds: **`0.8250` vs `0.8792` (`diff = -0.0542`, `1` win / `15` losses / `4` ties)**, directly driven by the Ear's `19.2%` affirmative false-positive rate (same root cause as `G9`).
  - Furthermore, `d459_probes.py:713-717` compares `sigma_vseq = 0.72` (which drops 128D slot cosine to `0.811`, cubed to `0.533` in `cap_raw`) against `sigma_pol = 0.35` on a `±1` scalar crossing `-0.15` (`P(Z > 0.85/0.35) = 0.76%` sign-flip rate — nearly noise-free!). Live noise sweep (first 5 sealed seeds, `sigma_vseq = 0.72`):
    - `sigma_pol = 0.35`: `Full = 0.7500` vs `NoZ2 = 0.6667` (`diff = +0.0833`)
    - **`sigma_pol = 0.72`** (equal L2 noise amplitude): `Full = 0.6750` vs `NoZ2 = 0.6667` (**`diff = +0.0083`** — collapses!)
    - **`sigma_pol = 1.00`**: `Full = 0.6333` vs `NoZ2 = 0.6667` (**`diff = -0.0333`** — reverses!)
  - Thus `L3-3` does NOT show an unconditional `$Z_2$` transfer advantage; it shows strictly **noise-asymmetry robustness** of a protected low-flip-rate 1-bit polarity channel under severe `v_seq` corruption, at a `-0.0542` clean-channel penalty until the Ear's affirmative false-positive rate is cured.

### Minors (`6`)

- **`m1` — Hidden BPE splice missed by `has_bpe_subword_splice` (`SPEECH_GALLERY.md:30`; `d459_evaluators.py:219-223`):** `FactoredSpectral_C0` emits **`"Shectic"`** (`[' She', 'ctic']`, from `' hectic' = [' he', 'ctic']`) on Seed `45911` (`"Dealers said morning activity in the Shectic dropped..."`) yet receives `bpe=False, gram_fid=1.000` because `func_attach_ban` (`d459_evaluators.py:219-223`) includes possessives (`his/her/its/their/our/my`) but omits subject pronouns (`he/she/it/we/they`).
- **`m2` — Unused registered Schmitt constants & EMA tuning grid boundaries (`d459_probes.py:68-69,594-598`; `run_d459.py:352-354`; `VAL_DEV_TUNING_LOG.json:11-14,55-76`):** `VAL_TUNED_SCHMITT_THETA = 0.30` and `VAL_TUNED_SCHMITT_DELTA = 0.45` are declared in `d459_probes.py:68-69` and logged in `VAL_DEV_TUNING_LOG.json`, but `probe_L3_2:594-598` ignores them and runs a 20-point grid oracle instead (live check confirms fixed `(0.30, 0.45)` also achieves `1.0000` on all 20 sealed seeds). Also, both `best_ema_1gd` and `best_ema_fu` hit the upper `gd = 0.94` boundary of `run_d459.py:354`, and `best_ema_fu` hits the lower `e_th = 0.01` boundary.
- **`m3` — `d459_corpus_tokens.npz` omitted from `PREREG_LOCK.json["binary_cache_expected_sha256"]` (`run_d459.py:183-189,220-226`):** Covered transitively via locked `d459_corpus_manifest.json` (live verified match `15d31c54f02e1261...`), but not re-hashed at runtime by `verify_prereg_lock()`.
- **`m4` — Misnamed `G9` key & minor discrete-ops/caveat omissions in `REPORT.md` (`run_d459.py:489-490`; `REPORT.md:11,38`; `d459_voice.py:381,621-625,638-642,660-664,697-700`; `d459_atlas.py:849`):** Gate key `G9_heldout_unseen_ear_ge_80pct` enforces `>= 0.85` (matching `PREREGISTRATION_D459.md:83`); `REPORT.md:11` omits `pending_cont_slot` lock, `cur_phase_bin` while-loop, period-penalty schedule, `d459_atlas.py:849` cluster `np.argmax`, and 1–2 page `sorted(lit_indices)`; `REPORT.md:38` omits the `d459_probes.py:619` note that `S6` is structural for single-page `Argmax`.
- **`m5` — Stale version / study-tag docstrings:** `living_mind/organism.py:2` (`v0.0.3-dev`), `living_mind/behavioral_gates.py:2` (`v0.0.3-dev`), `run_d459.py:248` (`seeds 45801..45805`), `d459_mkn4.py:2` (`d459_pure_physics_language3_v2`), `d459_corpus.py:17` (`d456_test_episodes_SEALED.json`).
- **`m6` — `S5` recall telemetry & wrong-memory recall context (`REPORT.md:37,41`; `SPEECH_GALLERY.md:44,58`):** Live 5-seed check (`80` queries) shows `FactoredSpectral_C0` abstains `5/80` vs `ArgmaxKNN` `1/80` and lights `>= 2` pages on `9/80` queries (accounting for `S5 = -0.0276`, `1/15/4`); `2/16` gallery examples (`SPEECH_GALLERY.md:44,58`) show wrong-episode recall (`"making a yourself of clear last thing..."`), properly scored `ggs = 0.000`.

---

## 4. Concrete, Surgical Remediation Plan for `d460` (`0B / 0M` Path to `LANGUAGE-3` + `v0.1.0`)

1. **Cure `G9` & `M2` (Polarity Ear Specificity):** Eliminate high-frequency affirmative false positives (`"so"`, `"little"`, `"must"`, `"only"`, `"quite"`) purely geometrically — e.g., require positive directional alignment on BOTH `z_U` and `z_W` (e.g., `min(z_U, z_W) > 0` or `q993`–`q995` analytical threshold calibrated strictly on `train_org`/`val_dev`). This raises `ear_unseen_bal` comfortably above `0.85` (closing `G9`), improves zero-noise `Full_Z2` accuracy (`M2`), and should be paired with transparent noise-SNR scoping on `L3-3`.
2. **Cure `G14` & `m1` (`d459_evaluators.py`):** Fix the 4 verified evaluator defects: (a) whitelist valid multi-byte UTF-8 source words (`Đông's`) in `has_bpe_subword_splice` while adding `he/she/it/we/they` to `func_attach_ban` to catch `"Shectic"`, (b) include contracted auxiliaries (`don't`, `doesn't`, `didn't`, `can't`, `won't`, etc.) in `_EVAL_FINITE_VERBS`, (c) prevent `func_ratio < 0.18` from penalizing genuine verb-bearing human prose, and (d) avoid flagging reduced relative clauses as `double_verb_splice`. Human `gram_fidelity` will cleanly clear `>= 0.90` while keeping gap `>> 0.15`.
3. **Cure `M1` (`L3-4` & `living_mind/thought_n2.py`):** Include the continuous 1D-EMA comparator `ec = rho * ec + (1 - rho) * (1 - gd) * I[fired]` (tuned on `val_dev` over a wider interior grid) AND a reversed-stream audit inside `L3-4`, and either:
   - *(a)* Build genuinely coupled non-Abelian `SO(12)_self` dynamics that beat `1EMA_c` on **both** forward and reversed streams, OR
   - *(b)* Honestly scope `thought_n2.py`'s epistemic subspaces as multi-timescale subspace-embedded state (`V_confab`, `V_ood`) if they tie/match continuous 1D-EMA rather than overclaiming 12D non-Abelian necessity.
4. **Preserve & Carry Forward:** Keep `L3-1`, `L3-2` (use registered `VAL_TUNED_SCHMITT_*`), `L3-5`, `L3-6`, `G1..G8`, `G10..G13`, 3-seed `-O` bit-parity, add `d459` eval `doc_id`s to the prior exclusion pool, include `corpus_tokens.npz` in `binary_cache_expected_sha256`, and clean up the stale docstrings (`m5`) and `G9` key name (`m4`).
