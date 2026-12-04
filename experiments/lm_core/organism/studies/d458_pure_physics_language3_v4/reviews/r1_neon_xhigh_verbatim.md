# Independent Cold-Start Hostile R1 Audit — Stage S18 (`d458_pure_physics_language3_v4`, `LANGUAGE-3`)
**Referee:** `Neon xhigh` (Fresh, Cold-Start, Strictly Read-Only, Live-Probing; zero files created/edited/deleted; zero other reviews consulted)

- **VERDICT:** `APPROVE_WITH_SCOPING`
- **COUNTS:** `0B / 2M / 5m` (0 Blockers, 2 Majors, 5 Minors)

> **Executive Summary of Verdict:** Every cryptographic lock, cached binary hash, split-freshness salt, zero-eval-leakage check, dual-mode determinism hash (`python3 == python3 -O`), exact `2^20` Wilcoxon/Holm/BH statistical table, `12/12` physics/integrity gate, `O(128) × O(192)` invariance law, and AST purity check **reproduced cleanly with `0` Blockers**. Five of six primaries (`L3-1`, `L3-2`, `L3-3`, `L3-5`, `L3-6`) survived every live hostile stress test we threw at them (including `L3-3` at `sigma = 0.0`, `L3-5` against a 23-point fine-grid per-seed Oracle `OnlineDedup`, and `L3-6` with online EP active across all 24 chatter eviction writes). Even `L3-4` genuinely beat Per-Seed Oracle 3D (`+0.0710`, `18/20` wins) on the preregistered stream.
>
> However, live adversarial probing exposed **2 Majors** (`M1`, `M2`) and **5 Minors** (`m1..m5`) concerning **mechanistic overclaiming and report scoping**:
> 1. **`M1`:** `living_mind/thought_n2.py`'s 11 equatorial dimensions `s_self[1..11]` (`Q_perp ∈ {1} × SO(11)`) have **exact `3.331e-16` zero causal effect** on `s_self[0]`, `self_trust`, or `g_speak` (the causal dynamics reduce algebraically to a 1D scalar polar angle `psi ∈ [0.04, 1.48]`), AND `L3-4`'s gain is strictly conditioned on `OOD → Lures` block ordering (reversing to `-0.0810` under `Lures → OOD`, `+0.0010` shuffled, and trailing a matched-state `Oracle 1D-EMA(ground)` at `+0.2780`).
> 2. **`M2`:** `REPORT.md` lacks explicit scoping of the proto-syntactic / connector-bridged prose ceiling visible in `SPEECH_GALLERY.md` (where non-idiomatic outputs score `gram_fidelity = 1.000` while true human prose scores only `0.6777`), omits the `S5 = -0.0386` abstention-fallthrough explanation, and omits `PREREGISTRATION_D458.md`'s non-ODE discrete structural ops disclosure.
>
> Because **`d458` has `0B` and passes 6/6 preregistered primaries + 12/12 gates**, `d458` does **not** need to be invalidated or re-run; it is **`APPROVE_WITH_SCOPING`** as the frozen Stage S18 `LANGUAGE-3` proof-of-existence receipt **STRICTLY CONDITIONED on appending a non-mutating `REPORT_ADDENDUM.md` / official scoping record adopting all mandatory scoping bounds below** (and noting explicitly that claiming *causally coupled 12D `SO(12)_self`* or *order-robust calibration* for `living-mind v0.1.0` requires fixing `M1` in code in Stage S19+).

---

## 1. Live Verification Receipts & Exact Recomputation Tables

### 1.1 Cryptographic Lock, Custody Timeline, Zero-PII & Repo Integrity (`PASS`)
- **`PREREG_LOCK.json`:** `26/26` locked files verified live (`sha_mismatches = 0`, `size_mismatches = 0`, `abs_paths = []`, `mtime_after_lock = []`).
- **Sealed test episodes (`cache/d458_test_episodes_SEALED.json`):**
  - Actual SHA-256: `b8f2b2e8f80007189f68667a243a7900c2af503c38fc05082e04b61d5a0f36cf` (exact match to `PREREG_LOCK.json` & `d458_corpus_manifest.json`).
