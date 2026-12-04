# Adversarial Scientific Referee Report (Neon xhigh, Fresh Cold-Start Live-Probing): Stage S16 (`d456_pure_physics_language3_v2`) & Unified Spine `living-mind` (`v0.0.2-dev` @ `76aaa87`)

## 1. Verdict
**`REVISE`**

## 2. Issue Tally
**`3 Blockers / 5 Majors / 6 Minors` (`3B / 5M / 6m`)**

*(Strict read-only discipline maintained throughout: all probes ran via `PYTHONDONTWRITEBYTECODE=1 python3 -B` stdin and `pytest -p no:cacheprovider`; zero files were created, edited, or deleted inside `d456_pure_physics_language3_v2/`, `d455_broad_corpus_language3_organism/`, `living-mind/`, or `foundation/`.)*

---

## 3. Prior `d455` Resubmission Conditions Scorecard

Mapping every Blocker & Major from both `d455` R1 reviews (`r1_opus_5_5_xhigh_verbatim.md` and `r1_neon_xhigh_verbatim.md`) against live S16 (`d456` + `living-mind v0.0.2-dev`) evidence:

| Prior `d455` Item | Description | S16 Status | Live Verification Summary |
|---|---|---|---|
| **Neon B1 / Opus M4** | Coordinate-wise `np.tanh` broke `$O(D)` equivariance (`G5`/`G6` FAIL, `TV-01` false pass) | **PASS** | Radial `(tanh(\|\|d\|\|)/\|\|d\|\|)*d` in `learning.py:35-40` fixes `G5` (`max_vec=2.50e-16`, `max_hraw=4.44e-16`), `G6` (`60/60`, `52/52` non-abstain), `G7` (`0/52`), and `TV-01` now directly tests `W_ep`, `ep_predict`, and `n_lit>=2`. |
| **Neon B4 / Opus M2** | Cross-split `/out/` mirror leakage (`38.9%` in `dialogue_narrative`) & project-internal repos | **PASS** | 4 external public corpora only (`0` project-internal docs in `test_sealed`), content-SHA256 dedup + global 8-gram gate; live independent scan finds `0` val–test exact/8-gram overlaps and `0` 8-gram hits in `train_new_domains`, `ext_fluency_ref`, and `train_wt103`. |
| **Opus M1 / Neon m1** | `"0-n-gram / 0 MB"` label hiding `167M`-param (`762 MB`) PMI-SVD + trigram operators | **PASS** | Relabeled honestly (`Factored Low-Rank PMI-SVD + Continuous Fiber Manifold, 0 Explicit N-Gram Count Tables`) and compressed `5.6×` to `35,397,329` continuous params (`135.8 MB` fp32; total npz `35,516,791` elements). |
| **Opus M5 / Neon M5 (EP half)** | `L3-6` Centered EP tested in-sample on same 6 pairs | **PASS** | Now trains strictly on `sent[0..2]` and evaluates on unseen `sent[3..4]` (`+0.0474`, `20/0/0`); live probe confirms genuine article selectivity (`+0.0411` same-article vs `-0.0078` other-article in 4-article simultaneous training). |
| **Opus M6 / Neon M5 (`G8` half)** | Tautological `G8` Gram check & refit gain misattributed to Procrustes `Q_rebase` | **PARTIAL** | Tautology removed and causal Epoch-0 → Epoch-1 `Q_rebase` test added (`cos = 0.6681` vs `-0.0561`), **but** lexical decoding F1 still collapses `90.3%` (`0.0617` vs `0.6371` in-epoch; **M5**). |
| **Opus B1 / Neon B3** | `C0` necessity unproven vs capable baselines; `L3-2(b)` false comment; `Argmax_kNN` beats `C0` on `L3-1` | **FAIL (`B1`)** | `L3-2(b)` now genuinely generates text (`min_cov = 0.3164`) and vocal-tract override is decoupled (`S4`), **but** stateless `Softmax_kNN` ties `C0` `20/20` on VC (`0.5698 == 0.5698`), a 1-line linear Cue-EMA + `Softmax_kNN` ties the entire `L3-2` composite (`0.7849 == 0.7849`), AND `RecallOnly_ArgmaxKNN` still beats `C0` significantly on `L3-1` (`lemma_F1`: `-0.0441, p=1.05e-3`; `signed_ord_f1`: `-0.0260, p=1.06e-2`). |
| **Opus B2 / Neon B2** | `L3-3` / `G9` polarity collapses to literal `' not'` spike & drops 81% of negated sentences | **FAIL (`B2`)** | Uniform 3-word prefix keeps `77.4%` (`253/327`) of negated sentences and seeds are disclosed, **but** fitting `pos_weight=800..1000` logistic hyperplanes in `640D` on the exact `33+4+3` test-matched tokens compiles a dictionary lookup (**random 33-token control gets identical `33/33` + `2` FP**), misses `8/8` (`0%`) unseen negations/correlatives, and Mouth emits `100%` (`41/41`) `' not'`/`' no'`/`' No'` tokens (incl. `3/50` while abstained). |
| **Opus B4 / Neon M1** | `L3-4` calibration: `SO(12)_self` write-only, synthetic margin-0 class, cue≠prompt, missing 2D baseline | **FAIL (`B3`)** | 100% natural text (`k_cue == prompt`) and `ValTuned_2D` added, **but** per-query `s_self` reset zeroes dims `2..11` (`0.000e+00`), ablating ONLY `s_self` yields exact `Δ = +0.0000` (`+0.1792 == +0.1792`), `g_mono ∈ [0.975, 0.998]`, `100%` of `S1` is exact-prefix `entity_grounding`, AND `REPORT.md:16` falsely claims a beat over `1D-Oracle` (`+0.0083, p = 0.7656`, FAIL). |
| **Opus B3 / Neon M3** | `L3-5` sleep gain only at `N=24` eviction cliff; noise-free `v_seq`; tied by `OnlineDedup` | **PARTIAL (`M3`)** | Equal capacity `M_fast=24`, noisy `v_seq` (`σ=0.85`), full sweep `N=0..24`, and `N=0` denoising (`+0.2675`) added, **but** `OnlineDedup(0.72)` sits above `100%` of noisy pairs (`E[cos]=0.5805`, max `0.685`) and merges `0/9` slots; `OnlineDedup(0.45..0.50)` ties/beats `Sleep_C3` on `3/3` seeds at both `N=0` and full sweep. |
| **Opus B5, M3 / Neon M2** | Bag-of-lemmas ≠ propositional faithfulness; garbled prose; ext-PPL ranks outputs above humans | **PARTIAL (`M2`)** | Honest metric renaming (`lemma_f1` vs `signed_ordered_f1`), 4-domain gallery, `Human_Reference` NLL, and `Verbatim_kNN_Recite` ceiling added, **but** `9/16` (`56.3%`) gallery outputs have mid-word BPE subword splices (`aribut`/`ary`, `theumin`/`ofous`, `beacked`/`aion`/`theump`), `31.6%` have double-verb splices, `signed_ord_F1=1.0` still accepts word salad, and `ext_nll` still beats humans on `15/20` seeds (`p=4.22e-3`). |
| **Neon M4** | Six organs write-only or uncoupled during language | **PARTIAL (`M4`)** | `T_hom` is now causally active (`0.159..0.219`) and `N2`/`TEMPORAL`/`WORLD` are honestly scoped to `behavioral_gates.py`, **but** `U_oja`, `psi_disc`, `h_thought_outer`, `a_vocal_prev` remain 100% write-only despite `"causally active"` claims (`PREREGISTRATION_D456.md:16`, `organism.py:24-26`). |
| **New S16 Regression** | Pre-registered gate `G1_behavioral_all3_pass = FAIL` (`17/20`: seeds `45617/45619/45626`) | **FAIL (`M1`)** | Not a physics bug (`g18_vec_err <= 1.26e-15`), but a real `L_∞ > 0.50` norm bug on `S^{127}` inside `living_mind/behavioral_gates.py:258, 285` failing `6/100` random seeds (`100%` of non-abstaining `r_wrong`). |

