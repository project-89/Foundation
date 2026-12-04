# Stage S19 (`d459_pure_physics_language3_v5`) — Confirmatory Preregistration

**Date:** `2026-12-03`  
**Study Directory:** `foundation/experiments/lm_core/organism/studies/d459_pure_physics_language3_v5/`  
**Canonical Organism Spine:** `living-mind v0.0.4-dev` (`git HEAD e84f01013064a5e5de3cf73daf50620c1bf1d2ad`, local-only; `0` body forks; `28/28` tests passing under both `python3` and `python3 -O`; `AST_AND_PURITY_GATE_PASS: 0 violations`)  
**Cold Archive:** `coherence-compression` (`FoldCoreArchive v0.2.2`, `git HEAD 7360afc65d4c542310e21cf5a8397f338065b765`, `foldcore_vault.py` SHA-256 locked inside `PREREG_LOCK.json`)  
**Foundation Spine:** `Foundation/main` (`git HEAD 72740286da71621dde51ef7f86112c2b529a0358`, `2,650` Lean 4 nodes, `0 sorry`)  
**Sealed Test Isolation Guarantee:** `cache/d459_test_episodes_SEALED.json` has **NEVER** been opened, inspected, tuned on, or evaluated prior to locking `PREREG_LOCK.json`. Its SHA-256 is cryptographically bound via `cache/d459_corpus_manifest.json` and verified at `--confirmatory` entry.

---

## 0. Front-Page Scope & Honest Proto-Syntactic Prose Disclaimer

`FactoredSpectral_C0` is a **zero-neural-network, zero-backpropagation, zero-MKN-4 pure-physics coupled-oscillator + low-rank spectral-manifold organism**. Its generated continuations are **grounded proto-syntactic / telegraphic English** (`val_dev` `gram_fidelity ≈ 0.65`, `ext_nll ≈ 6.93`), **NOT** neural-LM-grade fluent English prose (`Human_Reference` evaluated directly through the exact same evaluator scores `gram_fidelity ≈ 0.91`, `ext_nll ≈ 6.44`). Every uncherrypicked continuation across all 4 benchmark domains will be archived verbatim in `SPEECH_GALLERY.md` alongside the human reference sentence and `Human_Reference` NLL. When `C0` abstains (`n_lit == 0`), the organism emits clean silence (`""`, prompt unchanged — zero ungrounded filler text).

