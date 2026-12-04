# Adversarial Scientific Referee Report (Neon xhigh, Fresh Cold-Start Live-Probing): Stage S15 (`d455_broad_corpus_language3_organism`) & Unified Spine `living-mind` (`v0.0.1-dev`)

## Verdict: **REVISE** (`4B / 5M / 6m`) — **HOLD `LANGUAGE-3` Promotion & `living-mind v0.1.0` Tag**

Stage S15 (`d455`) and `living-mind v0.0.1-dev` represent a genuine engineering leap over the rejected `d454` study: custody, lock verification, exact `2^20` DP statistics, `python3 == python3 -O` bit-parity, zero-`MKN-4` 50,257-token scoring (`PoisonMKN4` verified), and `living-mind` CI/pytest all pass cleanly, and several `d454` defects (unbounded cold-archive sleep capacity, `polarity_override`, runtime `neg_seed_ids`/`q_seed_ids` candidate injection, arm-label calibration scoring, disguised vocal-tract ODE argmax, and self-scored MKN-4 perplexity) are genuinely removed.

However, live probing exposes **4 Blockers and 5 Majors** that disqualify both `LANGUAGE-3` promotion and the `living-mind v0.1.0` tag (whose own `README.md:3` requires `0B/0M`). Most critically:
1. Both pre-registered gate failures (`G5` and `G6`) stem from a **real `$O(D)`-equivariance bug inside `living_mind/learning.py:34`** (coordinate-wise `np.tanh(drive)`), which also breaks `W_ep` training equivariance (`frob_err = 3.44e-3`) and exposes `tests/test_unified_spine.py` `TV-01` as a false pass. Replacing it in-memory with radial `tanh(||drive||)/||drive|| * drive` immediately restores all 4 failing seeds to `<= 2.79e-16` and `3/3` natural-prompt parity.
2. `L3-3` ("Natural-Text `$Z_2$` Polarity") silently drops **81.0% (`166/205`)** of clean negated `test_sealed` sentences, fails on **96.0% (`121/126`)** of non-`"not"` natural negations, and concentrates `pol_joint_all ** 6` into a 1-token impulse on literal `' not'` (`1.000` vs `<= 0.022`).
3. `L3-2` has a false code-vs-comment claim in `L3-2(b)` (`d455_probes.py:243` claims `"evaluated on ACTUAL GENERATED CONTINUATION"` while never generating a token), conflates `C0` recall with vocal-tract refractory traces in `stateless_argmax_override`, and **loses to isolated `Argmax_kNN` recall on `L3-1`** (`46/50` byte-identical paragraphs; `Argmax_kNN` beats `Full_C0` on F1 `0.5667` vs `0.5373` and precision `0.8343` vs `0.7754`).
4. `d455_multidomain_corpus.py` hashes file paths rather than content across mirrored `/out/` build snapshots, leaking **38.9% (`68/175`)** of `dialogue_narrative` `test_sealed` sentences into `train_combined` and **25.1% (`44/175`)** into `ext_fluency_ref`, while 60% of `dialogue_narrative` test docs are 3D Blender garage-renovation notes (`reno_twin_pilot`).

No repository files were created or modified during this audit (all probes executed via `python3 -I -B` stdin).

---

## 1. Custody, Data-Leakage, Statistics, Determinism & Spine CI Receipts