---

## 4. Live Verification Evidence

### 4.1 Cryptographic Custody, Timestamps, & Corpus Leakage
- **`PREREG_LOCK.json` (`24` files):** **`24/24` exact SHA-256 & byte-size match**, `0` missing, `0` mismatches, `0` files modified after lock (`locked_at_unix = 1796349113.885` = `2026-12-03 18:51:53`). Zero unlocked `.py` files inside `d456_pure_physics_language3_v2/` or `living-mind/` (checked recursively).
- **Transitive binary cache SHA-256 (`7/7` exact match):** `d456_corpus_tokens.npz`, `d456_val_episodes.json`, `d456_test_episodes_SEALED.json`, `d456_org_mkn4.npz`, `d456_ext_fluency_mkn4.npz`, `d456_spectral_manifold.npz`, `d456_epoch0_fixture.npz`.
- **Timeline honesty:** Corpus caches built at `18:03:27` (`-2906s` pre-lock; `d456_test_episodes_SEALED.json` `atime = 18:03:29`, `1.6s` post-write, identical pattern to `val` and `.npz`), MKN-4 built `18:04:49–52`, spectral manifold built `18:38:58`, `GALLERY_DEV_VAL.md` at `18:50:39` (`-74.2s`), `PREREGISTRATION_D456.md` at `18:51:45` (`-8.6s`), `PREREG_LOCK.json` at `18:51:53`, and `results_d456.json` / `REPORT.md` / `SPEECH_GALLERY.md` at `19:10:33` (`+1119.6s`, consistent with `runtime_s = 1059.0s` plus the ~50s `python3 -O` seed-0 verification). `WT103` `data/2` appears only in comments (`0` code accesses).
- **Independent corpus leakage audit:** `val = 307` docs (`120 wt103, 68 ptb, 31 brown, 88 gutenberg`), `test_sealed = 290` docs (`120 wt103, 72 ptb, 35 brown, 63 gutenberg`). **`0` project-internal docs** in `test_sealed` (`1` benign `"referee"` token in a `val` WT-103 sports article). Exact sentence overlap `val vs test = 0`; 8-gram hits `test vs val = 0`; independent live token-array 8-gram scan against `test_sealed`: `train_new_domains` (`255` chunks) = **`0`**, `ext_fluency_ref` (`763` chunks) = **`0`**, `train_wt103` (`733` strided chunks) = **`0`**.
- **Manifold parameter footprint:** `d456_spectral_manifold.npz` = `135.7541 MB` (`35,397,329` continuous model parameters across `U_cent, W_cent, U_syn, W_syn, B_lag2, piv_left, piv_right, log_p1`; `35,516,791` total elements including `shannon_info`, `uni_cnt`, `Q_rebase`, `pivot_ids`, and polarity/clause vectors).

