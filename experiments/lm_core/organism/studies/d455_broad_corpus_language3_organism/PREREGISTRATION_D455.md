# Pre-Registration: Stage S15 (`d455_broad_corpus_language3_organism`)

> **Locked BEFORE first read of strictly sealed 5-domain `test_sealed` (`d455_test_episodes_SEALED.json`)**  
> **Date:** `2026-12-03` · **Organism Spine:** Canonical unified `living-mind` (`v0.0.1-dev`, ZERO new body fork)  
> **Core Philosophy:** *"No AI, No Neural Networks, All Physics / Math / Geometry."*

---

## 1. Scientific Objective & Explicit Remediation of All Prior Audit Findings

Stage S15 (`d455`) evaluates **pure-physics-first (`PurePhysics_0NGram`, ZERO `MKN-4` n-gram table!)** open-vocabulary `50,257`-token multi-domain language grounded inside the **single unified Living Mind organism** (`living-mind/living_mind` `v0.0.1-dev`), directly addressing all 6 resubmission conditions from Opus 5.5's `d454` R1 audit AND all 3 P0 blockers from the `2026-12-03` Cold Adversarial Audit:

1. **No 9th Archipelago Fork (`P0-1`):** `d455` imports and runs directly on `living-mind/living_mind` (`UnifiedLivingMindOrganism`), verifying simultaneous cross-organ non-interference (`BODY`, `WIRE`, `LEARNING`, `HOMEOSTAT`, `TEMPORAL`, `THOUGHT`, `N2`, `SELF`, `ARCHIVE`, `WORLD`) inside ONE live continuous state bundle `UnifiedOrganismState`.
2. **Behavioral Oscillator-Necessity (`P0-2` / Opus `B4` & Conditions 1, 3):** Replaces reset-1-shot ODE wrappers with genuine persistent cross-turn & cross-token oscillator state (`a_mem`, `Q_clause`, `r_ref_vec`, `r_bi_vec`, `c_slot`, `a_vocal_prev`) and directly tests `Full_C0` vs matched `Stateless_Argmax_Swap` (`Argmax_kNN` + zero-oscillator-memory decoding) in Primary Contrast `L3-2` AND Gate `G2` (`< 10%` identical paragraphs).
3. **Pure-Physics-Only (`0 MB` N-Gram Table) First (`P0-3` / Opus `M4`):** All `50,257` tokens compete simultaneously in continuous geometry (`256D` signed strict-lag-1/2 spectral syntax chart + `128D` multi-lag `$O(128)` Procrustes fiber + `Weld 2` + Wave 26 sharp spherical-cap factual exclusion + exact peak-energy conservation). ZERO Python working-memory dicts, ZERO `neg_seed_ids`/`q_seed_ids`/`polarity_override`/POS word lists. An optional explicitly labeled classical statistical prior (`Hybrid_DisclosedMKN4`) is benchmarked transparently right alongside `PurePhysics_0NGram`.
4. **Zero-Leakage Broad-Corpus 5-Domain Split & Independent External Fluency (Opus Conditions 5, 6):** Assembled strictly from 5 local domains (`wt103` `data/0` only — `WT-103 test` `data/2` NEVER touched; `ptb`; `science`; `dialogue_narrative`; `code_math`) partitioned at the document level via deterministic SHA-256 into 4 strictly disjoint splits (`train_org`, `ext_fluency_ref`, `val_dev`, `test_sealed`) with **verified `0` overlap across all 6 split pairs**. All fluency NLL/PPL scores are computed strictly on continuation tokens (`full_ids[prompt_len:]`) by the `100%` disjoint `8.42M`-token external fluency model (`d455_ext_fluency_mkn4.npz`), and all factual precision/confabulation/F1 scores exclude prompt tokens.
5. **Equal-Capacity Sleep (`Opus B1`), Natural-Text `$Z_2$` Polarity (`Opus B2`), & Blind-Utility Calibration vs. Oracle-Theta `MaxCosine` (`Opus B3`):**
   - `L3-5` compares `Sleep_EqualCapacity(M_fast=24)` vs `StayAwake_EqualCapacity(M_fast=24)` under identical fixed `24`-slot capacity (`enable_cold_archive=False`) and identical noisy write stream + `24`-episode chatter turnover.
   - `L3-3` reads `$Z_2$` polarity strictly from raw natural text via continuous `$O(128)`-invariant geometric resonance (ZERO `polarity_override`), evaluated against a non-degenerate `No_Z2` ablation (`val_dev`: `0.722` balanced accuracy, `0.556` natural negated recall).
   - `L3-4` scores ALL arms (`Full_C0_SelfMonologue`, `ValTuned_MaxCosine(θ=0.62)`, `Oracle_BestTheta_MaxCosine` over 12 thresholds, `AlwaysAssert`, `TrivialAbstain`) by the EXACT SAME blind continuation-correctness utility across paraphrased ID, ambiguous 2-way collision (`cos ≈ 0.71`, `margin ≈ 0`), and same-domain near-OOD queries.

---

## 2. Pre-Registered Statistical Plan (`n = 20` Fresh Confirmatory Seeds `45511..45530` on `test_sealed`)