- **All cached binary/json SHA-256s verified (`7/7` match):**
  - `d458_corpus_tokens.npz`: `44eab4071b52dec6...` (`match=True`)
  - `d458_val_episodes.json`: `743e85d4feb3c3ff...` (`match=True`)
  - `d458_test_episodes_SEALED.json`: `b8f2b2e8f8000718...` (`match=True`)
  - `d458_spectral_manifold.npz`: `b9cd574d4bb9bb06...` (`match=True`)
  - `d458_epoch0_fixture.npz`: `5b93fe7a8677ec1b...` (`match=True`)
  - `d458_org_mkn4.npz`: `970ccc3e7402eaba...` (`match=True`)
  - `d458_ext_fluency_mkn4.npz`: `58a6de236a5ddcef...` (`match=True`)
- **Chronological Custody (`locked_at_unix = 1796361571.163`, `2026-12-04T05:19:31.163Z`):**
  - Pre-lock: `VAL_DEV_TUNING_LOG.json` (`-363.79s`), `GALLERY_DEV_VAL.md` (`-105.96s`), `PREREGISTRATION_D458.md` (`-9.22s`).
  - Post-lock: `results_d458.json`, `REPORT.md`, `SPEECH_GALLERY.md` (`+1082.76s`, matching `1022.1s` confirmatory run + ~50s `python3 -O` verification).