### 4.2 Canonical Spine (`living-mind v0.0.2-dev` @ `76aaa87`) & Purity Checks
- **`ci/check_ast_invariants.py`:** `AST_AND_PURITY_GATE_PASS: 0 violations across living_mind/ (strict function-scoped argmax check)`. Verified function-scoped AST walker permits `argmax` ONLY in `("organism.py", "_run_stateless_recall_comparator")`; no file-wide exemptions remain.
- **`pytest -p no:cacheprovider -v`:** **`6/6` PASSED** under BOTH `python3 -B` (`0.42s`) AND `python3 -O -B` (`0.49s`).
- **`d456_*.py` AST & `PoisonMKN4`:** `0` forbidden ML/NN/scipy/pickle imports, `0` bare `assert`s, `allow_pickle = False`, `0` `/Users/` hardcoded paths across all 7 study scripts. Live `verify_poison_mkn4_zero_access(tok, man)` returned **`True`**.
- **`REPORT.md` & `SPEECH_GALLERY.md` byte parity:** Both match regenerated output from `results_d456.json` **byte-for-byte (`True`)**.

### 4.3 Independent Exact `2^20` DP Statistics Recalculation & Unreported Contrasts
- **Derivation check:** All 11 derived diff/composite columns match underlying arm columns with `max_der_err = 0.000e+00`.
- **Exact `2^20` DP Wilcoxon + Holm–Bonferroni + BH-FDR:** **`0` mismatches** across all 6 primaries and 6 secondaries (`L3-1: +0.1926 [20/0/0] p_holm=1.144e-5`; `L3-2: +0.2500 [20/0/0] p_holm=1.144e-5`; `L3-3: +0.4500 [20/0/0] p_holm=1.144e-5`; `L3-4: +0.0417 [9/1/10] p_holm=1.758e-2`; `L3-5: +0.3428 [20/0/0] p_holm=1.144e-5`; `L3-6: +0.0474 [20/0/0] p_holm=1.144e-5`; `S1: +0.0500 [11/2/7] q_bh=1.660e-2`; `S2: +0.2675`; `S3: +0.0602`; `S4: +0.6662`; `S5: -0.0441 [4/14/2] q_bh=1.254e-3`; `S6: +0.3164`).
- **Critical unreported contrasts directly from `results_d456.json["rows"]`:**
  - `L3-1 signed_ord_f1 (C0 - RecallOnly_ArgmaxKNN)`: **`-0.0260` (`SD=0.0407`, `4/13/3`, `p = 1.062e-02`)** — `C0` loses significantly on the primary metric too.
  - `L3-2 VC (C0 - Softmax_kNN)`: **`+0.0000` (`SD=0.0000`, `0/0/20`, `p = 1.000`)** — exact tie on every seed.
  - `L3-4 (Full - Oracle_1D)` AND `L3-4 (Full - max[Val2D, Val1D, Oracle1D, Always, 0])`: **`+0.0083` (`SD=0.0598`, `4/3/13`, `p = 0.7656`)** — FAILS.
  - `L3-4 (Full - Oracle_2D)`: **`+0.0000` (`SD=0.0662`, `4/5/11`, `p = 1.000`)**.
  - `L3-1 ext_nll (Human_Reference - FactoredSpectral_C0)`: **`+0.2186` (`15/5/0`, `p = 4.221e-03`)** — garbled text still scores lower NLL than humans.

### 4.4 Live Single-Seed Bit-Reproduction (`seed = 45611`, `test_sealed`)
All **5** SHA-256 digests match bit-for-bit (`ALL 5 MATCH: True`):
- Stored `py_hash_seed0`: `caa5e296d01eedc746754001ffc89726cc8054f1c62c8812d1123c5617378341`
- Stored `pyo_hash_seed0`: `caa5e296d01eedc746754001ffc89726cc8054f1c62c8812d1123c5617378341`
- Live `python3 -B run_d456.py --one-seed-hash 45611 test_sealed`: `caa5e296d01eedc746754001ffc89726cc8054f1c62c8812d1123c5617378341`
- Live `python3 -O -B run_d456.py --one-seed-hash 45611 test_sealed`: `caa5e296d01eedc746754001ffc89726cc8054f1c62c8812d1123c5617378341`
- Recomputed `results_d456.json["rows"][0]` (stripped of `gallery`): `caa5e296d01eedc746754001ffc89726cc8054f1c62c8812d1123c5617378341`

### 4.5 Live Diagnosis of `G1_behavioral_all3_pass = FAIL` (`45617`, `45619`, `45626`)
Running `run_all_behavioral_gates(seed)` across all 20 sealed seeds reproduces the exact 3 failures (`45617`, `45619`, `45626`). On all 3 seeds, Gate 1 (`True`), Gate 2 (`True`), and EVERY other Gate 3 check PASS (`g18_vec_err <= 1.26e-15`, `ep_gain = 0.167`, `slp_cos = 0.914–0.923`):
- `seed = 45617`: `r_wrong` fired (`lit=[2]`, `peak=0.1880 > h_bar_rot=0.1791`), yielding `cos=0.7066`, **`L2 = 0.7660`**, **`L_inf = 0.1706 <= 0.50`** (`FAIL`).
- `seed = 45619`: `r_wrong` fired (`lit=[0]`, `peak=0.2552 > h_bar_rot=0.1794`), yielding **`cos=-0.0024`**, **`L2 = 1.4159`**, **`L_inf = 0.3542 <= 0.50`** (`FAIL`).
- `seed = 45626`: `r_wrong` fired (`lit=[4]`, `peak=0.2460 > h_bar_rot=0.1794`), yielding **`cos=3.8e-17`**, **`L2 = 1.4142`**, **`L_inf = 0.3572 <= 0.50`** (`FAIL`).
- **100-seed sweep (`45600..45699`):** `r_wrong` fails to abstain `6/100` times; **`6/6` (100%) fail `L_inf > 0.50`** (`L_inf ∈ [0.171, 0.357]`), whereas **`0/100` fail `L2 > 0.50`** (`L2 ∈ [0.766, 1.420]`).