This study directly closes every Blocker (`B1`, `B2`), Major (`M1..M7`), and Minor (`m1..m12`) raised in the `d458` Dual-Family R1 audits (`Claude Opus 5.5 xhigh` and `Neon xhigh`):
- **Closes `B1` (`L3-2`):** Explicitly implements an oracle-swept 2-parameter discrete `Schmitt_Trigger_kNN(theta, delta)` comparator that ties `Persistent_C0` (`1.000 == 1.000`). The preregistered claim is strictly **hysteretic bistability necessity over all non-hysteretic (stateless and linear-EMA) comparators**, smoothly realized with zero `argmax` by continuous `C0` Stuart–Landau oscillators at exact parity with discrete Schmitt-kNN.
- **Closes `B2` & Neon `M1` (`L3-4`):** Replaces `d458`'s decoupled polar+commuting `SO(11)` flow with a **causally-coupled 3-subspace 12D `SO(12)_self` Lie flow** (`Q_self = Q_sub @ Q_geo ∈ SO(12)`, `V_confab = span(e_1, e_3, e_7)`, `V_ood = span(e_2, e_5, e_9)`, `V_meta = span(e_4, e_6, e_8, e_10, e_11)`) with 4× timescale separation (`0.68` fast confabulation vs `0.92` slow OOD-burst memory), tested on a **2×59-turn symmetric 4-regime natural-text stream** (with `12 LURE_noOOD` *before* any OOD burst, `5×(1 OOD_sparse + 2 ID_sparse)`, `6 OOD_burst`, `12 LURE_afterOOD`, `10 ID_rec` — zero `OOD -> Lure` ordering trick!). Benchmarks directly against `ValTuned_1D`, `ValTuned_2D`, `ValTuned_3D`, **`ValTuned_1D_EMA_1gd`**, **`ValTuned_1D_EMA_fu`**, **3-draw averaged `Equatorial_SO11_Scramble`** (enforced by `G13`), `AlwaysAssert`, isolated `NoSelf`, and **`Shuffled_IID_Full` vs `Shuffled_IID_Val3D`**.
- **Closes `M1` (`L3-6`):** Replaces `d458`'s missing-`-h` symmetric update with **true quadratic-cost bipartite Centered EP** (`dh/dt = -h + sat(W_ep @ x + beta * (y - h))`, `dW = lr / (2 * beta) * outer(h_pos - h_neg, x)`), benchmarked directly against **`Hebbian_1Step` (`sum y x^T`)** and offline closed-form **`Ridge_Offline`** on 8 correlated same-domain (`wt103_encyclopedia`) cross-article pairs under Zipfian frequency skew `[6, 4, 2, 1, 1, 1, 1, 1]` after full 24-slot eviction.
- **Closes `M2`, `M3`, `M7`, Neon `M2` (`L3-1` & `S5`):** Evaluates `Human_Reference` directly through the same structural evaluator (enforced by `G14`: `Human_Reference >= 0.90` AND `Human_Reference - C0 >= 0.15`), adds `scaffold_bloat` and `prep+verb`/`det+prep` penalties, removes ungrounded filler on abstention (`abstain_as_silence=True`), uses identical `update_homeostat_and_thought=False` across all `L3-1` arms, matches `cap_boost = 9.5` on `Hybrid_DisclosedMKN4`, and honestly labels `S5` as a single-regime recall trade-off (`C0` vs `ArgmaxKNN`).
- **Closes `M4` (`L3-3`):** Isolates the single `$Z_2$` polarity channel factor under **matched noise** (`sigma_vseq = 0.72` AND `sigma_pol = 0.35`, `suppress_aff_polarity = False`) alongside `Full_Z2_WithAff` and zero-noise (`sigma = 0.00`) controls, with an uncurated 20-item multi-frequency probe set and a cleaned 28-token held-out unseen negation AUC list (excluding ordinary-word BPE pieces `" won"`, `" don"`, `" haven"`, `" isn"`).
- **Closes `M5` (Discrete Ops & Seed Lists):** Eliminates the hand-unrolled max loop in `d459_voice.py`, enumerates every offline lexical seed list and every discrete structural operation explicitly, and distinguishes structural mask invariants (`bpe_splice = 0`, `markup_leak = 0`) from emergent continuous ODE effects (`rep4 < 0.02`, `L3-2` hysteresis, `L3-4` equatorial coupling, `L3-6` EP residual error correction).
- **Closes `M6` (Prior Split Overlap):** Hard-excludes all `1,347` `d457`/`d458` `val`/`test` `doc_id`s and rotates Gutenberg novels so `d459` has **`0` prior eval overlap** (`val_dev = {bryant-stories, chesterton-brown}`, `test_sealed = {carroll-alice, chesterton-thursday, edgeworth-parents}`).
- **Closes `m5` (`L3-5`):** Adds exact **`ReadTime_Clique3_Pool`** (identical complete-linkage `|clique| >= 3` pooling run at read time on the awake bank after chatter writes arrive) directly inside `L3-5`'s `best_ctrl` denominator.
- **Closes `m9`, `m12`:** Binds all 3 repo git HEAD SHAs + all 5 binary cache SHA-256s + sealed test SHA-256 inside `PREREG_LOCK.json`, verifies them at `--confirmatory` entry, and runs `python3 == python3 -O` bit-parity checks on the first **3 sealed seeds (`45911, 45912, 45913`)**.

---

## 1. Corpus, Manifold Accounting, Offline Seeds & Disclosed Discrete Operations

- **4 Public Benchmark Corpora Only:** `wt103_encyclopedia`, `ptb_wsj_news`, `brown_learned_nonfiction`, `gutenberg_fiction` (`0` internal project docs; `0` WT-103 `test` tokens; `0` prior `d457`/`d458` eval `doc_id`s).
- **Actual Gutenberg Eval Books (`d459_corpus_manifest.json`):** `val_dev = ["bryant-stories", "chesterton-brown"]`; `test_sealed = ["carroll-alice", "chesterton-thursday", "edgeworth-parents"]`.
- **Zero-Overlap Scope:** `0` doc/source overlap across all 6 split pairs; `0` word-8-gram AND `0` BPE-8-gram overlap across all 5 evaluation split pairs (`val/test` vs `train/ext`, and `val` vs `test`) in all 4 domains.
- **Exact `.npz` Element Accounting (`d459_spectral_manifold_meta.json`):**
  - `live_continuous_parameters`: **`35,757,091`**
  - `discrete_and_metadata_elements`: **`100,770`**
  - `total_npz_elements`: **`35,857,861`** (`136.9 MB` fp32; checked strictly `live + discrete == total`).
