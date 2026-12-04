# Preregistration: Stage S20 (`d460_pure_physics_language3_v6`) — `LANGUAGE-3` Unified Pure-Physics Organism Confirmatory Protocol

**Study ID:** `d460_pure_physics_language3_v6`  
**Canonical Organism Spine:** `living-mind v0.0.5-dev` @ `de936b933a1bee32be12dcd3285f9547e0e0fe8a` (`UnifiedLivingMindOrganism`, ZERO body forks)  
**Cold Archive Layer:** `coherence-compression` `FoldCoreArchive v0.2.2` @ `7360afc65d4c542310e21cf5a8397f338065b765`  
**Formal Lean 4 Spine:** `Foundation/main` @ `72740286da71621dde51ef7f86112c2b529a0358` (`2,650` Lean 4 nodes, `0 sorry`, standard axioms only)  
**Sealed Confirmatory Seeds (`n = 20`):** `46011..46030` (strictly fresh; `d460_test_episodes_SEALED.json` NEVER opened prior to `PREREG_LOCK.json`, bound via `d460_corpus_manifest.json` SHA-256 `432bde075cc7d36b0b9e9d9d2c729c74caf82b784c21201bd34a1f6f58b04092`).

---

## 1. Scientific Scope, Prose Disclaimer & Disclosure of `d459`-Informed Updates