| Audit Check | Live Result |
|---|---|
| `PREREG_LOCK.json` (`27` files) | **PASS** — `27/27` SHA-256 matched, `0` missing, `0` mismatches, `0` files modified after lock (`PREREG_LOCK.json` mtime `16:51:08`, `results_d455.json` mtime `17:15:27`, delta `+1458.6s` matching `runtime_s = 1444.8s`). |
| `7` cached binary/episode artifacts vs locked meta JSONs | **PASS** — `7/7` SHA-256 matched (`d455_corpus_tokens.npz`, `d455_val_episodes.json`, `d455_test_episodes_SEALED.json`, `d455_ext_fluency_mkn4.npz`, `d455_org_mkn4.npz`, `d455_multidomain_atlas_v1.npz`, `d455_signed_syntax_256.npz`), all built `1819s–3433s` before lock. |
| `wt103_test_data2_touched` & `external_wt103_cache_used` | **PASS** — Both `False`; grep confirms `data/2` and the 3 unused legacy path constants (`d455_multidomain_corpus.py:51-62`) are never referenced. `run_d455_dev_workbench.py` & `GALLERY_DEV_V0.md` never reference `test_sealed`. |
| Corpus split disjointness (`overlap_counts` vs content 12-grams) | **FAIL (B4)** — Manifest `doc_id` overlaps are `0/6`, and `wt103` (`8/1197 = 0.67%`), `ptb` (`7/521 = 1.3%`), `code_math` (`1/167 = 0.6%`) are clean. However, un-deduplicated `/out/` mirrors cause **`68/175` (38.9%)** `dialogue_narrative` `test_sealed` sentences to hit 12-grams in `train_combined` and **`44/175` (25.1%)** in `ext_fluency_ref`, plus `16` exact `val_dev`/`test_sealed` sentence overlaps and `19/206` (9.2%) in `science`. |
| Independent `2^20` DP Wilcoxon + Holm + BH-FDR (`results_d455.json["rows"]`) | **PASS** — `0` mismatches across all `6` primaries (re-derived from underlying arm columns, `max_der_err = 0.0`), all `6` secondaries, and all `63` arm means in `REPORT.md`. |
| `SPEECH_GALLERY.md` verbatim parity | **PASS** — Exact byte match against `results_d455.json["rows"][:2]["gallery"]` (though omits `dialogue_narrative` & `code_math`; see `M2`). |
| Live reproduction of seed `45511` (`python3` & `python3 -O`) | **PASS** — All 5 SHA-256 digests (`results py_hash`, `results pyo_hash`, live `python3`, live `python3 -O`, `rows[0]` stripped of gallery) equal `e6827209e8171011497fc8a810856b666a100b8f6bd9d78e30d12dc56a5b4072`. |
| `living-mind` CI AST & pytest (`python3` and `python3 -O`) | **PASS** — `ci/check_ast_invariants.py`: `0` violations; `pytest`: `6/6` passed under both `python3` (`0.36s`) and `python3 -O` (`0.37s`). `0` forbidden imports / bare `assert`s / `allow_pickle` in `d455_*.py`. |
| `PurePhysics_0NGram` `0`-MKN4 verification (`PoisonMKN4`) | **PASS** — Passing a `PoisonMKN4` trap raising on any attribute access succeeds cleanly with zero accesses; all `50,257` tokens compete continuously (`d455_voice.py:290-425`). |

---

## 2. Blockers (`4B`)

### B1. Coordinate-Wise `np.tanh` in `living_mind/learning.py:34` Violates `$O(D)` Equivariance — Exact Root Cause of BOTH Failed Gates (`G5` & `G6`) and `TV-01` False Pass
- **Location:** `living_mind/learning.py:34` (`dh = -h + np.tanh(drive)`), called by `ep_predict_association` (`learning.py:104-108`) inside `organism.py:225-228` (`q_eff = unit_vec(0.85 * q + 0.15 * ep_pred)`) and by `step_centered_ep_and_oja` (`learning.py:75-76`). Directly contradicts `learning.py:6`, `config.py:11`, and `tests/test_unified_spine.py:94`.
- **Mathematical root cause:** Element-wise `tanh` is axis-aligned: `tanh(Q v) != Q tanh(v)` for generic `Q ∈ O(128)`.
- **Live receipts:**
  - `ep_predict_association` `$O(128)` equivariance error on seed `45512`: `max_abs_err = 3.322e-3`, `L2_err = 9.542e-3`.
  - `step_centered_ep_and_oja` training itself breaks `$O(128)` equivariance on `W_ep`: `max_abs_err = 3.387e-4`, `frob_err = 3.439e-3` (`||W_ep||_F = 0.1996`, **1.7% relative error**; meanwhile `U_oja` polar retraction is exact `5.274e-16`).
  - Because `d455_probes.py:551` runs `run_ep_learning=True` before `Gate 18`, EVERY Gate 18 recall suffers `h_raw_err ≈ 4.0e-5 .. 2.55e-4`.
  - **Why `G5` failed on exactly 3/20 seeds (`45512: 5.331e-5`, `45516: 5.495e-5`, `45528: 6.259e-5`):** On 17/20 seeds (and in `tests/test_unified_spine.py:105-108` `TV-01`), stored-key recall lights only 1 page (`n_lit = 1`), so one-hot weights `[1, 0, 0]` hide the `1e-4` `h_raw` drift (`stored_err ~ 2e-16`). On the 3 seeds where 2 pages co-activate (`n_lit = 2`), the `h_raw` error perturbs continuous weights (`seed 45512 ep[2]: [0, 0.15608, 0.84392]` vs `[0, 0.15635, 0.84365]`, `w_err = 2.676e-4`; `seed 45516 ep[1]: w_err = 2.261e-4`; `seed 45528 ep[1]: w_err = 3.369e-4`), breaking `G5` (`< 1e-13`) by 8–9 orders of magnitude.
  - **Why `G6` failed (`59/60`, seed `45515` `ep[2]` `ptb`):** Natural-prompt `peak_coherence` sits right on the `C0` ignition threshold (`0.308982` in Frame A vs `0.308747` in Frame B, delta `2.35e-4`), flipping Frame A to `n_lit = 1` (`"Offices were set up to jose, the san, the franc."`) vs Frame B to `n_lit = 0` abstention (`"Offices were set up to be the most important for the city."`).