---

## 5. Detailed Findings (Blockers, Majors, Minors)

### Blockers (`3B`)

#### B1. `L3-2` Still Fails to Establish Coupled `C0` Necessity Over Trivial Stateless/Linear Baselines, and `C0` Recall Still Loses to `RecallOnly_ArgmaxKNN` on Real `L3-1` Language
- **Files & lines:** `d456_probes.py:301-485, 895-913`, `living_mind/organism.py:69-91, 411-448`.
- **Evidence:**
  1. On `L3-2(a)` (Variable Contrast), stateless `Softmax_kNN` matches `C0` **bit-for-bit on all `20/20` seeds** (`0.5698 == 0.5698`, `0/0/20`).
  2. Consequently, 100% of `L3-2`'s `+0.2500` (`SD = 0.0000`) primary win is `0.5 * (1.0 - 0.5)` from `L3-2(b)` Distractor-Pulse Hysteresis, where `Oracle_Recency_kNN` is restricted to a **1-step lag** (`prev_cue_vec = kc_noise`, `organism.py:70-74`) so Turn 2's orthogonal pulse deterministically wipes Turn 1, whereas `C0`'s `a_mem` update (`organism.py:442-448`) is a multi-step leaky linear EMA (`0.65 * a_mem + 0.35 * a_final`).
  3. **Live adversarial proof (`seed 45611`):** A 1-line linear Cue-EMA (`q_ema = unit(q_3 + 0.5 * q_2 + 0.25 * q_1)`) fed into stateless `Softmax_kNN` (zero Stuart–Landau ODEs!) scores **`8/8` (`1.000`)** on `L3-2(b)`, matching `C0`'s full composite identically (**`0.7849 == 0.7849`**).
  4. On real delayed 16-episode natural-text recall (`L3-1`), isolated `RecallOnly_ArgmaxKNN` **beats `FactoredSpectral_C0` statistically significantly on BOTH metrics**: `S5` `lemma_F1` (`0.6371` vs `0.6812`, `Δ = -0.0441`, `4/14/2`, `p = 1.045e-3`) AND the primary `L3-1` metric `signed_ord_f1` (`0.4307` vs `0.4567`, `Δ = -0.0260`, `4/13/3`, `p = 1.062e-2`). Across 48 live episodes (3 seeds), `35/48` (`72.9%`) are byte-identical; on the 13 differing episodes, `C0` abstained 8 times where `ArgmaxKNN` recalled the exact target and co-activated a wrong 2nd episode 3 times (`ordF1` drops `1.0 → 0.197`, `1.0 → 0.235`, `0.500 → 0.222`).
- **Minimal fix / scoping:** Either (a) add an `EMA_Softmax_kNN` comparator to `L3-2` and design a task where nonlinear Stuart–Landau bistability genuinely separates from linear EMA + softmax (and tune `C0` recall so it at least matches `RecallOnly_ArgmaxKNN` on `L3-1`), OR (b) explicitly drop the "beats all capable stateless/linear baselines" necessity claim and scope `L3-2` to demonstrating unified single-mechanism recall (combining variable-contrast multi-page synthesis + multi-turn persistence in one coupled `C0` ODE without separate heuristics).