> **IMPORTANT SCIENTIFIC SCOPE:** `FactoredSpectral_C0` is a zero-neural-network, zero-backpropagation, zero-MKN-4 pure-physics coupled-oscillator + factored low-rank spectral-manifold organism (`living-mind v0.0.5-dev`). Its generated utterances are **grounded proto-syntactic / telegraphic English continuations**, **NOT** neural-LM-grade fluent prose. On `val_dev` (`46001..46005`), `Human_Reference` evaluated through the exact same structural evaluator scores `gram_fidelity = 0.9660` (and independent `ext_fluency_ref` human calibration `d460_ext_human_cal.json`, `n = 96` sentences across all 4 domains, scores **`0.9518`** — giving **`+0.052` headroom** above `G14`'s `0.90` bar!) compared with `FactoredSpectral_C0 gram_fidelity = 0.5414` (`+0.4246` separation). An uncherrypicked deterministic sample of **`16` of `320`** stored continuations (`2` first sealed seeds × `8` prompts = `2` per domain) is archived verbatim in `SPEECH_GALLERY.md`. Abstained `C0` queries emit clean silence `""` (zero ungrounded filler).

**Transparent Disclosure of `d459`-Informed Design & Calibration Changes:**  
Stage S19 (`d459`) was frozen untouched as `LANGUAGE-3: NOT MET (12/14; G9 and G14 FAIL)` after Dual-Family R1 audits (`Opus 5.5 xhigh` `2B/2M/12m`, `Neon xhigh` `1B/2M/6m`). Every `d460` upgrade below was informed by `d459`'s frozen diagnostics and validated strictly on `d460`'s non-sealed splits (`ext_fluency_ref` + `val_dev`) prior to cryptographic lock on fresh `0`-overlap `d460_test_episodes_SEALED.json`:
1. **True Directional 12D `SO(12)_self` via Live `$O(128)`-Equivariant Stiefel `U_oja` (`living_mind/thought_n2.py`, `living_mind/learning.py`, `L3-4`):** Replaces `d459`'s 3-subspace norm-only update (which collapsed algebraically to 3 scalar EMAs) with directional geodesic tracking on `S^{11}` projecting recalled topic anchors `k_rec` onto `U_oja` (`128 × 11`, polar Oja flow strictly `$O(128)`-equivariant including `det(Q) = -1` reflections) and aligning `g_ground` (`0.91`) with `d_confab` (`0.92`). Tested on **100% order-counterbalanced Forward + Literal Reversed palindromic interleaved 8-article sessions** (`4` unreliable `A`, `4` reliable `B`) against `Val1D`, `Val2D`, `Val3D`, continuous `Val_1EMA_c`, `Val_1EMA_1gd`, `Val_1EMA_abs`, **matched `Val_3Scalar_EMA`**, 3-draw `Equatorial_SO11_Scramble`, and **3-draw Within-Subspace `SO(3)×SO(3)×SO(5)` Rotation**.
2. **Empirical Corpus-Measure (`p_uni`) 4-Block Fisher-LDA Polarity Dipole (`d460_atlas.py`, `G9` + `L3-3`):** Replaces unweighted covariance (`q9900`) with exact frequency-weighted corpus-measure covariance `Σ_p = E_{w ~ p_uni}[(x - mu_p)(x - mu_p)^T]` across all 4 spectral geometry blocks (`0.35` semantic `U_cent/W_cent` + `0.65` directed syntax `U_syn/W_syn`, `6.0 * mean_ev` ridge, 6 minimal pairs, ZERO optimization!), placing the analytical threshold at empirical corpus-measure quantile `q_w = 0.9930` (`pol_thresh = 3.09652`, matching English ~0.7% running-text negation density; `val_dev`: `AUC = 0.9345` vs random max `0.6845`, `a_spec = 0.9417`, `ear_unseen_bal = 0.8750`, zero-noise `Full_Z2 = 0.9417` vs `No_Z2 = 0.8917`, `+0.0500`!).
3. **Evaluator Human-Calibration Fixes (`d460_evaluators.py`, `d460_voice.py`, `G14`):** Fixes multi-byte UTF-8 diacritics, dotted abbreviations (`U.S.`, `n.c.`), possessive source matching, contracted auxiliaries/verbs, continuation-only unmatched-paren leak checks, zero-relative clause verb resets, `func_ratio < 0.10`, phonological `a`/`an` clash checks, expanded pronoun `func_attach_ban`, and tight `$O(128)`-invariant intraword head matching (`cos >= 0.88`). Validated independently on `d460_ext_human_cal.json` (`0.9518`, `bpe = 0.000`).
4. **`L3-1` (`comb24`) Placing `RecallOnly_ArgmaxKNN` Inside `best_ctrl`:** Evaluates `16` delayed stored prompts + `8` natural unstored OOD prompts (`2` per domain = `24` prompts/seed; stored = `GGS`, OOD = `+1.0` clean silence vs `0.0` hallucination), placing `RecallOnly_ArgmaxKNN` directly inside `L3-1`'s `best_ctrl` max alongside `Unordered_NoPhaseClock`, `BlurredCap`, `Severed`, and `OD_SlotDump` while still transparently reporting stored-16-only `GGS`, OOD-8 silence, and stored-only `S5`.

---

## 2. Corpus Isolation, Zero-Overlap Guarantee & Parameter Accounting

- **External Public Corpora Only:** `wt103_encyclopedia` (`data/0` ONLY; `data/2` NEVER touched), `ptb_wsj_news`, `brown_learned_nonfiction`, `gutenberg_fiction`. ZERO internal repository documents.
- **Prior `d457` + `d458` + `d459` Eval Exclusion:** `2,026` pooled prior eval `doc_id`s hard-excluded (`0` overlap in `d460_val` (`368` docs) and `0` in `d460_test` (`362` docs)). Untouched Gutenberg eval novels: `val_dev = [austen-emma]`, `test_sealed = [melville-moby_dick]` (`0` overlap with any prior study!).
- **Split & Shingle Isolation:** `0` doc/source overlap across all 6 split pairs; **`0` word-8-gram AND `0` BPE-token-8-gram hits across all 5 evaluation split pairs** (`val/test vs train/ext` and `val vs test`). (`train_org` and `ext_fluency_ref` are source-disjoint but not cross-filtered for 8-grams.)
- **Exact `.npz` Accounting (`d460_spectral_manifold.npz`, `136.9 MB`):** `35,757,091` live continuous parameters + `100,770` discrete/metadata elements (`pivot_ids`, `uni_cnt`, `is_cont_mask`) = **`35,857,861`** total elements (`0` explicit word n-gram count tables; `PoisonMKN4` verified `0` accesses).
- **Offline Lexical Seed Inventory:** `6` polarity minimal pairs, `9` correlative tokens, `19` clause junctions, `33` predicate verbs, `24` noun anchors (offline `d460_atlas.py` ONLY; zero runtime lexical lists).
- **Complete 11-Item Disclosed Discrete Structural Ops:** (1) single `np.argmax(e_total)` token readout, (2) offline `64`-cluster `np.argmax`, (3) structural BPE/punctuation prose masks (`bpe_splice`/`markup_leak` are structural mask invariants), (4) `pending_cont_slot` `-1e9` intraword lock (`cos >= 0.88`), (5) `cur_phase_bin` while-loop, (6) period-token schedule, (7) `pol_debt` `step <= 10` window, (8) `sorted(lit_indices)`, (9) slot eviction, (10) offline greedy `|clique| >= 3` graph partitioning, (11) `g_speak >= 0.45` readout.

---

## 3. Preregistered Confirmatory Hypotheses (`n = 20`, Exact `2^20` DP Wilcoxon + Holm–Bonferroni)

All comparator constants are frozen in `d460_probes.py` and verified 100% synced in `VAL_DEV_TUNING_LOG.json` (`OnlineDedup = 0.60`, `Schmitt = (0.30, 0.45)`, `Ridge_lambda = 5.0`, `L3-4` `1D = 0.60`, `2D = (0.60, 0.0)`, `3D = (0.50, 0.0, 0.92)`, `1EMA_c = (0.25, 0.12, 0.94)`, `1EMA_1gd = (0.55, 0.50, 0.94)`, `1EMA_abs = (0.40, 0.35, 0.94)`, `3Scalar = (0.0, 0.0, 0.5, 0.35, 0.94)`).

### Six Primary Contrasts (ALL `6/6` must pass `mean > 0` AND Holm–Bonferroni `p_holm < 0.05`)
1. **`L3-1` (`L3_1_diff`):** Delayed 16-stored + 8-natural-OOD 4-domain synthesis `comb24` (`FactoredSpectral_C0 - max[Unordered_NoPhaseClock, BlurredCap, Severed, OD_SlotDump, RecallOnly_ArgmaxKNN]`).
2. **`L3-2` (`L3_2_diff`):** Unified 5-regime hysteretic bistability on natural corpus keys + unit-normalized R2/R4 blends (`Persistent_C0 - max[Argmax, Oracle_Thresh, Oracle_Softmax, RelMargin, Oracle_EMA_RelMargin, Oracle_EMA_Softmax]`); fixed preregistered `Schmitt_Trigger_kNN(0.30, 0.45)` reported at parity (deterministic structural separation `SD = 0`).
3. **`L3-3` (`L3_3_diff`):** 1-factor isolated (`suppress_aff_polarity = False`) held-out unseen `$Z_2$` polarity Mouth transfer under identical isotropic 128D physical perturbation (`sigma = 0.72` on BOTH `v_seq` AND `v_pol = pol * e_pol_fold`, coherent 1D dipole projection gain: `Full_Z2 - Capable No_Z2_KeepNegInVSeq`). Zero-noise (`sigma = 0.00`) and direct scalar (`sigma_pol = 0.35`) controls reported transparently.
4. **`L3-4` (`L3_4_diff`):** Order-counterbalanced Forward + Literal Reversed palindromic interleaved directional 12D `SO(12)_self` utility (`Full_12D_SO12 - max[Val1D, Val2D, Val3D, Val1EMA_c, Val1EMA_1gd, Val1EMA_abs, Val3Scalar_EMA, SO11_Scramble, SO3x3x5_Rot, Always, 0.0]`). Per-seed `Oracle_1EMA_c` and `Oracle_3D` reported transparently.
5. **`L3-5` (`L3_5_diff`):** Equal-capacity (`M_fast = 24`) `|clique| >= 3` offline `C3` sleep sweep in the Wave-26 Theorem 5b size-2-clean vs size-4-noisy mixed regime (`Sleep_C3 - max[StayAwake, StayAwake_ReadPool, ReadTime_Clique3_Pool, ValTuned_OnlineDedup]`), with per-seed `Oracle_OnlineDedup` gated in `G12`.
6. **`L3-6` (`L3_6_diff`):** Post-eviction Zipfian correlated `wt103` cross-article bipartite quadratic-cost Centered EP selectivity (`Bipartite_Centered_EP - max[Hebbian_1Step, EP_Off, RawCue_Identity, PostEvict_Recall]`, with `val_dev`-tuned `Ridge_Offline(lambda = 5.0)` reported transparently; local delta-rule equivalent `cos ~ 0.999`).

### Six Secondary Contrasts (BH-FDR)
- **`S1`**: Isolated directional `SO(12)_self` ablation (`Full - NoSelf`).
- **`S2`**: Pure `N = 0` chatter denoising (`Sleep_C3 - max[StayAwake, ReadPool, ValTuned_OnlineDedup]`).
- **`S3`**: Causal cross-epoch Procrustes amnesia prevention (`Rebased_Q F1 - Unaligned_NoQ F1`).
- **`S4`**: Emergent vocal-tract working-oscillator loop suppression (`VocalOnly_NoOsc rep4 - C0 rep4`).
- **`S5`**: Stored-16-only recall trade-off (`C0 GGS - ArgmaxKNN GGS`; expected slightly negative while `C0` wins `L3-1 comb24` via OOD silence).
- **`S6`**: Dual-fact co-active synthesis coverage (`C0 Type II min_cov - Argmax Type II min_cov`; structural for single-page `Argmax`).

---

## 4. Fourteen Mandatory Integrity & Physics Gates (`G1..G14`)

- `G1_behavioral_all3_pass`: All 3 behavioral gates PASS on all 20 seeds.
- `G2_poison_mkn4_zero_access`: `0` explicit MKN-4 accesses in pure-physics arm.
- `G3_r3_tensor_diff_zero` & `G4_r3_text_parity_100pct`: `0.0` `LMBODY01` reboot tensor diff & `100%` text parity.
- `G5_gate18_exact_od_lt_1e13`, `G6_gate18_nat_parity_100pct`, `G7_gate18_wrong_frame_fails_nonabstain`: Exact `$O(128) × O(192)` Gate 18 invariance (`< 1e-13` across `K_fast`, `W_ep`, `U_oja`, `h_raw`), `60/60` natural parity, `0` wrong-frame non-abstain matches.
- `G8_procrustes_cross_epoch_cos_ge_070`: `Rebased_Q cos >= 0.70` AND `S3 F1 diff >= 0.15`.
- `G9_heldout_unseen_ear_ge_85pct`: `ear_unseen_bal >= 0.85` AND `fresh_24 >= 0.75` (explicitly containing `"nowhere"`, `"haven't"`, `"seldom"`, `"failed"`, `"nor"`) AND `AUC >= 0.80 > random_6pair_20draw_max_auc`.
- `G10_structural_bpe_mask_and_emergent_loop_gate`: `bpe_splice < 0.02` AND `rep4 < 0.02`.
- `G11_structural_markup_mask_and_low_copy`: `markup_leak < 0.02` AND `copy6 < 0.10`.
- `G12_l32_and_l35_beat_oracle_controls`: `L3_2_diff > 0.15` AND `L3_5_vs_oracle_odedup_diff > 0.03`.
- `G13_so12_directional_causal_coupling`: `SO(11)` `max|Δg| > 0.25` AND within-subspace `SO(3)×SO(3)×SO(5)` `max|Δg| > 0.25` AND `Full > max(SO11, SO3x3x5) + 0.05` AND BOTH `L3_4_fwd_diff > 0` AND `L3_4_rev_diff > 0`.
- `G14_human_fluency_clearly_above_proto_syntax`: `Human_Reference gram_fidelity >= 0.90` AND `(Human - C0) >= 0.15`.

---

## 5. Binding Stopping Rule

`LANGUAGE-3` milestone is claimed **ONLY IF** all **`6/6` primary contrasts** pass Holm–Bonferroni `p_holm < 0.05` (`mean > 0`), **all `14/14` gates pass**, 3-seed `python3 == python3 -O` bit-parity (`46011..46013`) holds, AND both independent cold-start Dual-Family R1 referees (`Claude Opus 5.5 xhigh` + fresh `Neon xhigh`) return **`0` Blockers and `0` Majors**. Any failed gate freezes `d460` as `LANGUAGE-3: NOT MET` with zero post-hoc waivers.