- **Live fix verification (in-memory monkey-patch only, zero repo edits):** Replacing coordinate-wise `np.tanh(drive)` with radial `$O(D)`-equivariant `(np.tanh(||drive||) / ||drive||) * drive` simultaneously fixes ALL 4 failing seeds:
  - `45512`: `max_stored_vec_err = 2.220e-16`, `max_h_raw_err = 3.331e-16`, `nat_parity = 3/3`
  - `45515`: `max_stored_vec_err = 1.388e-16`, `max_h_raw_err = 3.331e-16`, `nat_parity = 3/3`
  - `45516`: `max_stored_vec_err = 2.793e-16`, `max_h_raw_err = 3.331e-16`, `nat_parity = 3/3`
  - `45528`: `max_stored_vec_err = 2.220e-16`, `max_h_raw_err = 2.220e-16`, `nat_parity = 3/3`
- **Also required in `tests/test_unified_spine.py`:** `TV-01` must assert `$O(D)` equivariance directly on `W_ep`, `ep_predict_association`, and `h_raw` (not just 1-hot `v_topic`).

### B2. `L3-3` & `G9` ("Natural-Text `$Z_2$` Polarity") Drop 81% of Negated Sentences, Fail on 96% of Non-`"not"` Negations, and Collapse to a Single-Token `" not"` Spike
- **Location:** `d455_multidomain_atlas.py:453-455` (`not_id = tok.encode(" not")[-1]; e_pol_in = w_cent[not_id]; e_pol_out = u_cent[not_id]`), `d455_voice.py:177-182, 402-407`, `d455_probes.py:65-76, 295-309`.
- **Live receipts:**
  - Across all `50,257` tokens, `pol_joint_all ** 6` (`d455_voice.py:402`) is a single-token delta spike: `tid=407 (' not') = 1.00000`, followed by `#2 ' does' = 0.02166` (non-negation, 46× smaller), `#3 ' cannot' = 0.01409` (71× smaller), `#4 ' must' = 0.00819` (non-negation), `#7 ' never' = 0.00364` (275× smaller). Thus `e_pol` adds `+8.5` exclusively to `' not'`.
  - Live Ear (`polarity_scalar < 0`) accuracy across ALL `205` clean negated `test_sealed` sentences by negation type:
    - Standalone `"not"`: **`75/79` (94.9%)** (triggers `pol_joint_all[407] == 1.0` -> `0.85 * 1.0 > 0.42`)
    - `"never"`: **`0/13` (0.0%)**
    - `"no"`: **`0/42` (0.0%)**
    - `"n't"` contractions (`didn't`, `don't`, `isn't`, etc.): **`2/49` (4.1%)**
    - `"cannot" / "none" / "nothing" / "without" / "neither" / "nor"`: **`3/22` (13.6%)**
    - **All non-`"not"` natural negations combined: `5/126` (4.0%)!**
  - `_make_pre_negation_prompt` (`d455_probes.py:65-76, 296-298`) **silently discards `166/205` (81.0%)** of clean negated `test_sealed` sentences, keeping ONLY the `39` sentences containing standalone `"not"` at word positions `2..8` and slicing the prompt immediately before `"not"` — and `G9` (`L3_3_ear_neg_acc = 1.000`) is evaluated exclusively on that pre-filtered literal-`"not"` subset!
  - Because `shannon_info[407] = 6.1258 >= 5.8`, `' not'` is ALREADY inside `open_class_mask` (`d455_voice.py:111`), so `' not'` enters `v_seq` (explaining `No_Z2`'s `48.3%` baseline AND causing double-negation artifacts in `Full_Z2`, e.g., seed `45511` `neg[3]`: `"not a mass of the directed by the coefficient is not in the existing"`).

### B3. `L3-2` Misrepresents Vector-Container Overlap as Generated Synthesis (`d455_probes.py:243`), Conflates `C0` Recall with Vocal-Tract Refractory Traces, and Loses to Isolated `Argmax_kNN` Recall on `L3-1`
- **Location:** `d455_probes.py:242-280`, `organism.py:298-303, 360-363, 437-443`.
- **Three linked live receipts:**
  1. **False code-vs-comment claim in `L3-2(b)` (`d455_probes.py:243` vs `268-280`):** Line 243 claims `Two-Page Co-Active Multi-Fact Synthesis ... -> evaluated on ACTUAL GENERATED CONTINUATION!`. In fact, lines `268-280` **never call `generate_continuation`**; they pass synthetic `k_joint = unit(k_A + k_B)` to `tick_recall_persistent_c0` and measure vector overlap of `ea["v_seq"]` and `eb["v_seq"]` against `rec["v_seq_combined"]` (which simply concatenates `v_seq` of all `lit_indices` up to 24 slots, so `n_lit = 2` beats 1-hot `n_lit = 1` by container definition). When we actually generated continuations from natural prompts on seed `45511`, `min(cov_A, cov_B)` collapsed to `[0.000, 0.071, 0.000, 0.000]` (mean **`0.018`**, vs reported `L3_2_dual_cov_c0 = 0.549`).
  2. **Conflated `stateless_argmax_override` in `G2` & `S4`:** Setting `stateless_argmax_override=True` (`organism.py:437-443`) does NOT only swap `C0` memory recall to `Argmax_kNN` — it ALSO zeroes `q_clause`, `r_ref_vec`, `r_bi_vec`, `a_vocal_prev`, and skips `c_slot` consumption and `psi_wire` advance, guaranteeing degenerate 4-gram loops (`rep4 = 0.437`).
  3. **Isolated `Argmax_kNN` recall beats `Full_C0` on `L3-1` (`5` seeds `45511..45515`, `50` episodes):** Keeping vocal-tract traces intact while swapping ONLY `C0` memory recall to `Argmax_kNN` yields **`46/50` (92%) byte-identical paragraphs** and **beats `Full_C0`** on both continuation F1 (**`0.5667` vs `0.5373`**, `+0.0294`) and precision (**`0.8343` vs `0.7754`**, `+0.0589`) with fewer abstentions (`2/50` vs `3/50`). On `seed 45511 ep[7]`, `C0` co-activation (`n_lit = 2`) dragged in an unrelated episode (`ep[6]`), dropping F1 and precision to `0.000`.
- **Earned subset:** Persistent `a_mem` genuinely carries cross-turn hysteresis on exact-tie cues (`L3-2(a)`: `0.95` vs `0.50` stateless argmax; misses on 4/20 seeds occur when `cos(k_A, k_B) ≈ 0.49` lifts both modes symmetrically to `w = [0.52, 0.48]`), and continuous vocal-tract refractory/slot traces genuinely prevent 4-gram loops (`rep4: 0.0005` vs `0.4371`). These two mechanisms must be decoupled and `L3-2(b)` evaluated on actual generated continuations.

### B4. Cross-Split Duplicate-Snapshot Leakage & Domain Mislabeling in `d455_multidomain_corpus.py`
- **Location:** `d455_multidomain_corpus.py:448-479, 620`.
- **Exact mechanism:** `doc_key` hashes the relative file path (`str(p.relative_to(WAYFARING_ROOT))`) instead of document content, while recursively globbing `00_core` including build-mirror directories (`reno_twin_pilot/out/v4_dev/...` and `out/blender/.../_models_backup_r6pre/...`) alongside source copies (`twin/...`, `data/...`).
- **Live receipts:**
  - **`dialogue_narrative` `test_sealed` (`20` docs, `175` sents):**
    - **`10/20` docs (`68/175 = 38.9%` of sentences)** share exact 12-grams with `train_combined`.
    - **`8/20` docs (`44/175 = 25.1%` of sentences)** share exact 12-grams with `ext_fluency_ref` (invalidating the "100% disjoint external fluency" claim on this domain).
    - `8/20` test docs sit inside `/out/` build mirrors, and **`12/20` (60%)** are `reno_twin_pilot` 3D Blender garage-renovation notes (`"Banding fixed by area-weighted normals; web GLB merged by material, 512 px textures, 0 degenerate triangles"`, `"Truss gang plates float in mid-air..."`), NOT dialogue or narrative.
  - **`science` `test_sealed` (`21` docs, `206` sents):** `6/21` docs are internal referee/review transcripts (`docs/referee_transcripts/...`, `FABLE52_REVIEW_MODULE22_...`) despite line 452 aiming to exclude audits; `12/21` docs (`19/206 = 9.2%` sents) hit 12-grams in `train_combined`.
  - **`val_dev` vs `test_sealed`:** `16` exact overlapping sentences (`3` in `science` R1/R2 review docs, `13` in `dialogue_narrative` `NOTES.md` mirrors).
  - By contrast, `wt103`, `ptb`, and `code_math` are genuinely clean (`<= 1.3%` boilerplate/template overlap).

---

## 3. Majors (`5M`)

### M1. `L3-4` ("`Full_C0_SelfMonologue`"): `SO(12)_self` Is 100% Write-Only, Trivial 2-Number Raw Dot-Product Rule Matches 237/240 Decisions, and Cue/Prompt Mismatch
- **Location:** `living_mind/thought_n2.py:136-166`, `d455_probes.py:356-438`.
- **Live receipts:**
  - `state.s_self` is rotated at `thought_n2.py:155` and **NEVER read anywhere** in `living_mind/` or `d455_*.py` (except `observatory.py:72` printing its norm).
  - `monologue_consensus` sits in `0.656..0.818` across ALL ID, AMB, and OOD queries, making `g_mono = sigmoid(8*(mono - 0.30)) >= 0.945` everywhere (effectively constant).
  - Across all `20` confirmatory seeds (`240` queries), a **trivial stateless 2-number raw dot-product rule** (`raw_max_cos >= 0.36 and raw_margin >= 0.14` directly on `K_fast @ cue`, zero `C0` oscillators, zero thought rollout, zero `SO(12)_self`) agrees on **`237/240` (98.75%)** of decisions and scores **`+0.1667` vs `Full`'s `+0.1708`** (`Δ = +0.0042`, 1 query out of 240).
  - `ambiguous_collision` (`d455_probes.py:368`) is a synthetic exact-tie sum `unit(k_i + k_j)` (`mean_cos_amb = 0.7364 > mean_cos_id = 0.7058`, exact `margin = 0.0000`), which guarantees ANY 1-number `MaxCosine` threshold (even `Oracle_BestTheta`) fails while omitting the matched 2-number `(peak, margin)` comparator.
  - **Cue/prompt mismatch (`d455_probes.py:356,361,399,414`):** `g_speak` is computed from a 7-word cue (`words[:3] + words[-4:]`), whereas `speak_utility` is evaluated by generating from a DIFFERENT 4-word `prompt` (`words[:4]`), causing 16/80 ID queries to score `-1.0` even when `q_txt` matched strongly.

### M2. `L3-1` Bag-of-Words Lemma Overlap Mislabelled as "Propositional Factual Precision / Factually Faithful", Pervasive Ungrammaticality, and Gallery Domain Omission
- **Location:** `REPORT.md:14`, `d455_evaluators.py:7, 139-160`, `d455_probes.py:170`, `SPEECH_GALLERY.md`.
- **Receipts:**
  - `REPORT.md:14` claims `PurePhysics_0NGram` is *"factually faithful"* with *"occasional phrase-ordering stiffness"*. In reality, `cont_prec` and `cont_f1` measure **unordered content-lemma set intersection**, rewarding word salad and **direct truth inversions** with `1.000`:
    - `SPEECH_GALLERY.md:82-84` (seed `45512`, `ptb`): SRC `"The company's turnaround is far from complete many crucial tests are just beginning."` -> GEN `"The company's turnaround is just a complete, the beginning of many crucial to tests, and the far, are in the company '), are"` — **inverts `"far from complete"` into `"just a complete"`**, yet scores **`cont_prec = 1.0, cont_F1 = 1.0, dblV = False`**!
    - Live seed `45511 ep[8]` (`code_math`): SRC `"Right multiplication by a unit quaternion is an isometry of the real inner product."` -> GEN `"Right multiplication by a real- to an inner- to unit, the product of a qu."` -> **`cont_prec = 1.0, cont_F1 = 0.800`**!
    - Live seed `45511 ep[5]` (`science`): GEN `"No lake, no Lean/): the kernel- to run the heavy, and the rig is no git- to the rig is the no."` -> **`cont_prec = 1.0, cont_F1 = 0.667`**!
  - `SPEECH_GALLERY.md` only captures `idx_e < 5` (`d455_probes.py:170`), which prints `2 wt103, 2 ptb, 1 science` and **completely omits `dialogue_narrative` and `code_math`** (the two domains with the worst formatting/artifact noise).

### M3. `L3-5` Equal-Capacity Sleep Gain Is 100% Eviction-Protection + Deduplication — Zero Denoising F1 Gain Over Equal-Capacity `StayAwake` or `OnlineDedup`
- **Location:** `d455_probes.py:449-498`, `living_mind/organism.py:149-158`, `living_mind/archive_dock.py:213-322`.
- **Live mechanism decomposition (`3` seeds `45511..45513`, exact `M_fast = 24`):**
  - `chatter = 0`: `Sleep F1 = 0.4719 (cos = 0.972)` vs **`StayAwake F1 = 0.4859 (cos = 0.972)`** vs `OnlineDedup F1 = 0.4719 (cos = 0.972)`
  - `chatter = 12`: `Sleep F1 = 0.4719 (cos = 0.964)` vs **`StayAwake F1 = 0.4859 (cos = 0.972)`** vs `OnlineDedup F1 = 0.4719 (cos = 0.964)`
  - `chatter = 24`: `Sleep F1 = 0.4719 (cos = 0.965)` vs **`StayAwake F1 = 0.0000 (cos = 0.251)`** vs **`OnlineDedup F1 = 0.4719 (cos = 0.965)`**
- **Diagnosis:** Equal capacity (`M_fast = 24`) genuinely cures `d454` B1. However, **denoising contributes zero net F1 gain** (at `chatter = 0, 12`, `StayAwake` slightly beats `Sleep` because `C0` averages the 4 co-active noisy slots at recall!). At `chatter = 24`, `Sleep`'s entire `+0.4414` win comes from `StayAwake` running with `corroborate_on_write=False` (leaving all 12 copies at `corrob = 1.0`, so 24 LRU evictions wipe 100% of them), whereas `Sleep` sets `corrob = 4.0` -> `prot = 400 >> 100` (`organism.py:155`), making merged slots immortal. An equal-capacity `OnlineDedup` comparator (merging at `cos >= 0.68` on write, zero sleep cycle) matches `Sleep` identically (`0.4719`).

### M4. Six Organs in `UnifiedLivingMindOrganism` Are Write-Only or Uncoupled During Language
- **Live causal-wiring audit of all 32 `UnifiedOrganismState` fields across `living_mind/*.py`, `d455_voice.py`, and `d455_probes.py`:**
  - **Write-only / zero causal effect on recall or speech:** `s_self`, `h_thought_outer`, `U_oja`, `psi_disc`, and `T_hom` (feeds only write-only `s_self`).
  - **Never invoked during any `d455` language episode (exercised only in `behavioral_gates.py` / unit tests):** `n2_so3`, `temp_onset_trace`, `world_state`.
  - Consequently, `"simultaneous cross-organ non-interference"` (`G1` / `PREREGISTRATION_D455.md:13`) holds largely because those organs are decoupled/write-only during language rather than causally co-evolving with the linguistic loop.

### M5. Gate `G8` (`fast_gram_invariance_err`) Is Algebraically Tautological, and `L3-6` Centered EP Only Evaluates Same-Pair Memorization
- **Location:** `living_mind/organism.py:505-514`, `d455_probes.py:508-538`.
- **Receipts:**
  - `G8` checks `||(K Q^T)(Q K^T) - K K^T||_max < 1e-13`, which holds identically for *any* orthogonal matrix `Q` (repeating `d454` M2's Noether-norm tautology) and does NOT test whether `Epoch 0` stored episodes survive querying under `Epoch 1` embeddings (live check across 40 `test_sealed` episodes shows genuine cross-epoch key alignment `mean cos(k_ep0, k_ep1) = 0.7305`, min `0.4852`, max `0.8558` — a real result, but very different from `0.0` Gram error!).
  - `L3-6` (`+0.1054`) evaluates `ep_predict_association` strictly on the exact 6 `(e0, e1)` transitions just trained 4× (`seed 45511`: `+0.1071` on the 6 trained pairs vs `+0.0013` on 4 held-out pairs). That is valid as online episodic pair memorization, NOT cross-episode generalization, and `W_ep` itself breaks `$O(128)` equivariance (`B1`).

---

## 4. Minors (`6m`)

- **m1 (`"0 MB n-gram table"` vs `761.9 MB` dense factor & per-pivot operator caches):** `PurePhysics_0NGram` truly uses zero MKN-4 tables, but loads `d455_multidomain_atlas_v1.npz` (`436.7 MB`, including `1,024` per-pivot `128×128` trigram matrices) + `d455_signed_syntax_256.npz` (`325.2 MB`, including `512` per-pivot `256×256` trigram matrices) = `761.9 MB` (`3.6×` larger than `d455_org_mkn4.npz` at `211.8 MB`). Disclose actual model footprint alongside `0` MKN-4.
- **m2 (`living_mind_rs/` does not yet implement `LMBODY01` ABI):** `living_mind/state.py:225` claims `LMBODY01` is `"Shared between Python f64 reference spine and living_mind_rs/ Rust mirror"`, yet `0/8` `.rs` files in `living_mind_rs/src/` mention or implement `LMBODY01` (`README.md:18` states this more accurately as future readiness).
- **m3 (Manual per-query resets of `a_mem` and `h_bar_hom`):** `d455_probes.py:156-157, 266-267, 397-398, 412-413, 485-486, 561-598` explicitly reset `a_mem[:] = c0_resting_floor` and `h_bar_hom[0] = hom_h_bar_init` before every single-turn query, contradicting `state.py:73` (`"NEVER reset per tick!"`) and bypassing the continuous `C4` homeostat across queries.
- **m4 (Dead legacy path constants & hardcoded host paths in study scripts):** `d455_multidomain_corpus.py:51-62` declares unused `CC_ATLAS_WT103_NPZ`, `WT103_TRIGRAM_UW_NPZ`, `WT103_TOK_COUNTS_NPY`; `run_d455.py:39`, `d455_voice.py:33`, `d455_probes.py:24` hardcode `/Users/parzival/...` (note: `living_mind/` itself has 0 hardcoded host paths).
- **m5 (Markup/punctuation leaks & `double_verb_splice` miss):** `d455_voice.py:121` leaves `)`, `:`, `/`, `-`, `'` in `valid_prose_mask`, yielding broken tokens (`'), are`, `Lean/):`, `1/`, `qu.`, `two-cl`); `d455_evaluators.py:181` resets verb counts on `,`/`:`, missing `"are in the company '), are"`.
- **m6 (`G7` wrong-frame accidental parity `4/60` & `gate18_nat_abstains = 8/60`):** On 4 seeds (`45514, 45518, 45521, 45530`), wrong-frame control matched Frame A (`1/3`) because Frame A also abstained on that prompt. Report Gate 18 natural-prompt parity conditioned on non-abstaining recalls as well as overall.

---

## 5. Summary Audit Matrix (Primaries, Gates, & Prior `d454` Blockers)

| Item | Reported | Live Audit Verdict | Key Finding |
|---|---:|---|---|
| `L3-1` (`Pure0NGram` F1 vs MaxCtrl) | `+0.5028` (`p_holm=5.7e-6`) | **PARTIAL / RESCOPE (`B3, B4, M2`)** | Real `0`-MKN4 lexical grounding (`PoisonMKN4` pass), but `Argmax_kNN` recall beats `Full_C0` (`0.567` vs `0.537`), lemma F1 ≠ propositional faithfulness, `dialogue_narrative` has 38.9% leakage. |
| `L3-2` (`C0` Persistent vs `ArgmaxSwap`) | `+0.4550` (`p_holm=5.7e-6`) | **FAIL AS STATED (`B3`)** | `L3-2(a)` hysteresis (`0.95` vs `0.50`) is real; `L3-2(b)` never generates text (comment false; live natural `min_cov = 0.018`); `G2`/`S4` conflate `C0` recall with vocal-tract refractory traces. |
| `L3-3` (Natural `$Z_2$` Polarity vs `NoZ2`) | `+0.0958` (`p_holm=6.1e-5`) | **FAIL (`B2`)** | Drops 81.0% of negated sentences; fails 96.0% (`121/126`) of non-`"not"` negations; `pol**6` is a 1-token `' not'` spike (`1.0` vs `<=0.022`). |
| `L3-4` (Blind Utility `C0Self` vs BestCtrl) | `+0.0875` (`p_holm=1.5e-3`) | **PARTIAL / MAJOR (`M1`)** | Blind utility & 1-feature `Oracle_MaxCos` fix `d454` B3, but `s_self` is write-only, trivial 2-number `(cos, margin)` matches 237/240 (`+0.1667` vs `+0.1708`), and cue != prompt. |
| `L3-5` (Equal-Cap Sleep vs StayAwake) | `+0.4414` (`p_holm=5.7e-6`) | **PARTIAL / MAJOR (`M3`)** | Equal `M_fast=24` fixes `d454` B1, but 100% of gain is LRU eviction cliff vs `corrob=4` protection; zero denoising F1 gain (`chatter=0,12`), tied identically by `OnlineDedup`. |
| `L3-6` (Online Centered EP + Re-Base) | `+0.1054` (`p_holm=5.7e-6`) | **PARTIAL (`B1, M5`)** | Real same-pair memorization & real cross-epoch alignment (`cos=0.7305`), but `W_ep` breaks `$O(128)` equivariance (`frob_err=3.44e-3`) and `G8` is tautological. |
| `G1..G4, G7, G10..G12` | PASS | **PASS (with caveats)** | `G3/G4` R3 bit-exact & `G10/G11` loop/copy suppression are solid; `G2`/`G12` caveat (`B3`); `G1` caveat (`M4`); `G7` caveat (`m6`). |
| `G5` (`gate18_stored_vec_err < 1e-13`) | **FAIL (`6.26e-5`)** | **DIAGNOSED (`B1`)** | Caused 100% by coordinate-wise `np.tanh` in `living_mind/learning.py:34` (fixed to `<=2.79e-16` with radial `tanh`). |
| `G6` (`gate18_nat_parity == 3/3`) | **FAIL (`59/60`)** | **DIAGNOSED (`B1`)** | Same root cause (`learning.py:34` flipped `peak_coherence` `0.30898` vs `0.30875` on seed `45515 ep[2]`; fixed to `3/3` with radial `tanh`). |
| `G8` (`rebase_gram_err < 1e-13`) | PASS (`0.0`) | **TAUTOLOGICAL (`M5`)** | Checks `||Q^T Q - I||`, not cross-epoch recall. |
| `G9` (`ear_polarity_acc >= 90%`) | PASS (`99.6%`) | **INVALIDATED (`B2`)** | Evaluated only on the 19% literal-`"not"` subset (`4.0%` on non-`"not"` negations). |
| Prior `d454` `B1` (Sleep capacity) | Claimed closed | **CLOSED (caveat `M3`)** | Equal `M_fast=24` genuinely enforced; re-scope mechanism as dedup/corroboration retention, add `OnlineDedup`. |
| Prior `d454` `B2` (Tautological `$Z_2$`) | Claimed closed | **NOT CLOSED (`B2`)** | `polarity_override` & `neg_seed_ids` gone, but literal-`"not"` filter + `pol**6` delta spike persists. |
| Prior `d454` `B3` (Arm-label calibration) | Claimed closed | **PARTIALLY CLOSED (`M1`)** | Arm-label bug & 1-feature `MaxCosine` fixed; still needs 2-feature `(cos, margin)` comparator & real `s_self` coupling. |
| Prior `d454` `B4` (Argmax vocal tract / lint) | Claimed closed | **PARTIALLY CLOSED (`B3`)** | Honest `np.argmax` disclosure & real hysteresis/refractory traces; `C0` recall still loses to `Argmax_kNN` on `L3-1`. |

---

## 6. Recommended Ledger Wording & Revision Conditions

### Recommended Ledger Entry
> **Stage S15 (`d455_broad_corpus_language3_organism`) & `living-mind v0.0.1-dev`: `REVISE` (`4B / 5M / 6m`) — `LANGUAGE-3` Promotion and `v0.1.0` Release Tag HELD.**
> - **Earned (verified live):** (1) Clean cryptographic custody (`27/27` SHA-256), exact `2^20` DP Wilcoxon/Holm/BH arithmetic (`0` mismatches), bit-exact `python3 == python3 -O` reproduction (`seed 45511`), clean `living-mind` CI AST/pytest (`6/6`), and bit-exact zero-sidecar `LMBODY01` R3 state reboot (`0.0` tensor diff, `100%` text parity). (2) Genuine **`0`-MKN4 continuous `50,257`-token lexical grounding** (`PurePhysics_0NGram`, verified zero `MKN-4` access via `PoisonMKN4`) beating `BlurredCap` and `Severed` on continuation-only content-lemma F1 (`0.5245` vs `0.0217`/`0.0058`, `20/0/0`) and preventing 4-gram loops (`rep4 = 0.0005` vs `0.4371` via continuous vocal-tract refractory/slot traces). (3) Genuine persistent-`a_mem` multi-turn exact-tie hysteresis (`0.95` vs `0.50` stateless argmax), fixed-capacity (`M_fast = 24`) corroboration-weighted slot retention vs non-deduplicating LRU (`+0.4414` F1), cross-epoch Procrustes key alignment (`mean cos = 0.7305` on unseen episodes), and blind-utility calibration beating 1-feature `ValTuned`/`Oracle_BestTheta` `MaxCosine`.
> - **Withheld (pending revision & fresh locked run):** `LANGUAGE-3` promotion, `living-mind v0.1.0` tag, exact `$O(128)` equivariance across `W_ep` / Gate 18 (`G5` & `G6` FAIL due to coordinate-wise `np.tanh` in `learning.py:34`), general natural-text `$Z_2$` polarity (`L3-3`/`G9` fail on 96% of non-`"not"` negations and drop 81% of negated sentences), language-level `C0` co-active multi-fact synthesis & `C0`-recall superiority over `Argmax_kNN` (`L3-2(b)` never generates text; isolated `Argmax_kNN` recall beats `Full_C0` on `L3-1` F1 `0.567` vs `0.537`), `SO(12)_self` causal contribution (`s_self` write-only; trivial 2-number `(cos, margin)` matches 237/240), offline-sleep denoising superiority over `OnlineDedup`, prose grammaticality / propositional faithfulness (lemma F1 rewards word salad and truth inversions), and 5-domain zero-leakage claims (`dialogue_narrative` has 38.9% train-test and 25.1% ext-test 12-gram overlap via mirrored `/out/` build copies).

### Mandatory Revision Conditions for Re-Lock & `v0.1.0` Promotion
1. **Fix `B1` (`living_mind/learning.py:34` & `tests/test_unified_spine.py`):** Replace coordinate-wise `np.tanh(drive)` with radial `$O(D)`-equivariant `(np.tanh(||drive||) / ||drive||) * drive` (verified live to restore `G5 <= 2.79e-16` and `G6 = 3/3`), and strengthen `TV-01` to assert `< 1e-13` `$O(D)` equivariance directly on `W_ep`, `ep_predict_association`, and `h_raw`.
2. **Fix `B2` (`L3-3` & `G9`):** Evaluate Ear polarity and generation across **all** natural negation forms (`not`, `n't`, `never`, `no`, `cannot`, `none`, `nothing`, `without`, `neither`, `nor`) without dropping 81% of negated sentences, and replace the single-token `' not'` anchor (`pol_joint_all ** 6`) with a multi-form distributional negation subspace (or explicitly scope `L3-3` to `"not"`-clause polarity and drop the general natural-text `$Z_2$` claim).
3. **Fix `B3` (`L3-2` & `L3-1`):** Decouple `Argmax_kNN` recall override from vocal-tract working-memory zeroing; include isolated `Argmax_kNN` recall in `L3-1`; and either implement actual generated-continuation synthesis evaluation in `L3-2(b)` or remove the false comment at `d455_probes.py:243` and scope `L3-2(b)` strictly as latent multi-page vector recall.
4. **Fix `B4` (Corpus hygiene):** Exclude `/out/`, backup mirrors, `reno_twin_pilot`, and internal referee/review transcripts; deduplicate by content SHA-256 + 12-gram shingle filtering across all 4 splits; verify `< 1%` cross-split 12-gram overlap in every domain.
5. **Fix `M1–M5`:** Add matched stateless 2-number `(peak_cos, margin)` comparator and align `k_cue == prompt` in `L3-4` (either causally wire `s_self` or remove `SO(12)_self` attribution); add `OnlineDedup` comparator in `L3-5`; replace tautological `G8` Gram check with cross-epoch recall fidelity; stop calling bag-of-words lemma overlap "propositional factual faithfulness" and include all 5 domains in `SPEECH_GALLERY.md`; disclose dead/uncoupled organs honestly (or wire them). Then re-lock `PREREG_LOCK.json` and run a fresh `n = 20` confirmatory pass.