#### B2. `L3-3` & `G9` ("Multi-Form Natural-Text `$Z_2$` Polarity"): `640D` Hyperplanes Are Compiled In-Sample Lookup Tables of the Exact Evaluator Word List, Failing `0/8` on Unseen Negations, While Mouth Emits 100% `' not'`/`' no'`
- **Files & lines:** `d456_atlas.py:71-85, 397-455, 486-512`, `d456_evaluators.py:80-88, 112-145`, `d456_voice.py:78-80, 125-155, 414, 488-495`, `d456_probes.py:74-80, 537-572`.
- **Evidence:**
  1. `OFFLINE_NEG_STRINGS` (`33` BPE tokens) matches `_EVAL_NEGATION_WORDS` word-for-word, and `OFFLINE_CORR_PREV` (`4` tokens) / `OFFLINE_CORR_CURR` (`3` tokens) match `_NOT_ONLY_RE` / `_NOT_JUST_RE` and `OPUS_ADVERSARIAL_POL_PROBES`. Fitting damped-Newton logistic hyperplanes with `pos_weight = 800..1000`, `reg = 0.5` in **`640D`** yields:
     - `w_pol > pol_thresh`: `35/50,257` tokens (`33/33` exact seeds + ONLY 2 non-seeds: `'nothing'`, `' scarcely'`).
     - `w_corr_prev > 0`: `4/50,257` tokens (the exact 4 seeds, `0` non-seeds).
     - `w_corr_curr > 0`: `3/50,257` tokens (the exact 3 seeds, `0` non-seeds).
  2. **Live random-control proof:** Fitting `_fit_convex_hyperplane(x_j, rand_33, reg=0.5, pos_weight=800.0)` to **33 completely random frequent tokens** (`rank 50..5000`) in the exact same `640D` matrix achieves **`33/33` hits and `2/50,224` false positives** — literally indistinguishable from `w_pol`! Every token tested in `G9` and `OPUS_ADVERSARIAL_POL_PROBES` was an in-sample `y = 1` training label (whereas the study's own `10→7` held-out probe in `d456_spectral_manifold_meta.json` ranked `" without"` at `#1,346`, `" nor"` at `#971`, and `" no"` at `#109`).
  3. **Live unseen-negation probe:** Fails **`8/8` (`0%`)** on unseen natural negations/correlatives (`"barely"`, `"rarely"`, `"unable"`, `"impossible"`, `"lacked"`, `"zero"`, `"failed"`, and correlative `"not simply"`).
  4. **Live Mouth audit (`50` negated items across 5 subtypes):** **`100%` (`41/41`)** of emitted negation tokens are `' not'` (`22`) or `' no'`/`' No'` (`19`) — `0` instances of `never`, `n't`, `cannot`, `without`, `nothing`, `neither` — yielding garbled insertions (`"ordered by the no doctor, row"`, `"the no Winston"`, `"strongly not to be the defended of Society"`), AND **`3/50` hits scored `1.0` while ABSTAINED** via the memoryless stock phrase `"were not know that"`. Meanwhile `No_Z2` is forced to `0.495` by explicitly masking `is_pol_op_mask` out of `open_class_mask` (`d456_voice.py:80`).
- **Minimal fix:** Either (a) evaluate `G9` and `L3-3` strictly on **held-out unseen negation forms** never included in the offline seed set (using a low-rank/strongly regularized axis that provably fails the random-token control) and score Mouth on polarity *plus* non-abstaining factual retention, OR (b) explicitly re-scope `L3-3`/`G9` as a **frozen closed-set English negation-operator projection (`33` seeds + `4+3` correlative seeds)** rather than emergent multi-form natural-text `$Z_2$` polarity, and fix abstention scoring.

#### B3. `L3-4` & `S1` ("`Full_C0_Thought_Self`"): `SO(12)_self` Contributes Exact `0.0000` (10/12 Dims Are `0.000e+00`), `THOUGHT` `g_mono` Is Inert, AND `REPORT.md:16` Mislabels the Primary Contrast as Beating `1D-Oracle`
- **Files & lines:** `d456_probes.py:618-669, 955-959`, `living_mind/thought_n2.py:149-191`, `living_mind/organism.py:499-506`, `run_d456.py:215`, `REPORT.md:16`.
- **Evidence (live across all `20` confirmatory seeds = `240` queries):**
  1. `d456_probes.py:620-621` resets `state.s_self` to `e_0 = [1, 0, ..., 0]` before every single query. Because `q_self` is block-diagonal 2×2 Cayley (`thought_n2.py:171-176`), **dimensions `2..11` of `SO(12)_self` (encoding `phase_coherence`, `monologue_consensus`, `T_hom`, `q_clause`) are identically `0.000e+00`** on all `240/240` queries, and `s_self[0]` equals the 1-line scalar `(1 - (d/2)^2)/(1 + (d/2)^2)` to **`2.220e-16`**.
  2. `g_mono` (5-step `THOUGHT` rollout) sits in **`[0.9750, 0.9976]`** across all `240` queries (effectively constant `1.0`).
  3. **Live isolated ablation of `SO(12)_self` alone** (removing ONLY `g_self`, keeping `g_peak * g_margin * g_ground * g_mono`): **`+0.1792` vs `+0.1792` (`Δ = +0.0000` across all 20 seeds!)**. Thus **`S1` (`+0.0500`, `p = 0.0166`) is 100% misattributed to `SO(12)_self`**: the entire gain comes from `entity_grounding` (`mean = 0.869`, `== 1.000` on `86.3%` of ID queries because ID prompts are the exact 4-word prefix of `s0`, vs `mean = 0.136` on `same_article_unstored`), which was withheld from `NoSelf` and `ValTuned_2D`! A 1-line stateless rule `(eg >= 0.60 and peak >= 0.36 and margin >= 0.08)` scores **`+0.1750`** (within 1 query of `Full`).
  4. **Direct factual error in `REPORT.md:16` & `run_d456.py:215`:** Both label `L3-4` as `"Full_C0_Thought_Self vs Best Val/1D-Oracle Ctrl: +0.0417 (9/1/10, p_holm=1.758e-02) PASS"`. In code (`d456_probes.py:955-958`) and `PREREGISTRATION_D456.md:33`, `Oracle_1D` is **NOT** in the control `max(...)`. When `Oracle_1D` IS included, `Full - max(Val2D, Val1D, Oracle1D, Always, 0)` collapses to **`+0.0083` (`4/3/13`, `p = 0.7656`, FAIL)**, and `Full - Oracle_2D = +0.0000` (`4/5/11`, `p = 1.000`).
- **Minimal fix:** Fix `run_d456.py:215` / `REPORT.md:16` to match `PREREGISTRATION_D456.md:33` accurately; include a matched stateless `ValTuned_3D(peak, margin, entity_grounding)` comparator and an isolated `NoSelf` ablation (removing ONLY `s_self`); stop resetting `s_self` before every turn and test a genuine multi-turn epistemic calibration task where persistent `SO(12)_self` state actually contributes nonzero utility (or remove `SO(12)_self` attribution).

---

### Majors (`5M`)

#### M1. Pre-Registered Integrity Gate `G1_behavioral_all3_pass = FAIL` (`17/20`: Seeds `45617`, `45619`, `45626`) Caused by an `L_∞` Norm Bug on `S^{127}` in `living_mind/behavioral_gates.py:258, 285` *(Blocks `v0.1.0`)*
- **Files & lines:** `living_mind/behavioral_gates.py:257-258, 285`, `PREREGISTRATION_D456.md:46`, `REPORT.md:45`.
- **Evidence:** On `S^{127}`, two strictly orthogonal unit vectors have `L2 = sqrt(2) ≈ 1.414` (`cos = 0`) but expected `L_∞ ≈ 0.35`. Because `r_wrong` runs on `org_rot` right after `r_rot` (which lowers `h_bar_hom` to `0.179`), random rotated vectors exceed `h_bar_hom` on `6/100` seeds (`45600..45699`, including `45617`, `45619`, `45626`). Whenever `r_wrong` fires (`6/6`), `np.max(np.abs(...)) > 0.50` fails (`0.171..0.357`), even on strictly orthogonal vectors (`45619: cos=-0.0024, L2=1.416`; `45626: cos=3.8e-17, L2=1.414`), whereas `L2 > 0.50` passes `100/100` (`min L2 = 0.766`). The underlying `$O(128)` physics is completely exact (`g18_vec_err <= 1.26e-15`), **but** failing a pre-registered integrity gate due to a live bug in `living_mind/behavioral_gates.py` must be fixed before `living-mind v0.1.0` and before a clean confirmatory pass.
- **Minimal fix:** Replace `np.max(np.abs(...))` at `behavioral_gates.py:258` with `float(np.linalg.norm((q_haar @ r_orig["v_topic"]) - r_wrong["v_topic"]))` (or `1.0 - cos`), run `r_wrong` on a fresh clone of `org_rot` (matching `d456_probes.py:871`), and add a 20-seed regression check in `tests/test_unified_spine.py`.

#### M2. `L3-1` Prose Quality Remains Severely Degraded: `56.3%` (`9/16`) Gallery Outputs Have Mid-Word BPE Subword Splices, `31.6%` Have Double-Verb Splices, and `ext_nll` Still Beats Human Text (`15/20` Seeds)
- **Files & lines:** `d456_voice.py:80, 200-207`, `d456_evaluators.py:175-183, 240-246`, `SPEECH_GALLERY.md:9-103`, `REPORT.md:32-33`.
- **Evidence:**
  1. Because `open_class_mask` stores individual BPE subword tokens into `v_seq`, the voice inserts closed-class words directly inside split English words on **`9/16` (`56.3%`)** of `FactoredSpectral_C0` gallery outputs: `"aribut of his Thompson,ary"`, `"for leg, and theumin ofous world"`, `"sing,apore ... highink of soft wasdr"`, `"Phil to be aharm of his York ... who wereonic"`, `"wh of his saddle, stall to beacked by aion of's, and at theump"`, `"whit her tooe"`, `"mya"`.
  2. Structural error rates remain very high: **`dbl_verb = 0.3156`** (up to `0.625` on individual seeds), **`dangling = 0.1812`**, and even outputs scoring **`signed_ord_F1 = 1.000`** are blatantly ungrammatical (`"Cynfarwy was a Christian and the 7th in his about whom were century by little known."`, `"By this time, the walk of rain was a reached for Mrs."`).
  3. `G11` reports `markup_leak = 0.0000` only because `has_markup_artifact_leak` ignores broken unspaced BPE subword splices.
  4. `ext_nll` STILL scores garbled outputs significantly better (lower) than `Human_Reference` on **`15/20` seeds** (`6.204` vs `6.423`, `p = 4.221e-03`), driven by low-NLL memoryless abstentions (`4.42` vs human `6.61`) and repetitive closed-class filler (`"and at the"`, `"of his"`, `"to be a"`).
- **Minimal fix:** Group multi-subword BPE words into atomic word-level concept slots (or penalize unspaced continuation subwords unless immediately following their true prefix subword), add a subword-splice detector to `G11`, and add an independent grammaticality benchmark (e.g., CoLA / syntactic acceptability or blind human rubric) rather than relying on MKN-4 NLL.

#### M3. `L3-5` Equal-Capacity Sleep vs `OnlineDedup(0.72)`: Threshold Mismatch Forces `0` Online Merges Inside `L3-5`; Threshold-Matched `OnlineDedup(0.45..0.50)` Ties or Beats `Sleep_C3` on `3/3` Probed Seeds
- **Files & lines:** `d456_probes.py:72, 683-748`, `living_mind/behavioral_gates.py:219`, `living_mind/archive_dock.py:237-289`.
- **Evidence:** At `σ = 0.85`, same-episode noisy pairs have theoretical cosine `1/(1 + 0.85^2) = 0.5805` (observed `0.467..0.685` across seeds `45611..45613`), while unrelated chatter cosines in `L3-5` sit at `mean = 0.024`, `p99 = 0.34`, `max = 0.477`. Fixing `OnlineDedup` at `0.72` guarantees **0/9 merges (`active_n0 = 12/12` on `3/3` seeds)**, collapsing it to `StayAwake` (`0.2663` vs `0.2600` at `N=0`). Live threshold sweep on seeds `45611 / 45612 / 45613` (`sweep_mean` / `N=0` / `N=24`):
  - `Sleep_C3 (clique 0.36/0.42)`: `0.3809` / `0.3333` / `0.2476`
  - `OnlineDedup(0.72)`: `0.1345` / `0.1190` / `0.0842` (`0` merges)
  - `OnlineDedup(0.50)`: `0.3809` (tie) / **`0.3524` (beats)** / `0.2476` (tie)
  - `OnlineDedup(0.45)`: `0.3809` (tie) / `0.3333` (tie) / `0.2476` (tie)
  - *(Fair note: `val_dev` same-article distinct sentences reach `cos = 0.683`, explaining why `0.72` prevents clean-corpus false merges — but `L3-5` contains NO such hard same-article distractors!)*
- **Minimal fix:** Add same-article distinct-sentence distractors (`cos ≈ 0.55–0.65`) to `L3-5` (and Gate 3e in `behavioral_gates.py`) and compare `Sleep_C3` against an **oracle-threshold-swept `OnlineDedup`** so complete-linkage clique cohesion is actually tested against false-merge resistance.

#### M4. Four State Fields Claimed `"Causally Active in Every Language Loop"` Remain 100% Write-Only (`U_oja`, `psi_disc`, `h_thought_outer`, `a_vocal_prev`)
- **Files & lines:** `PREREGISTRATION_D456.md:16`, `living_mind/organism.py:24-26, 532, 593`, `living_mind/learning.py:91-96`, `living_mind/thought_n2.py:134, 144`.
- **Evidence:** Live AST/reference audit of all 33 `UnifiedOrganismState` fields across `living_mind/` (excluding `state.py`/`observatory.py`/`behavioral_gates.py`) and `d456_voice.py`/`d456_probes.py`:
  - `U_oja`, `psi_disc`, `h_thought_outer`, and `a_vocal_prev` are written on every step and **never read by any recall, gating, or speech calculation** (`outer_continuity` at `thought_n2.py:134` is returned in a dict and unused).
  - *(Credit: `T_hom` IS now genuinely causally coupled into `C0` gain and varies `0.1594..0.2187` during `L3-1`, and `n2_so3`/`temp_onset_trace`/`world_state` are honestly scoped to `behavioral_gates.py`.)*
- **Minimal fix:** Either causally wire `U_oja`, `psi_disc`, `h_thought_outer`, and `a_vocal_prev` with ablation receipts, or accurately move them out of the `"causally active in every language loop"` list in `organism.py:24-26` and `PREREGISTRATION_D456.md:16`.

#### M5. `S3` Cross-Epoch Procrustes Re-Basing Prevents Topic-Key Amnesia (`cos = 0.6681`), But Lexical Decoding F1 Still Collapses `90.3%` (`0.0617` vs `0.6371` In-Epoch)
- **Files & lines:** `d456_probes.py:782-822`, `d456_voice.py:406-408, 453-454`, `REPORT.md:26, 38`.
- **Evidence:** While `S3` cleanly fixes `d455`'s tautological `G8` (`cos = 0.6681` vs `-0.0561`, `F1 = 0.0617` vs `0.0015`, `20/0/0`), live inspection of all 6 `Rebased_Q` episodes on `seed 45611` shows `5/6` score `F1 = 0.000..0.087`: even when recall succeeds cleanly (`ep[0]: lit=[0], k_cos=0.658, vseq_cos=0.656`), generated output degrades to `"The Adams River is a way of his career and were released on this is the city..."` (`F1 = 0.000`). Cubing drifted token cosines (`0.65^3 = 0.275`) under `-22*(1 - cap_align)` suppresses rare open-class tokens below generic vocabulary priors.
- **Minimal fix:** Scope `S3` / `G8` honestly as **cross-epoch topic-key alignment (`cos = 0.668`) with partial lexical recovery (`F1 = 0.062`, `-90.3%` vs same-epoch)**, and for `d457` test milder cross-epoch cap exponent/temperature or anchor-reweighted Procrustes over rare content tokens.

---

### Minors (`6m`)
1. **`m1` (Stale `living-mind` version/docs & docstrings):** `living-mind/pyproject.toml:7` still specifies `version = "0.0.1.dev0"` (vs `__init__.py:12` `"0.0.2-dev"`), `living-mind/README.md:1,3,31` still cites `v0.0.1-dev` and `d455`, and `living_mind/organism.py:7,311` docstrings still say `"sigmoidal drive"` / `"gamma_mem = 0.72"` while the code uses linear `mu = eff_gain*(h_raw - h_bar)` and `cfg.c0_gamma_mem = 0.76`.
2. **`m2` (Manual per-query resets of `a_mem`, `h_bar_hom`, `s_self`):** `d456_probes.py:245-246, 618-621, 721-722, 807-810, 847-860, 873-874, 883-886` manually overwrite continuous state tensors before every query, contradicting `state.py:73` (`"NEVER reset per tick!"`) and bypassing persistent `h_bar_hom` / `s_self` dynamics.
3. **`m3` (Minor parameter-count exclusion & `living_mind_rs/` status):** `d456_spectral_manifold.npz` contains `35,516,791` total elements (`+119,462` / `+0.34%` over the reported `35,397,329` continuous model params, due to `shannon_info`, `uni_cnt`, `Q_rebase`, `pivot_ids`, and polarity/clause vectors); `living_mind_rs/` (`9` `.rs` files) still has `0` `LMBODY01` references (now honestly disclosed in `state.py:228-229`).
4. **`m4` (`L3-2` Type-I internal-state multiplier penalty):** `d456_probes.py:389-390` multiplies Type-I `lemma_prec` by `0.25` whenever `lit_indices != [0]`, blending an internal-state indicator into a metric reported as generated precision.
5. **`m5` (`L3-2` keys remain synthetically Gram–Schmidt orthogonalized):** `d456_probes.py:329-355, 448-454` constructs synthetic exact cosines (`0.84, 0.50, 0.48, 0.47, 0.000`) rather than measuring natural-text key contrasts.
6. **`m6` (`GALLERY_DEV_VAL.md` header/empty section & `WT103_TOKENS_ZIP` default path):** `GALLERY_DEV_VAL.md:3,55` keeps the `"first two confirmatory seeds"` boilerplate and prints an empty `## Seed 45602 (val_dev)` heading; `d456_corpus.py:56-58` defaults `WT103_TOKENS_ZIP` via `parents[7]/wayfaring/...` (env-overridable, zero `/Users/` PII).

---

## 6. Milestone & Release Gate Call

### 6.1 `LANGUAGE-3` Milestone Call: **HOLD for a Superseding `d457` (Retain `d456` as an Upgraded Engineering + Partial-Physics Receipt)**
`d456` should **NOT** be credited with `LANGUAGE-3` (even with scoping) while **3 primary contrasts have Blockers** (`L3-2` tied `100%` by a 1-line linear Cue-EMA + `Softmax_kNN` while `C0` loses to `ArgmaxKNN` on `L3-1`; `L3-3`/`G9` relying on `640D` in-sample word-list compilation indistinguishable from a 33-random-token control + `100%` `' not'`/`' no'` Mouth injection; `L3-4`/`S1` attributing exact `0.0000` `SO(12)_self` contribution + mislabeling `1D-Oracle` in `REPORT.md`), **`G1` is FAIL**, and **`56.3%` of gallery outputs contain broken mid-word BPE subword splices** (`31.6%` double-verb splices).

- **Earned & lockable from `d456` right now:**
  1. Clean cryptographic custody (`24/24` SHA-256, `7/7` cache SHA-256), `0.00%` 8-gram-disjoint 4-domain external public corpus, exact `2^20` DP stats (`0` mismatches), bit-exact `python3 == python3 -O` reproduction, `PoisonMKN4 = True`, and compact `35.4M`-param (`135.8 MB`) factored spectral manifold disclosure.
  2. Exact radial `$O(128) \times O(192)` equivariance across live `W_ep`, `h_raw`, `n_lit >= 2`, and `60/60` (`52/52` non-abstaining) natural-prompt Gate 18 parity (`<= 4.44e-16`), plus bit-exact `LMBODY01` R3 reboot (`0.0` diff, `100%` text parity).
  3. Selective held-out online radial-`O(D)` Centered EP generalization on unseen sentences (`L3-6: +0.0474, 20/0/0`), Wave-26 Theorem 2 coarse 4-bin clause-phase ordering (`L3-1: +0.1926, 20/0/0`), decoupled vocal-tract loop suppression (`S4: rep4 0.6662 → 0.0000`), actual generated 2-page multi-fact synthesis (`S6: min_cov = 0.3164`), and cross-epoch Procrustes topic-key alignment (`cos = 0.6681` vs `-0.0561`).
- **Required for `d457` to earn `LANGUAGE-3`:** Resolve `B1–B3` and `M1–M5` (especially atomic word-level BPE handling to eliminate subword shredding and cut `dbl_verb`, non-circular held-out polarity or explicit closed-set scoping, honest `L3-4` reporting + matched 3D/EMA baselines, hard same-article distractors + swept `OnlineDedup` in `L3-5`, and `12/12` gates passing).

### 6.2 `living-mind v0.1.0` Release Gate Call: **HOLD Until 4 Surgical Spine Fixes Land**
`living-mind v0.0.2-dev` (`76aaa87`) is architecturally close to `v0.1.0` (radial `$O(D)` EP, strict function-scoped AST CI, bit-exact `LMBODY01` ABI, and `TV-01` are all solid), **but is NOT ready to tag `v0.1.0` as-is** (and fails its own `0B/0M` gate in `__init__.py:4-5` / `README.md:3`). Before tagging `v0.1.0` (once Wave 26 merges), land and verify these 4 concrete fixes:
1. **Fix `living_mind/behavioral_gates.py:258, 285` (`M1`):** Switch `g18_wrong_err` from `L_∞` (`np.max(np.abs(...))`) to `L2` (`np.linalg.norm(...) > 0.50`) on a fresh clone of `org_rot`, and add a 20-seed behavioral-gate sweep in `tests/test_unified_spine.py` verifying `20/20` pass.
2. **Fix `living_mind/behavioral_gates.py:144-166, 217-220` (`B1`/`M3` spine gates):** Include hard moderate-cosine distractors (`cos ≈ 0.55–0.65`) and threshold-swept `OnlineDedup` in Gate 3e so Gate 3e genuinely tests complete-linkage clique resistance; either strengthen Gate 1b against multi-step Cue-EMA or explicitly scope Gate 1b to 1-step recency.
3. **Audit & accurately document organ coupling (`M4`/`B3`):** Remove write-only fields (`U_oja`, `psi_disc`, `h_thought_outer`, `a_vocal_prev`) from `"causally active in every language loop"` claims in `organism.py:24-26` (or wire them causally with unit-test ablation receipts), and verify non-trivial multi-turn `SO(12)_self` coupling across planes `(0..11)` in `tests/test_unified_spine.py`.
4. **Sync release metadata (`m1`):** Update `pyproject.toml:7` (`0.0.1.dev0` → `0.1.0`), `README.md` (`v0.0.1-dev` / `d455` → `v0.1.0` / `d457`), and stale docstrings in `organism.py:7, 311`.