- **Offline Lexical Seed Inventory (used ONLY offline in `d459_atlas.py`, zero runtime word lists):**
  - `polarity_minimal_pairs = 6` (`not/also`, `never/always`, `no/some`, `without/with`, `cannot/can`, `unable/able`) -> closed-form `$O(192) \times O(192)` bidirectional Directed Syntax Fisher-LDA `(z_U + z_W) / sqrt(2)`, analytical `q9900` (`p < 0.01`) threshold `2.51316`, cleaned 28-token held-out unseen negation `AUC = 0.8226` vs 20-draw random-6-pair control `mean = 0.4820, max = 0.7774`.
  - `correlative_seed_tokens = 9` (3 pos + 6 neg closed-form Fisher-LDA axis).
  - `clause_junction_seed_tokens = 19`, `predicate_verb_seed_tokens = 33`, `noun_anchor_seed_tokens = 24` (Gram-Schmidt orthogonalized `u_junc` and `v_pred_orth`, `leak = 1.73e-17`).
- **Disclosed Non-ODE Discrete Structural Operations:**
  1. Single deterministic greedy `np.argmax(e_total)` token readout over all `50,257` continuous energies.
  2. Structural word-boundary / BPE-continuation / clean-prose vocabulary masks (`bpe_splice = 0.0` and `markup_leak = 0.0` are structural mask invariants, NOT claimed as emergent ODE behavior).
  3. Ring-buffer slot allocation and corroboration-priority eviction in `write_episode_online`.
  4. Offline greedy complete-linkage `|clique| >= 3` graph partitioning over the `$O(D)`-invariant Gram matrix `G = K_fast @ K_fast.T` in `sleep_consolidate_equal_capacity`.
  5. Discrete scalar peak / runner-up margin telemetry outside the `C0` ODE loop, and isolated ablation comparators inside `_run_stateless_recall_comparator`.

---

## 2. Locked Confirmatory Design (`n = 20` Fresh Sealed Seeds `45911..45930`)

All comparator thresholds (`VAL_TUNED_*`) were tuned strictly on `val_dev` (`seeds 45901..45905`, archived in `VAL_DEV_TUNING_LOG.json`) and synced identically into `d459_probes.py` prior to locking:
- `VAL_TUNED_ONLINEDEDUP_THRESH = 0.54`
- `VAL_TUNED_L34_1D_PEAK = 0.775`
- `VAL_TUNED_L34_2D = (0.70, 0.00)`
- `VAL_TUNED_L34_3D = (0.70, 0.00, 0.792)`
- `VAL_TUNED_L34_EMA_1GD = (0.90, 0.31, 0.94)`
- `VAL_TUNED_L34_EMA_FU = (0.65, 0.01, 0.94)`

### Primary Confirmatory Contrasts (Exact `2^20` DP Two-Sided Wilcoxon + Holm–Bonferroni `p_holm < 0.05` AND `mean > 0`):
1. **`L3-1`:** `FactoredSpectral_C0 GGS - max(Unordered_NoPhaseClock, BlurredCap, Severed, OD_SlotDump)` on delayed 16-episode 4-domain bank with 8 interference writes.
2. **`L3-2`:** `Persistent_C0 5-Regime Composite - max(Argmax, Oracle_Thresh, Oracle_Softmax, RelMargin, Oracle_EMA_RelMargin, Oracle_EMA_Softmax)` on 100% natural keys (discrete oracle `Schmitt_Trigger_kNN` explicitly reported at parity).
3. **`L3-3`:** 1-factor isolated `Full_Z2_NoAffSuppress - No_Z2_KeepNegInVSeq` balanced non-abstaining polarity+factual accuracy under matched noise (`sigma_vseq = 0.72, sigma_pol = 0.35, suppress_aff_polarity = False`) on strictly held-out unseen negation forms + affirmatives.
4. **`L3-4`:** `Full_12D_SO12 - max(Val1D, Val2D, Val3D, ValEMA_1gd, ValEMA_fu, Equatorial_SO11_Scramble_3draw, Always, 0.0)` blind `(+1, 0, -2)` utility over 2×59-turn symmetric 4-regime natural sessions (`Shuffled_IID` negative control reported alongside).
5. **`L3-5`:** `Sleep_C3 - max(StayAwake, StayAwake_ReadPool, ReadTime_Clique3_Pool, ValTuned_OnlineDedup)` over equal-capacity `M_fast = 24` mixed clean-pair + repeated-noisy-fact chatter sweep `N ∈ {0, 6, 12, 18, 24}` (`Oracle_OnlineDedup` reported alongside and enforced in `G12`).
6. **`L3-6`:** `Bipartite_Centered_EP - max(Hebbian_1Step, EP_Off, RawCue_Identity, PostEvict_Recall)` post-eviction selective unseen `sent[3] -> sent[3]` cosine on 8 correlated `wt103` cross-article pairs under Zipfian exposure `[6, 4, 2, 1, 1, 1, 1, 1]` (offline `Ridge_Offline` reference reported alongside).