- **Test:** Exact one-sided Wilcoxon signed-rank test (`H_1: median(Δ) > 0`) with exact midranks and exact `2^20` subset-sum dynamic programming (zero `scipy`, zero asymptotic normal approximation).
- **Primary Family (`6` Contrasts, Holm–Bonferroni FWER `α = 0.05`):**
  1. `L3-1_Pure0NGram_F1_vs_MaxCtrl`: `PurePhysics_0NGram` continuation-only factual F1 minus `max(BlurredCap, Severed)` across 10 multi-domain `test_sealed` episodes/seed (`2` per domain).
  2. `L3-2_C0_Persistent_vs_ArgmaxSwap`: Multi-turn hysteresis + two-page co-active multi-fact coverage composite of persistent `C0` minus matched `Stateless_Argmax_Swap`.
  3. `L3-3_Natural_Z2_Polarity_vs_NoZ2`: Balanced natural affirmative/negated polarity accuracy of `Full_Z2` minus non-degenerate `No_Z2` (zero `polarity_override`).
  4. `L3-4_BlindUtil_C0Self_vs_BestCtrl`: Blind factual utility of multiplicative smooth $C^1$ `Full_C0_SelfMonologue` minus `max(ValTuned_MaxCosine, Oracle_BestTheta_MaxCosine, AlwaysAssert, TrivialAbstain)`.
  5. `L3-5_EqualCap_Sleep_vs_StayAwake`: Continuation-only factual F1 of `Sleep_EqualCapacity(M=24)` minus `StayAwake_EqualCapacity(M=24)`.
  6. `L3-6_Online_CenteredEP_vs_NoLearn`: Online Centered EP associative alignment (`run_ep_learning=True`) minus `NoLearning` (`run_ep_learning=False`) on unseen multi-turn discourse transitions.
- **Secondary Family (`6` Contrasts, Benjamini–Hochberg FDR `q < 0.05`):**
  - `S1`: `PurePhysics_0NGram` continuation factual precision vs `BlurredCap`
  - `S2`: `C0` multi-turn hysteresis accuracy vs `Argmax_kNN`
  - `S3`: `C0` co-active two-page `min(cov_A, cov_B)` vs `Argmax_kNN`
  - `S4`: `PurePhysics_0NGram` `rep4` loop reduction vs `Stateless_Argmax_Swap`
  - `S5`: Periodic Orthogonal Procrustes Re-Basing (`Atlas_Epoch1` vs `Atlas_Epoch0`) cross-domain next-token alignment on unseen non-encyclopedia passages
  - `S6`: `Full_C0_SelfMonologue` blind utility vs `ValTuned_MaxCosine(θ=0.62)`
- **12 Behavioral & Physical Verification Gates (`G1..G12`):**
  - `G1`: All 3 behavioral spine gates pass on every seed (`behavioral_all3_pass == 1.0`)
  - `G2`: `argmax`-swap identical paragraph fraction `< 0.10`
  - `G3 & G4`: Zero-sidecar `R3` tensor diff `== 0.0` & post-reboot spoken text parity `== 100%`
  - `G5, G6, G7`: Gate 18 random Haar `O(128) × O(256)` stored vector error `< 1e-13`, natural-prompt spoken parity `== 3/3` (with natural-prompt abstention rate reported candidly), wrong-frame parity `< 0.3/3`
  - `G8`: Periodic Procrustes Re-Base Gram invariance error `< 1e-13`
  - `G9`: Natural-text geometric Ear polarity reading accuracy `>= 90%`
  - `G10 & G11`: `PurePhysics_0NGram` `rep4 < 0.05` and `verbatim_6gram_copy < 0.05`
  - `G12`: Co-active `C0` `n_lit > 1.5` vs `Argmax_kNN <= 1.05`

---

## 3. Honest Scope & Limitations Stated Upfront

- `d455` establishes **pure-physics-only (`0 MB` n-gram table), `$O(D)`-equivariant, persistent-oscillator-driven, factually grounded open-vocabulary `50,257`-token generation** inside ONE unified organism spine (`living-mind v0.0.1-dev`), closing all `d454` Opus blockers and Cold Audit P0s.
- It does **not** claim human-level literary prose fluency from Layer 1 + Layer 3 alone (`val_dev` disjoint `extPPL ≈ 172`, `cont_F1 = 0.495`, `cont_prec = 0.641`, `rep4 = 0.000`, `copy6 = 0.0026`); closing the remaining phrase-order fluency gap without statistical n-gram tables is explicitly mapped to **Phase 6 Layer 2** (recursive `NPD` phrase supernodes + closed-form `basinMLPField` GLU nonlinear mixing).
- Final token readout selects the maximum-coherence token on the continuous `50,257`-token energy field shaped by persistent `C0` oscillators — candidly stated with zero disguised ODE wrappers.

---

## 4. `val_dev` Pilot Summary Recorded Prior to Lock (`n = 3`, `45501..45503`, `test_sealed` Unread)

- `6/6` primaries `3/0/0` unanimous (`L3-1 +0.468`, `L3-2 +0.412`, `L3-3 +0.139`, `L3-4 +0.222`, `L3-5 +0.480`, `L3-6 +0.105`).
- `6/6` secondaries `3/0/0` unanimous (`S1 +0.579`, `S2 +0.333`, `S3 +0.491`, `S4 +0.484`, `S5 +0.085`, `S6 +0.389`).
- `12/12` behavioral & physical gates PASS (`argmax_identical = 0.000`, `r3_diff = 0.0`, `gate18_err = 2.04e-16`, `rebase_gram_err = 8.14e-16`).