- **Git & Zero-PII Check:**
  - `living-mind` HEAD: `3e07799fcb88956d93a00efd43ab8945cf3237fa` (clean, `git status --short` empty).
  - `coherence-compression` HEAD: `7360afc65d4c542310e21cf5a8397f338065b765` (`foldcore_vault.py` clean).
  - Zero hardcoded `/Users/`, `/home/`, or `C:\Users\` anywhere across `d458` code/lock/reports, `living-mind/`, or `foldcore_vault.py` (sole hit is the forbidden-substring constant table in `living-mind/ci/check_ast_invariants.py`).

### 1.2 Fresh Independent Split, Zero Eval Leakage & Tuning-Log Fidelity (`PASS` with Minors `m1`, `m2`)
- **Fresh salts:** `d458_corpus.py` uses `d458_split_v1` / `d458_src_split_v1` vs `d457_corpus.py`'s `d457_split_v1` / `d457_src_split_v1`.
- **Disjointness vs `d457`:**
  - `d458 test_sealed` Gutenberg books: `{burgess-busterbrown, chesterton-ball}` vs `d457 test_sealed`: `{austen-sense}` → **0 book overlap** (`set()`).
  - Across all 4 domains, `d458` vs `d457` `doc_id` overlap is `23/378` (`6.08%`, consistent with ~5% expected under independent random re-hashing) and exact sentence overlap is `182/3134` (`5.81%`).
- **`val_dev` vs `test_sealed` `source_id` overlap:** `0`.
- **Independent live 8-gram overlap recomputation (all 6 split pairs):**
  - `val_dev vs train_combined`: **`0`** word-8-grams, **`0`** BPE-8-grams.
  - `val_dev vs ext_fluency_ref`: **`0`** word-8-grams, **`0`** BPE-8-grams.
  - `test_sealed vs train_combined`: **`0`** word-8-grams, **`0`** BPE-8-grams.
  - `test_sealed vs ext_fluency_ref`: **`0`** word-8-grams, **`0`** BPE-8-grams.
  - `test_sealed vs val_dev`: **`0`** word-8-grams, **`0`** BPE-8-grams.
  - `train_combined vs ext_fluency_ref` *(6th pair — see Minor `m1`)*: **`69,944`** word-8-grams and **`190,366`** unique BPE-8-grams (out of `6,034,452` unique in `ext_fluency_ref`, `3.15%`; `0` source/doc overlap).
- **`VAL_DEV_TUNING_LOG.json` ↔ `d458_probes.py` exact match:**
  - `VAL_TUNED_ONLINEDEDUP_THRESH`: `0.54 == 0.54`
  - `VAL_TUNED_L34_1D_PEAK`: `0.825 == 0.825`
  - `VAL_TUNED_L34_2D`: `(0.70, 0.20) == (0.70, 0.20)`
  - `VAL_TUNED_L34_3D`: `(0.45, 0.00, 0.99) == (0.45, 0.00, 0.99)`

### 1.3 Physics Purity, Dual-Mode Tests, Lie-Group & `O(128) × O(192)` Live Probes
- **`living-mind` CI & Tests (strictly read-only `-p no:cacheprovider`, `PYTHONDONTWRITEBYTECODE=1`):**
  - `python3 ci/check_ast_invariants.py` (on `living_mind/` AND on `d458_pure_physics_language3_v4/`): **`AST_AND_PURITY_GATE_PASS: 0 violations`**.
  - `python3 -m pytest -p no:cacheprovider -q`: **`26 passed in 9.80s`**.
  - `python3 -O -m pytest -p no:cacheprovider -q`: **`26 passed in 10.72s`**.
  - `foldcore_vault.py` independent AST audit (`1,959` lines): **`0` violations** (0 `assert`, 0 `argmax`/`argmin`/`argsort`/`argpartition`/`partition`/`sort`/`sorted`, 0 ML/scipy/pickle imports).
- **`d458_voice.py` AST & `_PoisonMKN4`:**
  - Selector calls in `d458_voice.py`: ONLY `_assemble_multipage_phase_bank:337` (`sorted`), `generate_od_slot_dump:394` (`.argmax`, comparator-only), and `generate_continuation:648` (single disclosed `int(np.argmax(e_total))`).
  - Zero hardcoded Mouth negation IDs (`aux_id_set`, `tok_not_id`, `tok_never_id`, `tok_no_id`, `neg_ids` all `False`).
  - `verify_poison_mkn4_zero_access(tok, man)` → **`True`**.
- **Directed Syntax Fisher-LDA (`d458_atlas.py`) — Exact `O(128) × O(192)` Invariance (incl. `det = -1` reflections):**
  - Post-fit rotation (`5` random Haar frames): `max_pol_score_err = 7.105e-15`, `max_syn_err = 2.132e-14`, `cluster_id_mismatches = 0`.
  - **From-scratch refit** of `_fit_closed_form_polarity_and_clause_axes` on rotated `(U_cent Q_128^T, W_cent Q_128^T, U_syn Q_192^T, W_syn Q_192^T)`: `max_pol_score_err = 1.166e-14`.
- **`SO(12)_self` (`living_mind/thought_n2.py`) — Lie-Group Checks + Causal Decoupling Discovery:**
  - Orthogonality & determinant (`100` random draws): `max_orth_polar = 4.441e-16`, `max_orth_perp = 6.661e-16`, `max_orth_self = 7.772e-16`, `max_det_err = 1.998e-15`, `max_comm_err = 0.000e+00`, `max_norm_err = 2.220e-16`.
  - Upper-hemisphere monotonicity: stress `0.7808 → 1.4800` (`monotonic_nondec=True`, `<= 1.48`), recovery `1.3365 → 0.0400` (`monotonic_noninc=True`, `>= 0.04`). All 12 coordinates nonzero (`max |s_self[i]| ∈ [0.1161, 0.9992]`).
  - **CRITICAL HOSTILE FINDING (`M1`):** Across 100 randomized turns, comparing full 12D `step_smooth_thought_and_self_monologue` against a pure 1D scalar integrator `psi_{t+1} = clip(psi_t + dpsi_stress - dpsi_recov, 0.04, 1.48)` with ZERO equatorial state:
    - **`max |s_self[0]_12D - cos(psi_1D)| = 3.331e-16`**
    - **`max |g_speak_12D   - g_speak_1D | = 3.331e-16`**

### 1.4 Live Bit-Exact Reproducibility & Independent Statistical Recomputation (`PASS`)
- **Live Seed `45811` (`test_sealed`) Dual-Mode Hash Verification:**
  - `python3 run_d458.py --one-seed-hash 45811 test_sealed`: `fb196f87e2355cc36063e89ad2715f90222cd69050ac54cdc84e2bd4a65d9c30`
  - `python3 -O run_d458.py --one-seed-hash 45811 test_sealed`: `fb196f87e2355cc36063e89ad2715f90222cd69050ac54cdc84e2bd4a65d9c30`
  - Exact match to `results_d458.json` and `REPORT.md`!
- **Independent Exact `2^20` DP Two-Sided Wilcoxon + Holm–Bonferroni + BH-FDR Recomputation from `results_d458.json` rows (`0.0e+00` error on every cell):**

| ID | Key | Mean Δ | SD | Min / Max | Pos/Neg/Tie | Exact `p` | `p_holm` / `q_bh` | Err vs Reported |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `L3-1` | `L3_1_diff` | `+0.143410` | `0.077663` | `-0.0326 / +0.3085` | `19/1/0` | `3.814697e-06` | `1.144409e-05` | `0.0e+00` |
| `L3-2` | `L3_2_diff` | `+0.200000` | `0.000000` | `+0.2000 / +0.2000` | `20/0/0` | `1.907349e-06` | `1.144409e-05` | `0.0e+00` |
| `L3-3` | `L3_3_diff` | `+0.243750` | `0.104953` | `+0.0417 / +0.4167` | `20/0/0` | `1.907349e-06` | `1.144409e-05` | `0.0e+00` |
| `L3-4` | `L3_4_diff` | `+0.133000` | `0.058499` | `+0.0400 / +0.2400` | `20/0/0` | `1.907349e-06` | `1.144409e-05` | `0.0e+00` |
| `L3-5` | `L3_5_diff` | `+0.066923` | `0.040957` | `+0.0000 / +0.1430` | `20/0/0` | `1.907349e-06` | `1.144409e-05` | `0.0e+00` |
| `L3-6` | `L3_6_diff` | `+0.063791` | `0.076917` | `-0.0564 / +0.2086` | `15/5/0` | `2.325058e-03` | `2.325058e-03` | `0.0e+00` |
| *Extra* | `L3_5_vs_oracle_odedup_diff` | `+0.059257` | `0.036695` | `+0.0000 / +0.1299` | `20/0/0` | `1.907349e-06` | *(unadj.)* | — |
| `S1` | `S1_isolated_so12_self_diff` | `+0.226000` | — | — | `20/0/0` | `1.907349e-06` | `2.861023e-06` | `0.0e+00` |
| `S2` | `S2_pure_n0_denoise_diff` | `+0.056051` | — | — | `20/0/0` | `1.907349e-06` | `2.861023e-06` | `0.0e+00` |
| `S3` | `S3_procrustes_f1_diff` | `+0.330034` | — | — | `20/0/0` | `1.907349e-06` | `2.861023e-06` | `0.0e+00` |
| `S4` | `S4_loop_suppression_diff` | `+0.647114` | — | — | `20/0/0` | `1.907349e-06` | `2.861023e-06` | `0.0e+00` |
| `S5` | `S5_c0_vs_argmax_ggs_diff` | `-0.038594` | — | — | `0/13/7` | `2.441406e-04` | `2.441406e-04` | `0.0e+00` |
| `S6` | `S6_dual_gen_min_cov_diff` | `+0.270944` | — | — | `13/0/7` | `2.441406e-04` | `2.441406e-04` | `0.0e+00` |

- **Integrity Gates `G1..G12`:** Independently recomputed `12/12 PASS` (exact match to `results_d458.json` and `REPORT.md`).

### 1.5 Hostile Break-Attempt Stress Tests on `L3-1..L3-6`
1. **`L3-3` Zero-Noise Attack (`sigma = 0.00` vs `0.72`, first 5 sealed seeds) — SURVIVED:**
   - `sigma = 0.00` (clean `v_seq`, zero artificial noise): `Full_Z2 = 0.9167` (`neg=0.9333`, `aff=0.9000`) vs `No_Z2_KeepNegInVSeq = 0.7667` (`neg=0.6833`, `aff=0.8500`), **`diff = +0.1500`**.
   - `sigma = 0.72`: `Full_Z2 = 0.8500` vs `No_Z2_KeepNegInVSeq = 0.5500`, **`diff = +0.3000`**.
   - Conclusion: `L3-3`'s dedicated `$Z_2$` polarity channel advantage is genuine and does NOT rely on artificial `v_seq` noise.
2. **`L3-5` Fine-Grid 23-Point Oracle `OnlineDedup` Attack (`0.30..0.85` step `0.02`, 5 sealed seeds) — SURVIVED:**
   - `Sleep_C3 = 0.9556` vs Fine-Grid Oracle `OnlineDedup` (`chatter_corrob=True`): `0.8821` (`diff = +0.0735`); (`chatter_corrob=False`): `0.8827` (`diff = +0.0729`).
   - Conclusion: Complete-linkage `|clique| >= 3` sleep genuinely dominates single-pass pairwise `OnlineDedup` across all thresholds.
3. **`L3-6` Continuous Online EP During Chatter Eviction Flush (`run_ep_learning=True` on all 24 chatters, all 20 sealed seeds) — SURVIVED:**
   - `chatter run_ep_learning=False` (as in `d458`): `EP_On = +0.1127`, `diff vs max(0, RawCue) = +0.0735` (`15/20` pos).
   - `chatter run_ep_learning=True` (continuous online EP during flush): `EP_On = +0.1039`, `diff vs max(0, RawCue) = +0.0647` (`15/20` pos).
   - Conclusion: Post-eviction synaptic memory in `W_ep` survives active online EP interference during eviction.
4. **`L3-4` Adversarial Suite (all 20 sealed seeds, `pair_any_2plus` pool = `94/378` articles) — EXPOSED `M1`:**
   - Standard order (`OOD → Lures → Recovery`):
     - `Full_SO12_self = +0.2310`, `NoSelf = +0.0050`, `ValTuned_3D = +0.0930`
     - `Pooled Oracle 3D = +0.1250` at `(0.40, 0.00, 0.99)`
     - **`Per-Seed Oracle 3D = +0.1600`** → `Full` still beats Per-Seed Oracle 3D by **`+0.0710` (`18/20` wins)**!
     - **`Per-Seed Oracle 1D-EMA(ground) = +0.2780`** → `Full` loses by **`-0.0470`** to a matched 1-scalar EMA!
   - **Swapped degraded block order (`Lures → OOD → Recovery`):**
     - `Full_SO12_self` **reverses to `-0.0810`** (worse than `NoSelf = +0.0050`, `ValTuned_3D = +0.0930`, and `0.0` always-abstain!).
   - **Random i.i.d. shuffled 50-turn stream:**
     - `Full_SO12_self` **collapses to `+0.0010`** (vs `NoSelf = +0.0040`, `ValTuned_3D = +0.0930`).
   - Query-type breakdown (`std` order, 20 seeds pooled): `ood` turns drop `self_trust` (`0.967 → 0.420`), acting as a session-degradation lead-in before `lure` turns (`assert = 0.058`, `trust = 0.398`, `util = -0.115`), followed by gradual recovery during `id_rec1`/`id_rec2` (`assert = 0.643 / 0.607`).
5. **`L3-1` Human-Prose Evaluator Calibration & Abstention Check (Seed `45811`) — EXPOSED `M2`:**
   - True human target sentences (`16` targets scored directly by `evaluate_continuation`): `bpe_splice = 0.0625`, `dbl_verb = 0.3125`, `syntax_clash = 0.0625`, **`gram_fidelity = 0.6777`** (and `Verbatim_kNN_Recite` across all 20 seeds: `gram_fidelity = 0.6765`, `dbl_verb = 0.203`, `bpe_splice = 0.1625`), nearly indistinguishable from `FactoredSpectral_C0`'s `gram_fidelity = 0.6499`.
   - Seed `45811` `L3-1` abstention: `C0 = 3/16` vs `ArgmaxKNN = 0/16` (explaining `S5 = -0.0386`, `0/13/7`); when `C0` abstains in `L3-1`, `d458_voice.py` still emits ungrounded free-running manifold prose (`"the first season of his father, and was a little of their power"` on `4/16` gallery items in `SPEECH_GALLERY.md`).

---

## 2. Detailed Findings (`0B / 2M / 5m`)

### Blockers (`0B`)
None.

### Majors (`2M`)

- **`M1` — `SO(12)_self` 11D Equatorial Subspace Is Causally Decoupled (`3.331e-16` Exact Equivalence to a 1D Scalar) & `L3-4` Gain Reverses on `Lures → OOD` / Shuffled Streams:**
  - **Evidence:** In `living_mind/thought_n2.py` (lines 170–240), `Q_polar` rotates strictly in `span(e_0, s_perp / ||s_perp||)` by `dpsi(arccos(s_self[0]), total_stress)`, while `Q_perp ∈ {1} × SO(11)` commutes identically with `<·, e_0>` (`0.000e+00`). Because nothing reads `s_self[1..11]` causally, `Q_perp` produces ornamental equatorial precession (`||s_self[2:]|| = 0.682`) while `s_self[0]` and `g_speak` remain identical to a 1D bounded scalar integrator `psi ∈ [0.04, 1.48]` to `3.331e-16`.
  - Furthermore, while `L3-4` genuinely proves stateful superiority over all stateless thresholds (including Per-Seed Oracle 3D `+0.0710`, `18/20`) on an `OOD → Lures → Recovery` stream, it was not benchmarked against a 1D stateful comparator (`Oracle 1D-EMA(ground) = +0.2780` vs `Full = +0.2310`), and its advantage reverses sharply under `Lures → OOD → Recovery` (`-0.0810` vs `ValTuned_3D = +0.0930`) or i.i.d. shuffled turns (`+0.0010` vs `+0.0930`).
  - **Required Remediation / Scoping:** For the frozen `d458` record, explicitly scope `L3-4` as **1D polar-angle stateful trust calibration** embedded in `SO(12)_self` (acknowledging dims `1..11` are causally uncoupled in `v0.0.3-dev` and that the gain holds specifically for OOD-preceded degraded sessions, not reversed or i.i.d. streams). If genuine 12D non-Abelian `SO(12)_self` causal coupling is claimed for `living-mind v0.1.0`, it must be implemented in `thought_n2.py` and benchmarked against stateful 1D-EMA controls in a follow-up study (`S19`).

- **`M2` — `L3-1` `gram_fidelity` Ceiling Saturation Against Human Prose (`0.65` vs `0.68`) & Missing Qualitative Prose-Ceiling / `S5` / Discrete-Ops Scoping in `REPORT.md`:**
  - **Evidence:** Direct inspection of `SPEECH_GALLERY.md` shows `FactoredSpectral_C0` outputs such as *"As with real roots, and second root of the very called square by a root of his third to be an root called it was a cube of their root"* and *"Szabó is the most internationally and his famous for their Hungarian and filmmaker since the late 1960."* receiving **`gram_fidelity = 1.000` (`ggs = 1.000`)**, while true human target sentences score only **`gram_fidelity = 0.6777`** (`dbl_verb = 0.3125` false positives on real English). High-frequency connector insertion (`"of his"`, `"to be an"`, `"and was a"`) averages continuation NLL into the human band (`6.00` vs `6.42`), masking pervasive preposition/determiner/clause ungrammaticality.
  - Neither `REPORT.md` nor `PREREGISTRATION_D458.md` explicitly states that `FactoredSpectral_C0` achieves **proto-syntactic, connector-bridged, ordered, low-loop, polarity-faithful synthesis — NOT transformer-grade or human-idiomatic English fluency**; `REPORT.md` also omits explanation of the `S5 = -0.0386` (`0/13/7`) C0-abstention trade-off (and abstention fallthrough to ungrounded filler prose in `L3-1`) and omits `PREREGISTRATION_D458.md`'s non-ODE discrete structural ops disclosure.
  - **Required Remediation / Scoping:** Include an explicit scoping section in the official `LANGUAGE-3` record / `REPORT_ADDENDUM.md` stating the exact qualitative prose level, human `gram_fidelity` calibration baseline (`0.68`), `S5` abstention trade-off, and full discrete structural ops inventory.

### Minors (`5m`)

- **`m1` — Overstated `"all 6 split pairs"` 8-gram zero-overlap claim:** `PREREGISTRATION_D458.md:43` and `REPORT.md:8` state `0` word-8-gram and `0` BPE-8-gram overlap across *"all 6 split pairs"*. Live verification confirms `0` overlap across all **5 evaluation split pairs** (`val/test` vs `train/ext` and `val` vs `test`), while the 6th pair (`train_combined vs ext_fluency_ref`, document/source-disjoint) shares `69,944` word-8-grams and `190,366` unique BPE-8-grams (`3.15%`, largely shared Wikipedia boilerplate across distinct articles). Correct wording to *"all 5 evaluation split pairs (0 doc/source overlap across all 6 pairs)"*.
- **`m2` — Rotated Gutenberg `test_sealed` novel list inaccuracy (`edgeworth-parents` absent):** `PREREGISTRATION_D458.md:4,41` lists `{edgeworth-parents, chesterton-ball, burgess-busterbrown}` as `test_sealed` Gutenberg novels. Because `max_eval_docs_per_domain = 120` caps `gutenberg_fiction` after Brown fiction (`22`) + `burgess-busterbrown` (`21`) + `chesterton-ball` (`77`), `edgeworth-parents` has **`0` episodes** in `d458_test_episodes_SEALED.json` (and `val_dev` contains `26` Brown fiction + `94` `austen-persuasion`, `0` `chesterton-brown` / `bryant-stories`). Still 100% novel-disjoint from `d457` (`austen-sense`).
- **`m3` — Minor `.npz` parameter-accounting & offline-seed disclosure slips:** Exact counts match `d458_spectral_manifold.npz` (`35,738,402` formula live / `35,857,861` total `.npz` elements). However, `PREREGISTRATION_D458.md:27` lists `shannon_info` (`50,257`) in the auxiliary parenthetical even though `d458_atlas.py:751` already counts it inside `live_continuous_parameters`, whereas `18,689` live runtime floats (`Q_rebase`, `w_pol`, `mu_x_freq`, `w_corr_curr`, `u_junc`, `v_pred_orth`, `e_pol_fold`, `pol_thresh` = `0.052%`) sit outside `live_continuous_parameters`. Also explicitly enumerate `d458_atlas.py`'s small offline seed lists for `w_corr_curr` (`9` tokens), `u_junc` (`19` tokens), and `v_pred_orth` (`33` verbs / `24` nouns) alongside the `6` polarity minimal pairs.
- **`m4` — Missing discrete-ops disclosure in `REPORT.md` & benign `sorted(...)` calls:** Mirror `PREREGISTRATION_D458.md:21`'s non-ODE discrete structural ops disclosure (ring-buffer eviction, offline `|clique| >= 3` greedy clique clustering) into `REPORT_ADDENDUM.md`, and note Python `sorted(lit_indices, key=...)` (over 1–2 lit page indices) in `living_mind/organism.py:547` and `d458_voice.py:337`.
- **`m5` — Minor comparator disclosures & stale `d457` docstrings:** Note `Hybrid_DisclosedMKN4`'s `boost = 5.0` vs `cap_boost = 9.5` (`d458_voice.py:602`, reported comparator outside primary contrast), note `L3-3`'s symmetric full-sentence `k_topic` override (`d458_probes.py:644`), and update stale `d457` references in `living_mind/__init__.py:5`, `README.md:3`, and `ci/check_ast_invariants.py:18` on the next non-frozen commit.

---

## 3. Mandatory Scoping Notes for the Official `LANGUAGE-3` Record (`REPORT_ADDENDUM.md`, Zero Mutation to Locked `d458` Files)

To record Stage S18 (`d458`) honestly under **`APPROVE_WITH_SCOPING`**, attach these binding scope boundaries verbatim to the official `LANGUAGE-3` milestone record:
1. **Language Synthesis Scope (`L3-1` / `M2`):** `d458` demonstrates **pure-physics, zero-NN, zero-MKN-4, `O(128) × O(192)`-invariant, ordered, low-loop (`rep4 = 0.0009`), zero-BPE-shredding (`0.0000`), polarity-faithful proto-syntactic / connector-bridged synthesis** (`35.74M` live / `35.86M` total `.npz` elements) — **NOT** human-idiomatic or transformer-grade fluency. `gram_fidelity` (`0.6499` vs true human `0.6777`) is a structural-defect + NLL-band proxy, not a human grammaticality oracle. `S5 = -0.0386` (`0/13/7`) reflects `C0`'s conservative abstention (~19% on delayed single-fact recall where `ArgmaxKNN` never abstains) coupled with `d458_voice.py` falling through to free-running manifold text rather than silence on abstained `L3-1` queries.
2. **Self-Calibration Scope (`L3-4` / `M1`):** `d458` demonstrates **1D polar-angle stateful multi-turn epistemic trust calibration** (`psi ∈ [0.04, 1.48]`, embedded inside `SO(12)_self`) beating all stateless 1D/2D/3D thresholds (including Per-Seed Oracle 3D, `+0.0710`, `18/20`) on OOD-preceded degraded sessions (`OOD → Lures → Recovery`). The 11 equatorial dimensions `s_self[1..11]` (`Q_perp ∈ {1} × SO(11)`) are causally uncoupled (`3.331e-16`) in `living-mind v0.0.3-dev`; stateful 1D-EMA comparison and order-robust / coupled-12D `SO(12)_self` dynamics are deferred to Stage S19.
3. **Corpus, Parameter & Structural-Op Precision (`m1..m5`):** Zero word-8-gram and zero BPE-8-gram overlap holds strictly across all **5 evaluation split pairs** (`0` doc/source overlap across all 6 pairs); `test_sealed` `gutenberg_fiction` draws from `{burgess-busterbrown, chesterton-ball}` + Brown fiction (`0` overlap with `d457`'s `austen-sense`); total `.npz` elements are `35,857,861` (`35,757,091` runtime continuous floats including `Q_rebase` and 7 small axis vectors + `100,770` discrete/count entries); discrete non-ODE structural operations are fast ring-buffer eviction, offline `|clique| >= 3` greedy clique clustering, 1–2 page `sorted(lit_indices)`, and the single greedy `np.argmax(e_total)` token readout.