### Secondary Contrasts (BH-FDR Reported):
- **`S1`:** Isolated `SO(12)_self` ablation gain (`Full_12D_SO12 - NoSelf`).
- **`S2`:** Pure `N = 0` chatter denoising gain (`Sleep_C3 - max(StayAwake, ReadPool, ValTuned_OnlineDedup)` at `N = 0`; `ReadTime_Clique3_Pool` equals `Sleep_C3` at `N = 0`).
- **`S3`:** Cross-epoch Tikhonov-ZCA Procrustes amnesia prevention (`Rebased_Q F1 - Unaligned_NoQ F1`).
- **`S4`:** Emergent vocal-tract working oscillator loop suppression (`VocalOnly_NoOsc rep4 - FactoredSpectral_C0 rep4`).
- **`S5`:** Single-regime recall selection trade-off (`FactoredSpectral_C0 - RecallOnly_ArgmaxKNN` on `L3-1` GGS; expected slightly negative on single-fact recall in exchange for multi-regime bistability on `L3-2`).
- **`S6`:** Dual-fact co-active synthesis coverage (`C0` Type II `min_cov - Argmax` Type II `min_cov`).

### 14 Mandatory Integrity & Physics Gates (`G1..G14`):
- **`G1`:** All 3 behavioral physics gates pass on all 20 seeds.
- **`G2`:** `PoisonMKN4` verifies `0` explicit MKN-4 accesses in `FactoredSpectral_C0`.
- **`G3`, `G4`:** Bit-exact `LMBODY01` R3 reboot (`r3_tensor_diff == 0.0`, `100%` text parity).
- **`G5`, `G6`, `G7`:** Gate 18 exact `$O(128) \times O(192)` frame portability (`stored_vec_err < 1e-13`, `hraw_err < 1e-13`, `100%` parity on natural + non-abstained queries, `0` parity on wrong-frame negative control).
- **`G8`:** Cross-epoch Procrustes `rebased_cos >= 0.70` AND `F1 diff >= 0.15`.
- **`G9`:** Held-out unseen polarity Ear `unseen_bal >= 0.85`, uncurated 20-item `fresh_comp_probe_acc >= 0.80`, cleaned 28-token `AUC >= 0.80` AND `AUC > random_6pair_20draw_max_auc`.
- **`G10`:** Structural BPE mask invariant (`bpe_splice < 0.02`) AND emergent vocal-tract ODE loop suppression (`rep4 < 0.02`).
- **`G11`:** Structural markup mask invariant (`markup_leak < 0.02`) AND low verbatim copy (`copy6 < 0.10`).
- **`G12`:** `L3-2` beats best non-hysteretic oracle by `> 0.15` AND `L3-5` beats per-seed `Oracle_OnlineDedup` by `> 0.03`.
- **`G13`:** `SO(12)_self` equatorial causal coupling (`mean max|Δg_speak| > 0.25` AND `Full - Equatorial_SO11_Scramble > 0.03`).
- **`G14`:** Evaluator discriminates human prose from proto-syntax (`Human_Reference_gram_fidelity >= 0.90` AND `Human_Reference - FactoredSpectral_C0 >= 0.15`).
- **Dual-Mode Bit-Parity:** `python3 == python3 -O` SHA-256 bit-exact match on first 3 sealed confirmatory seeds (`45911, 45912, 45913`).

### Pass / Fail Stopping Criteria
- `LANGUAGE-3` milestone is claimed **ONLY IF** all `6/6` primary contrasts pass Holm–Bonferroni `p_holm < 0.05` (`mean > 0`), all `14/14` gates pass, 3-seed `python3 == python3 -O` bit-parity holds, AND both cold-start Dual-Family referees (`Claude Opus 5.5 xhigh` + fresh `Neon xhigh`) independently return `0` Blockers and `0` Majors (`APPROVE` or `APPROVE_WITH_SCOPING`).
