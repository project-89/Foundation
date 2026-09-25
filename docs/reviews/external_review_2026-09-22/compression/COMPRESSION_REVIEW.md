# Compression and geometric-folding review: final standing report

**INTERNAL / pre-patent-filing.** Section 5 discusses the Fold-KV mechanism. Do not paste this report into external tools, searches or public repositories until counsel clears sequencing (see `CLC/FOLD_RUNTIME_README.md:3-14`).

- **For:** Michael, program lead
- **Date:** 2026-09-22
- **Scope:** the compression and geometric work in `coherence-lattice-compression` from March to August 2026: the CLR weight and KV pipeline, the dead-head threshold, the Fold-KV runtime and prototypes, and the knife-edge and deep-capture results. It also covers every public or strategic document that restates them.
- **Companion:** the post-July fold series (R1–R48, the Lean fold formalization, the September pivot) is reviewed separately in `SP/fold_series/FOLD_SERIES_REVIEW.md`. I cite it below where it bears on this report, and I did not re-verify its numbers.
- **Method:** read-only. I made no writes under `ROOT` and no git state changes, ran no models, and downloaded no models or weights. The only computation was python arithmetic on JSON and log artifacts already on disk. Web access was limited to an arXiv metadata query for two paper IDs, with no mechanism terms in it.
- **Evidence rule:** every number below was either read from an artifact or computed from one, and each has a path. Appendix B separates what I re-opened myself from what I took from the per-claim verifier and challenger records.

**Path shorthands**

| Short | Full path |
|---|---|
| `ROOT` | `/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice` |
| `CLC` | `ROOT/coherence-lattice-compression` |
| `FND` | `ROOT/foundation` (Foundation repo at `d6ce82b5`) |
| `SP` | `/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/89541405-bcd3-4b07-922d-bb4d6b4daa5d/scratchpad/compression_review` |

**Units.** "nat" means a change in mean cross-entropy per token, which equals ln(PPL ratio). Positive means worse.

---

## 1. Bottom line

1. **No headline compression claim beats a matched standard baseline.** The engineering is real and the internal self-audit is unusually honest. Of 18 verified claims, 11 were never compared against the standard method they compete with. For the other 7, the program's own data allow a matched comparison, and the method ties (2) or loses (5). None beats.
2. **The results derived from the oscillator/geometry lens fail their matched controls in the program's own data.**
   - The dead-head threshold τ = 0.96/√d scores at the base rate: random selection from the same pool gets 93.2–99.9%, against τ's 95.2–100%, and precision stays flat for any constant from 0 to 3.
   - Coherence-guided KV bit allocation loses to the program's own uniform 4-bit arm (−0.0327 vs −0.0015 nat).
   - The pre-registered KD-vs-geometry test found that geometry ties or loses to plain distillation.
3. **Several public and strategic numbers are contradicted by the artifacts they cite.** These should be withdrawn before an outsider finds them, starting with the dead-head page already on the deployed explorable's `origin/main`:
   - README Qwen3-8B "+3%" is +40.4% in its JSON; Qwen3.5-27B "+65%" is +94.2%.
   - The KV paper's "40×" is 0.080/0.002.
   - "8.6×/158× context" is fp16-strawman arithmetic with miscounted bits.
   - "Zero training" describes a result that came from 420 Adam steps.
   - The patent draft's 7-family table and its MMLU row have no artifact.
4. **One result deserves an outside-grade benchmark: Fold-KV** (a bounded cache with exact-recall unfold) on the unmodified public Gemma-4-26B-A4B.
   - What reproduces: flat decode (44.58/44.73 t/s at 131k/524k) and flat memory (13.19–13.26 GB).
   - What is missing:
     - Flat cost is a property of every fixed-budget cache.
     - It was never compared with sinks plus window, SnapKV/H2O or retrieve-from-host methods at equal live cells.
     - Its quality is unmeasured above about 31k tokens.
     - Its 524k and 1M rungs run past the model's 262,144-token position limit.
5. **Nothing in the compression line bears on the Living Mind thesis in either direction.**
   - The program's own claim ledger keeps "transformer oscillator identity" at FRONTIER until a fitted oscillator model beats matched low-rank, kernel and state-space alternatives on held-out dynamics and interventions.
   - No compression experiment ran that test.
   - A Fold-KV win would be an engineering result, not evidence that transformers are oscillators.

---

## 2. Scorecard

Columns:
- **Reproduces?** Whether the stated number comes back from the cited artifact.
- **Beats?** Compares against the strongest *standard* baseline, not against fp16 or the unmodified model.
- **Challenge.** The outcome of an adversarial second review. "—" means no challenge was run.

| # | Claim as stated | Where | Reproduces? | Strongest baseline (number) | Beats? | Honest tier | Externally checkable? | Challenge |
|---|---|---|---|---|---|---|---|---|
| C01 | Fold-KV decode flat at 44.5–46 t/s from 2k to 524k; RSS flat at ~13.2 GB to 1M; 5.8× stock at 16k | `CLC/FOLD_RUNTIME_README.md:1,163-185` | **Partly.** 44.58/44.73 t/s at 131k/524k and RSS 13.19–13.26 GB reproduce from the post-fix ladder log. The 1M rung measured 18.55 t/s, printed as "~44". The 4k–16k RSS has no artifact. The stock column comes from pre-fix `swa_full=true` one-shot runs, although the table header says `swa_full=false`. | Sinks plus window, or all-SWA, at ~268 cells: flat by construction, never run. Stock with `swa_full=false` needs ~21.5 GB of f16 KV at 1M, which fits in 64 GB | Not compared | MEASURED-SINGLE-SETTING | No (internal runtime, one machine) | **Upheld**, with additions: the stock 16k "wall" did not recur in the needle harness (≥332 t/s prefill); unfold decodes at 21.8–23.4 t/s; a 1M prefill takes 40–51 min |
| C02 | Past the window: KL_med 0.6–1.0, top-1 0.63–0.68, p90 ≈4.2 "on natural text", inside the E2B band | `FOLD_RUNTIME_README.md:210-216` | **Partly, and no on prose.** The band comes from 768 tokens that sit inside the Gutenberg table of contents. Same-depth prose gives top-1 0.445/0.469/0.656 (Gate C) and 0.505/0.465 (SWAP, 4k/8k) | Sinks plus window at equal cells, never run | Not compared | OVERCLAIM | No | **Not upheld.** Tier lowered from single-setting to overclaim; the Gate C KL was also computed in the opposite direction |
| C03 | τ = 0.96/√d flags dead heads at 95.2–100% precision across 5 architectures: "physics transferring, as opposed to a heuristic" | public `02-dead-heads.html:7,74-76`; `GENERAL_THEORY.md:22`; head-pruning paper | **Partly.** The precision numbers are exact, but the base rate of individually safe heads is 88.2–99.7% | Random pick from the same protected pool: 93.2/99.4/95.5/97.8/99.9%. Lowest activation norm: 97.6/100/98.1/98.9/99.65% | **No.** Lift is +2.0/−1.2/0.0/+1.8/+0.1 points (Fisher p ≈ 0.11) | OVERCLAIM | Yes: public models, shipped JSON | — |
| C04 | "Compress any HF transformer with zero training"; recovery by "physics-native operations alone, zero supervised fine-tuning" | `CLC/README.md:3`; `MASTER.md:56-58`; patent `:87,670` | **No.** v12 quality came from 420 Adam steps on LM cross-entropy (`shannon_recovery.py:952-965`; run log) | Training-free k-quants: Q3_K_M costs +0.077–0.100 nat on Llama-3-8B. v12's training-free stages cost +1.016 nat (not a matched comparison) | No | OVERCLAIM | Yes | — |
| C05 | Context: 8B from 298K to 2.6M (8.6×); 27B from 8K to 1.2M (158×); patent says "no degradation" | `README.md:11-16,94-102`; patent `:89,597-601,670` | **Partly**, as arithmetic only | Stock Q4_K_M + q4_0 KV: 8B reaches 1.334M, against CLR's 1.767M at its true 3.47 bits (1.32×). 27B: stock hybrid + q8_0 KV reaches 1.255M, at or above the claim | No | OVERCLAIM | Yes | — |
| C06 | Index-triggered unfold is novel: "nobody maintains both representations concurrently"; constant decode to ~1M plus bit-exact recall | `CLC/docs/analysis/NOVELTY_MAP_2026-07-11.md:15-17` | **Partly** | RetroInfer (arXiv 2505.02922) keeps centroid-estimated clusters and exact retrieved KV at the same time. It reports 100% NIAH to 1M and RULER −0.66% to −1.97% at 128K | Not compared | OVERCLAIM | Yes (literature) | — |
| C07 | Unfold reaches the "stock ceiling 6/9 exact, 9/9 first" | `FOLD_RUNTIME_README.md:187-208` | **Partly.** "Stock 6/9" is a pre-refactor *unfold* run relabelled as stock; every measured v12 stock run scores 9/9. On the current build v12 unfold scores 9/9, equal to stock. base26b ties at 5/9 but misses different needles | PyramidKV NIAH: 92.9/97.4 at 64/128 cells (Llama-3-8B-Inst, 8k). Quest and InfLLM never run | Not compared | OVERCLAIM | No | — |
| C08 | v12 has 5.08×/6.34× lower PPL than the uncompressed model (275.67 → 54.27/43.45); "empirical proof intelligence IS coupling-manifold geometry" | `MASTER.md:35,51-61,104`; `CORE_PHYSICS.md:327-376` | **Partly.** The arithmetic is exact, and v12 wins on 20/20 chunks | The baseline is pathological. Gemma-3-27B-it scores 8.43 under the standard protocol. The same recipe on Qwen2.5-7B-IT went from 7.25 to 9.68 (worse). No fine-tune-only control was run | Not compared | OVERCLAIM | No (v12 weights are not public) | — |
| C09 | v12 vs plain Q3_K_M: ~23–26× lower PPL and better fold-KL; the plain quant is 14–32% faster | `CLC/docs/analysis/SWAP_COMPARISON_2026-07-18.md:24-37,74-95` | **Partly.** The true ratio is 17–18× (the script averaged running PPL). The saving is 1.11 GB (8.4%), not 1.95 GB. Speed has n=1 per cell under contention | Stock imatrix UD-IQ3_S (10.51 GiB) and UD-IQ3_XXS (10.63 GiB), unpruned and about 7% smaller than v12, never scored | Not compared | OVERCLAIM | Yes (public quants) | — |
| C10 | CLR KV allocation gives "40× less degradation than uniform"; 2.4-bit *improves* PPL; "not a measurement artifact" | KV `paper.tex:75,158,487,603`; `README.md:64,90` | **Partly.** Table 1 matches the JSON. The 40× is 0.080/0.002. The "2.43-bit" config stores 3.29 bits (3.47 with norms). The ablation table has no data | The project's own uniform 4-bit scores −0.0327, better than every CLR config. TurboQuant is "quality-neutral at 3.5 bits". KVTuner is prior art | **No**, except at 2.0 bits: 32.7% less degradation, which survives the bit correction | OVERCLAIM | Yes | — |
| C11 | README table: Qwen3-8B +3%, REAP +10%, 27B +65%; "no cherry-picking" | `README.md:9-14,311-319` | **Partly.** Qwen3-8B is **+40.4%**, 27B is **+94.2%**, REAP is +9.9% (matches) | Stock Q3_K_M of Qwen3-8B is 4.12 GB. Published costs: Llama-3-8B Q3_K_M +0.077–0.100 nat; Qwen3-8B GPTQ-4 +0.025 nat. CLR at ~3.5–3.8 GB costs +0.32–0.34 nat | Not compared (indirect evidence says it loses) | OVERCLAIM | Yes | — |
| C12 | Patent: τ validated at 95–100% across 7 families (per-family table) | `ROOT/papers/patents/coherence_guided_compression/provisional_patent.md:87,223-235` | **Partly.** No row matches an artifact; only the 5 real checkpoints reproduce | Random pick with the same protection: .925/.994/.952/.978/.999 | Ties | OVERCLAIM | Yes | — |
| C13 | Patent, Qwen3-8B: PPL 7.82 → 7.81, MMLU 72.1 → 72.3, KV 1.0 → 0.15 MB/token, context 48K → 2.6M | patent `:577-584` | **No.** No MMLU run exists. Every Qwen3-8B artifact shows a loss of +0.164 to +0.636 nat | GPTQ-4 on Qwen3-8B: +0.025 nat, MMLU 74.7 → 73.4 | Not compared | UNSUPPORTED | Yes | — |
| C14 | KV allocation validated across 7 families with zero per-family tuning | `README.md:117-131`; `paper.tex:84-85,514-541` | **Partly.** Only 3 Qwen-lineage models have data. The committed 27B JSON gives +0.0138, failing the ≤0.01 bar; REAP gives +0.047. The rule was withdrawn from the library on 2026-04-16 | TurboQuant (data-oblivious); own uniform 4-bit; llama.cpp q8_0/q4_0 K/V | Not compared | OVERCLAIM | Yes | — |
| C15 | τ is "derived from BKT criticality… not fitted — derived" | `README.md:5,137-145`; `CORE_PHYSICS.md:29-35` | **Partly.** The arithmetic 0.679·√2 = 0.96025 reproduces, but precision is flat for any c from 0 to 3 | A plain 1σ cut (c = 1.0) gives .935/.984/.957/.996/1.000, against .956/.984/.957/.996/1.000 at 0.96 | Ties | OVERCLAIM | Yes | — |
| C16 | Fold-aware training cuts KL by 42–62%; "~5.1× KV compression"; "quality-neutral" | `FOLD_AWARE_TRAINING_POC_2026-07-11.md:87-129`; `NOVELTY_MAP:19,109,119` | **Partly.** The 42–62% is exact. The "5.1×" is a KL ratio taken from the best of 6 cells. Post-training KL is measured against a reference that the LoRA also moved | Sinks plus window with the same LoRA recipe, never run. For scale, q4_0 KV has mean KLD 0.0365; the best fold cell has median KL 0.60 nat | Not compared | OVERCLAIM (as restated); single-setting in the POC doc | Yes (Qwen3-0.6B) | — |
| C17 | Fold is "MEASURED-universal across 5 dense RoPE families" | `FOLD_CROSS_ARCH_2026-07-11.md:20-37,235-242` | **Partly.** The correctness gate runs at T = 200 < W = 256, so nothing is folded. Fold is 1.67–4.55× *slower* in wall-clock | Stock fused SDPA; bounded caches at ~262 cells, never run | Not compared | OVERCLAIM | Yes | — |
| C18 | No cheap probe detects fragility (AUC 0.6167 against a 0.75 bar); knife-edge 0/6 at every g; "detection ≡ shadow decode" | `GEOMETRIC_STANDING:56,59,213-243,545-548`; knife-edge paper | **Partly.** The AUC, the Spearman and the 0/6 are exact | Free max-softmax confidence scores AUC 0.742 (its CI overlaps the probe's). No quantization, eviction, random-merge or g = 1 identity control | No | MEASURED-SINGLE-SETTING (the generalization is unsupported) | Yes for the public model; the harness is internal | **Upheld**, with corrections: the dose was the *entire 16K context of one of 10 global KV heads* merged, not "7.5% of rows"; the margin figures disagree between runs |

**Reading the scorecard**
- **Reproduction.** 16 of 18 claims partly reproduce: the raw numbers usually come back exactly and the interpretation fails. Two do not reproduce at all (C04, C13).
- **Tiers.** 15 are OVERCLAIM, 1 is UNSUPPORTED, and 2 are MEASURED-SINGLE-SETTING (C01, C18).
- **Checkability.** The externally checkable claims are almost all the ones that fail. That is a reputational risk as well as a scientific one.
- **Lower-weight claims C19–C33** were not verified. Appendix A gives their status where the program's own audit or a quick read speaks to them.

---

## 3. What holds, what does not, and where public documents outrun the self-audit

### 3.1 What genuinely holds

1. **Fold-KV is solid engineering within its scope** (C01).
   - What it is: a llama.cpp fork (branch `fold-kv`, 37 commits over master) with a bounded live cache.
   - Measured in the post-fix ladder log:
     - Decode speed: 44.58 t/s at 131k and 44.73 t/s at 524k.
     - Peak RSS: 13.19–13.26 GB from 131k to 1M.
     - Live cells: exactly 256 + log₂(T/256) at every rung.
   - Short contexts: T ≤ W is byte-identical to stock by construction (reported via `cmp`).
   - The docs are candid about GPU contention, the missing clean 1M point, RoPE precision risk, and the fact that the O(log T) architecture itself is "incremental" (`NOVELTY_MAP:40,127`).
2. **Exact-recall unfold works at short depth.**
   - On the E2B prototype, fold alone recovers 0/36 needles and fold+unfold recovers 36/36 at ≤13.6k tokens.
   - On the current 26B build, v12 unfold scores 9/9 exact, equal to stock's 9/9 (raw JSONL recount, `SP/c07/c07_out.txt`).
   - This is real parity in a single setting (one fixed needle, depth ≤ ~7k).
3. **The fold-aware training numbers reproduce exactly** from `CLC/docs/analysis/fold_aware_finetune_results_2026-07-11.json` (42–62% median-KL cut). They cleared a pre-registered 25% bar, and the POC doc reports the +5.7% PPL cost itself.
4. **One genuine CLR KV advantage exists.** At 2.0 nominal bits, CLR allocation gives +0.0546 nat against +0.0811 for uniform, i.e. 32.7% less degradation. It survives the bit correction (2.93 vs 3.00 true bits).
   - It rests on one draw of 1,016 tokens.
   - The README itself states it as "CLR 33% better than uniform" (`CLC/README.md:115`). That wording is honest; the paper's "40×" is not.
5. **Other numbers that check out:**
   - REAP-25B at +9.9% matches `CLC/results/reap_25b_full.json`.
   - The five dead-head precision numbers recompute exactly from the shipped per-head JSONs.
6. **Clean negative results, reported against interest.** These are the most credible documents in the corpus:
   - The pre-registered KD-vs-geometry test found geometry ties KD (arm 3) or loses (+0.0277 nat, sign-consistent over 2 seeds), and the doc reports the power-gate failure as INCONCLUSIVE instead of spinning it (`CLC/docs/analysis/KD_VS_GEOMETRY_2026-07-17.md:40-60`).
   - The knife-edge result did not transfer to Qwen3 (0 flips, KL ≤ 0.006), and the program reported that, although the Qwen3 dose (1.021×) was not matched.
   - The knowledge-damage audit found that the flagship compressed model can no longer complete "The Kuramoto model, introduced by Yoshiki Kuramoto in 1975, describes" (`KNOWLEDGE_DAMAGE_AUDIT_2026-07-17.md:1-20`).
   - SWAP's own conclusion is "do not present either as an unqualified upgrade".
   - The novelty map admits "The headline concept is not the novelty" and lists four components as prior-art-covered (`NOVELTY_MAP:127-129`).
7. **The self-audit is mostly right.**
   - `GEOMETRIC_STANDING_2026-07-08.md` demotions D1–D4 are all correct.
   - D3 caught a verification false positive: the "794/272/209" ratios matched only as coincidental substrings.
   - S14, S16 and S17 are honestly tiered.
   - `COMPRESSION_STACK_SPEC_2026-07-08.md:64-70` says plainly that the repair "is NOT backprop-free".
   - The publication copy of the pruning paper states the base-rate problem in its own words: "individual ablation precision alone does not distinguish the derived threshold from random selection" (`ROOT/papers/publication/coherence_guided_transformer_pruning/paper.tex:534-569`).
8. **Shipped raw data made every check in this report possible.** This covers the per-head ablation JSONs, per-chunk CE, llama-perplexity stdout tails and gate JSONLs. It is a real strength and worth keeping.
9. **No fabrication in the prior-art and fold-doc references I checked.**
   - The spot-checked prior-art IDs are real and correctly described: MomentKV 2606.01563 and Expected Attention 2510.00636.
   - `FOLD_FIREPATH_FIX` and `FOLD_LLAMACPP_PORT_U2`, which are cited but missing from the working tree, exist in commit `ce5521620` on `archive/compression-research-20260827`. They are not fabricated.

### 3.2 What does not hold

1. **Every claim that comes from the oscillator lens ties or loses once a matched control is added.** This is the same pattern your side chat described for the substrate series.
   - τ_death ties random selection and activation-norm ranking (C03, C12). It is indistinguishable from a plain 1σ random-cosine cut (C15).
   - Coherence-guided KV allocation loses to uniform 4-bit, and the library retired the rule on 2026-04-16 (C10, C14).
   - Geometric distillation ties or loses to KD (C29).
   - The post-July physics-derived unfold selectors failed transfer once the relation-oracle pool was removed (companion review §2.2: R37.2 and R45).
2. **The weight-compression headline does not survive its own JSONs** (C11, C13).
   - Qwen3-8B is +40.4%, not +3%. The tree holds seven other Qwen3-8B figures, from +6.3% to +89%, and none is near +3%.
   - Qwen3.5-27B is +94.2%, not +65%, and its channel stage errored.
   - Per byte, the measured CLR points (+0.32–0.34 nat at 3.5–3.8 GB) are worse than published stock 3-bit and 4-bit quants (+0.025–0.18 nat). That comparison is indirect, because the eval protocols differ, and Qwen3 is known to be sensitive at 3 bits (AWQ-3 costs 1.04 nat, `SP/computed.txt` §C).
   - The weight stage is itself mostly GPTQ: `n_gptq` 216 of 252 layers in `CLC/results/qwen3_8b_full_pipeline.json`.
3. **"Zero training" is false for the one result that looked like a win** (C04, C08).
   - v12's "beyond baseline" PPL came from 420 Adam steps on next-token CE over 30 self-distilled samples.
   - It was measured against a pathological baseline: an IT model scored on raw WikiText, with BOS only on chunk 1 (PPL 275.67, against 8.43 for a Gemma-family IT model under the standard protocol).
   - The same recipe made Qwen2.5-7B-IT worse.
4. **The KV and context claims rest on bookkeeping errors** (C05, C10, C13, C14).
   - A residual V code that goes uncounted.
   - An fp16/fp16 baseline.
   - All 64 layers counted for a hybrid model that has 16 full-attention layers.
   - Contexts that exceed each model's position limit.
   - A patent table that implies 302–390 GB of KV fitting in 64 GB.
5. **The Fold-KV comparisons are with stock only** (C01, C02, C07, C17).
   - Quality has not been measured on prose.
   - The "stock ceiling" is mislabelled.
   - The 1M "~44" was measured at 18.55 t/s.
   - The rungs above 262,144 tokens are outside Gemma-4's trained position range: `max_position_embeddings` is 262,144 in the HF config copy at `SP/gemma4_26b_a4b_config.json`.
6. **The core novelty premise is false** (C06). RetroInfer (2505.02922) already keeps a lossy summary and exact retrieved rows for the same tokens at the same time, and excludes the retrieved clusters from the estimate. The shipped fold default behaves the same way: it suppresses any bin that holds an unfolded row.
7. **The self-audit's two highest promotions are the two this review weakens most.**
   - **S3.** It keeps "95–100% precision, 6 architectures… the measurement stands" as "the ONLY cross-model result" (`GEOMETRIC_STANDING:44`). Only 5 ablation JSONs exist, and the precision equals the base rate. What stands is a measurement of the base rate, not of the threshold.
   - **P1/S15.** It promotes deep capture to MEASURED-CONFIRMED (`GEOMETRIC_STANDING:65-71`) on n = 26.
     - The AUC bootstrap CI is [0.32, 0.89]. The design would report REFUTED 27% of the time even if the true AUC were 0.80 (`SP/c18_outputs.txt`).
     - It names s9 as the most-damaged sample, but s14 is (KL 16.88 vs 16.23).
     - The knife-edge paper misreads the dose as "1.08× on one head" (C18 challenge).
   - The self-audit is honest. It is not a ceiling on skepticism.

### 3.3 Where public and strategic documents outrun the program's own tiers

The investor package makes **no** compression claims. All of its markdown dates from Nov–Dec 2025, before the March 2026 compression work. A grep for transformer, gemma, qwen, quantization, pruning and KV cache over its markdown returns nothing. The overreach sits in the documents below.

| Public or strategic statement | Location | Program's own tier or the contrary artifact |
|---|---|---|
| "no fitted parameters"; "That is what physics transferring looks like, as opposed to a heuristic being re-tuned" | Explorable `02-dead-heads.html:7,74-76`. On `origin/main` of `project-89/coherence-lattice-alpha` (commit `20e50e0`, 2026-08-19); canonical URL `lattice.project89.org` | D1 demotes the physics label to HYPOTHESIS. `CALIBRATION_AUDIT_2026-07-06.md:58` says "FOLK (mislabeled)… a random-cosine null baseline". The publication paper (`:534-569`) says precision "does not distinguish the derived threshold from random selection" |
| "derived from BKT… criticality… zero recalibration"; "Compress any HuggingFace transformer with zero training" | `CLC/README.md:3,5` | D1. `COMPRESSION_STACK_SPEC:64-70` says the repair "is NOT backprop-free" |
| "confirmed quantitative predictions… 95.2–100%… rank-2 projection at logit cosine 1.0000" | `ROOT/papers/publication/general_theory_intelligence_consciousness/GENERAL_THEORY.md:22` | No base-rate caveat. S7 scopes the rank-2 result to "GPT-2 only, layer 11 only". To its credit, the paragraph does keep the mechanism reading as hypothesis |
| "physics-native operations alone, with zero supervised fine-tuning"; "6.34× better than uncompressed" | `CLC/MASTER.md:51-61` | `COMPRESSION_STACK_SPEC:64-70`. The v12 `run.log` shows 3 × 140 Adam steps on q/k/v/o_proj |
| "≈10× on the governed heads today… with fidelity guaranteed by the gate" | `CLC/THE_GEOMETRY_OF_INTELLIGENCE_2026-07-07.md:311-313` | S16 marks this DESIGN: the 4× is imported, and the governed heads amount to 1.015× globally. S17's scenarios are UNRUN. P1 and D4 refute the gate |
| O(log T) context as "a commodity-hardware property" | `THE_GEOMETRY:413-414` | `PUBLICATION_MAP_2026-08-13.md` §U1 gates the fold paper. Quality is unmeasured above ~31k, and 1M decode measured 18.55 t/s |
| "40× less quality degradation"; "This is not a measurement artifact"; ablation table | `CLC/papers/kv_compression/paper.tex:75,487,590-603` | The project's own JSON shows uniform 4-bit better than CLR. The ablation has no artifact. `NOVELTY_MAP:44` rates mixed-bit KV "prior-art-covered". The TurboQuant bibitem (`:900-904`) lists the wrong co-authors and title; the real paper is Zandieh, Daliri, Hadian and Mirrokni (arXiv 2504.19874, checked against the arXiv API) |
| "~5.1× KV compression"; "quality-neutral" | `NOVELTY_MAP:19,109,119` | The POC doc's 5.1× is a KL ratio. Post-training KL is still 0.60–1.95 nat |
| "nobody maintains both representations concurrently" | `NOVELTY_MAP:15-17` | Contradicted by RetroInfer, SpeCache and NSA, none of which the corpus cites |
| 7-family precision table; Qwen3-8B PPL/MMLU row; "158×… no degradation" | `ROOT/papers/patents/coherence_guided_compression/provisional_patent.md:87,223-235,577-584,670` | No artifact for any of them. The 27B JSON shows +94% |
| "stock ceiling 6/9"; "flat decode + flat memory to 1M"; KL band "on natural text" | `CLC/FOLD_RUNTIME_README.md:163-216` | Every measured v12 stock run on that grid scores 9/9. 1M decode measured 18.55 t/s. The band was measured on a table of contents |

### 3.4 Corrections to make before anyone outside looks

These are listed in order of exposure.

1. **Fix the public dead-head page.**
   - Replace the "physics transferring" paragraph with the base-rate table that the publication paper already contains.
   - Add the activation-norm baseline, and note that removing the dead set jointly costs +0.87 to +2.84 nats.
2. **Rewrite the README headline.**
   - Take the numbers straight from the JSONs.
   - Drop "zero training", "derived from BKT" and "beats uniform 4-bit".
   - Label the context table as fp16 arithmetic and add a stock Q4_K_M + q8_0/q4_0 KV row.
3. **Do not submit the KV paper as written.**
   - Withdraw "40×" and the ablation table.
   - Fix the bit accounting and the TurboQuant citation.
   - Cite KVTuner.
4. **Do not file the CLR provisional as written.** Remove the 7-family table, the Qwen3-8B PPL/MMLU row, "no degradation" and "158×". Counsel decides the rest.
5. **Withdraw three statements in MASTER and CORE_PHYSICS:** "6.34× better", "zero supervised fine-tuning" and "empirical proof that intelligence IS coupling-manifold geometry".
6. **Correct `FOLD_RUNTIME_README`:**
   - stock scored 9/9, not 6/9;
   - the KL band was measured on a table of contents;
   - the 1M rung decoded at 18.55 t/s;
   - the stock column's provenance;
   - Gemma-4's 262,144-token position limit.
7. **Correct `NOVELTY_MAP` before it informs any filing:**
   - 5.1× is a KL ratio, not compression;
   - the "both representations" premise is false;
   - add RetroInfer, SpeCache and NSA;
   - the "adversarially-verified… dossier" its footer cites is not on disk.

---

## 4. The single most externally checkable result, and the benchmark that would confirm it

### 4.1 Which result

**The result that outsiders can already check is the dead-head threshold.** It is on the explorable repo, it uses public models, and its per-head JSONs are shipped. A skeptic can reproduce it in an afternoon, and in effect this review already has: it ties random selection.

The fix is the three tests `C03` names:
- joint-removal loss curves against random, activation-norm and Michel et al. (arXiv 1905.10650) at matched k;
- ground truth scored on held-out tokens rather than on the calibration tokens;
- needle and RULER checks after pruning, because retrieval heads are under 5% of heads (arXiv 2404.15574).

Treat this as damage control, not as the flagship.

**The single result worth an outside-grade benchmark is Fold-KV on the unmodified public Gemma-4-26B-A4B-it.** Stated neutrally: a bounded live cache of W exact recent rows plus ~log₂(T/W) summary bins, with optional exact-row unfold from a host store, keeps quality and recall at long context while decode cost stays flat.

Why this one:
- It runs on public weights. The `base26b` arm already exists in the gate and SWAP runs.
- It uses standard llama.cpp tooling.
- Public suites and published baselines exist for every part of the claim.
- The program's own novelty map ranks it first.
- Its reproduced core (flat decode and memory) is real.

Two caveats before anyone reads a win as a win.

- **The memory stakes on this model are small.** Only 5 of 30 layers keep a growing cache.
  - At the model's 262,144-token maximum, stock global-layer KV costs 5.0 GiB at f16, or 2.66 GiB at q8_0 (`SP/computed.txt` §I, K and V stored separately).
  - A dense model with the same shape would need 60 GiB.
  - On Gemma-4 the product case is therefore **decode speed**, not memory.
  - A general claim needs a dense-model replication (Phase B below). The shipped runtime currently refuses dense models (`FOLD_RUNTIME_README.md:356`).
- **A Fold-KV win would not test the oscillator lens.** Section 6 explains why.

The companion review proposes the same comparison for the post-July PyTorch series on Gemma-4-E2B (R3), with the same decision rules. I recommend one preregistration: E2B as the development set, 26B as the confirmation set.

### 4.2 Minimal outside-grade benchmark

This can run privately. It discloses nothing; only publication starts the patent clock.

**Model**
- `google/gemma-4-26B-A4B-it`, unmodified. Pin the HF revision and record the GGUF sha256.
- Q8_0 GGUF (25.02 GiB in the unsloth listing, `SP/computed.txt` §J), so that weight-quantization noise does not confound fold error.
- No v12 or CLR weights. They carry knowledge damage and a broken raw-text baseline.
- Chat template on, BOS on every sequence.

**Context lengths**
- 32K and 128K for quality.
- 8K, 32K, 128K and 256K for speed and memory.
- Nothing past 262,144 without a declared RoPE-scaling method.

**Data** (all public, and none of it the Moby Dick front matter or the fixed `BLUE-7391` needle)

| Suite | What to run | Why |
|---|---|---|
| RULER (arXiv 2404.06654) | NIAH multi-key, NIAH multi-value, variable tracking, QA. 25 instances per task per length, needles randomized from seeds that are disjoint from the dev seeds | Recall past the window: the test the fold has never faced |
| PG-19 test books, headers and ToC stripped | Teacher-forced NLL, KL(full ‖ arm) and same-top-1 on the last 1,024 tokens of 20 books at 32K and 128K | Streaming quality on prose |
| Multi-turn reuse (SCBench-style, arXiv 2412.10319) | 3 questions against one cache, 25 instances at 32K | Query-agnostic retention. Bounded caches are known to fail here |

**Arms**
- Budgets are per full-attention layer. The 25 SWA layers stay stock and identical in every arm.
- "Cells" means live KV rows read per decode step.
- *b(T)* is the fold's bin count at context T, and *k* is the fold's unfold budget.

| Arm | Definition | What it isolates |
|---|---|---|
| A0 | Stock full KV, f16, `swa_full=false`, FA on, `-b 2048` | Quality ceiling and the speed reference |
| A1 | Stock full KV at `-ctk/-ctv q8_0` | Cheap standard alternative |
| B1 | Window only: the last W + b(T) rows | Does summary content matter at all? |
| B2 | StreamingLLM (arXiv 2309.17453): 4 sinks + the last W + b(T) − 4 rows | **Do the bins beat a sink?** |
| B3 (recommended) | SnapKV (arXiv 2404.14469) at the same cell count, run both query-aware and with compression before the question | Published eviction at equal budget |
| B4 | Sinks + window + host store of all evicted rows + top-k exact rows by key similarity, with no bins | **Does the dual representation beat retrieval alone?** (Quest / RetroInfer family) |
| F1 | Fold floor: W = 256 + bins, no unfold | The method without recall |
| F2 | Fold + unfold, shipped config | The method |

**Matching rules**
- B1, B2, B3 and F1 read the same number of cells.
- B4 and F2 add the same k.
- Host bytes are equal between B4 and F2, and are reported. That includes any index, since the f32 cosine index is ~20 KiB/token per C06.
- B1, B2 and B4 need only small changes to the existing fork: masking the bins and pinning 4 sink rows. That is why this benchmark is minimal. B3 is the only arm that needs a new method implemented.

**Freezing**
- Choose W, τ, span and the trigger on a development set only: E2B plus RULER seed 0 at 16K, and 5 PG-19 books.
- Freeze them before any test instance is scored. The current τ and span were tuned on v12 (C07 scope).

**Metrics**
- RULER accuracy per task and on average.
- PG-19 ΔNLL against A0, with mean and median KL.
- Same-top-1 %.
- Neutral harm: F2 against A0 on PG-19 with no needle.
- Decode t/s: median of 5 × 256 greedy tokens, arms interleaved, machine otherwise idle.
- Prefill time, peak RSS and host-store bytes.

**Statistics**
- Pair by instance and cluster-bootstrap by document (10,000 resamples).
- Report 95% CIs.
- Apply a Holm correction across the three primary hypotheses.
- Decoding is greedy; seed variation enters only through instance generation.

**Pre-registered decisions**

| Hypothesis | Test | If it fails |
|---|---|---|
| **H1: bins** | F1 − B2 on RULER average and on PG-19 ΔNLL, at both 32K and 128K. CI must exclude 0 in the fold's favour. F1 must also beat B1 | The O(log T) bins add nothing over a sink. This fits the program's own finding that bin mass is query-independent (`UNFOLD_TRIGGER_VIABILITY`, per C02) |
| **H2: dual representation** | F2 − B4 on NIAH multi-key, NIAH multi-value and QA at 32K and 128K, at equal k and equal host bytes. CI must exclude 0 | The claimed mechanism has no measured quality advantage over retrieval alone |
| **H3: speed** | F1 decode ≥ 1.2× A0 at 128K and 256K over 5 repeats. B2 is reported as the expected tie | Flat cost is not a differentiator on this model |

**Compute** (an estimate derived from existing logs, not measured per arm)
- Prefill rate: the 1M ladder prefill took 2,388–3,044 s, i.e. 345–439 t/s. That puts a 128K prefill at 5.0–6.3 min and a 32K prefill at 1.2–1.6 min per instance per arm.
- RULER: 100 instances per length × 8 arms comes to ~85–105 machine-hours.
- PG-19 adds ~17–21 h, and the speed runs ~5–10 h.
- Total: **~110–140 h, about 5–6 days on the one M1 Max 64 GB**. Stock A0 prefill at 128K may be slower than fold's, which is untested.
- Quality arms could move to a rented 80 GB GPU. Speed arms must stay on one fixed machine for every arm.
- Optional external sanity check on stock Apple-silicon decode speed for this model family: the third-party MLX speed track at `ROOT/mlxfast-gemma4-26b-a4b`, a clean clone with no local results.

**Deliverable for later outside reproduction** (after filing): the pinned model revision, GGUF hashes, the harness commit, instance seeds, and raw per-instance outputs for every arm.

**Phase B** (needed before any general claim): repeat H1 and H2 on one dense long-context model, for example Llama-3.1-8B-Instruct (128K native). Use the PyTorch prototype and an existing open implementation of the published baselines; check which methods it covers before relying on it. The dense model is where a bounded cache actually saves memory.

**What each outcome means**
- H1 and H2 both pass: a genuine, externally checkable KV-cache contribution, publishable after filing.
- H1 fails and H2 passes: the value lies in the retrieval path, and the bins are decoration.
- Both fail: the fold is a well-engineered bounded cache with no quality edge over published methods.

Nothing in this plan tests the oscillator lens.

---

## 5. Novelty vs prior art for Fold-KV (families only)

**This is triage, not legal advice.** The program has a real patent-sequencing constraint. `FOLD_RUNTIME_README.md:3-14` and `PUBLICATION_MAP_2026-08-13.md` §U1 both say that no public disclosure may happen before provisionals are filed, and the Fold material stays internal until counsel clears it. Only published method names were used in outside lookups.

| Published family (examples, arXiv IDs checked) | What Fold-KV shares with it | Distinct? |
|---|---|---|
| Attention sinks + recency window: StreamingLLM 2309.17453 | Exact 256-row ring; flat cost | No |
| Token/KV merging with size-weighted logits: ToMe "proportional attention" 2210.09461 (log s bias); CaM; KVMerger | Mean-key bins read with a log-mass term. The Jensen underweighting of such cells is known: Ramsauer 2008.02217's log-sum-exp energy, and RetroInfer applies Jensen explicitly | No |
| Logarithmic / multi-resolution memory: Log-Linear Attention 2506.04761 (power-of-two Fenwick segments, trained); MRA 2207.10284; DGIM exponential histograms | O(log T) binary-counter bin layout | No. The program's own verdict is "incremental… bolted together" (`NOVELTY_MAP:40,127`) |
| Moment/statistic summaries of evicted KV: MomentKV 2606.01563; Expected Attention 2510.00636 | Per-bin moments; second-order logit correction (C3-L) | Narrow at most: exact within-bin RoPE conjugation of the second-cumulant term. The program rates this "incremental" (`NOVELTY_MAP:39`). Its own verdict: unconditional C3-L was net worse than floor on dense models, and the gated version needs a tuned threshold and still misses on 3 of 12 cells (`CLC/docs/analysis/FOLD_C3L_GATED_2026-07-11.md:190-221`) |
| Offload full KV and retrieve exact rows: Quest 2406.10774; InfLLM 2402.04617; RetrievalAttention 2409.10516; ShadowKV 2410.21465 | Host store plus top-k exact recall (unfold) | No |
| **Approximate and exact representations of the same tokens at once:** RetroInfer 2505.02922; SpeCache 2503.16163 | The "dual representation" (details below) | **The premise "nobody does this" is false.** See below for what may remain |
| Trained compress + select + window: NSA 2502.11089. Train-for-compressibility: KV-CAT and ForesightKV (named in `NOVELTY_MAP:36`, IDs not checked here) | Three-branch composition; fold-aware distillation | Possibly the differentiable parallel-fold surrogate. The evidence is one 0.6B model with a moved reference (C16) |
| Per-layer mixed-bit KV and rotation quantizers: KVTuner 2502.04420; KVQuant 2401.18079; TurboQuant 2504.19874; QuaRot 2404.00456 | CLR KV allocation, RR rotation | No. The program's own map marks these prior-art-covered (`NOVELTY_MAP:44-45`) |

**Detail on the dual-representation row**
- RetroInfer keeps cluster centroids × size plus summed values, estimates the non-retrieved clusters from them (its Eq. 2), and retrieves exact KV from CPU for the top clusters. The exact clusters leave the estimate (`SP/papers/2505.02922.txt:499-560`).
- SpeCache keeps a low-bit copy of all KV in VRAM and swaps in fetched 16-bit top-k rows (`SP/papers/2503.16163.txt:55-91`).
- The shared element is a lossy summary and exact rows for the same tokens, used together. Fold-KV's *shipped default* suppresses any bin that holds an unfolded row (`llama-kv-cache-fold.cpp:974-993`, per C06), which is the RetroInfer-style resolution.

**What may still be distinct** (narrow; each needs a measured benefit before it is worth a claim)
1. **An exact per-row monoid inverse** (subtract-to-unfold, re-add-to-refold) inside *position-deterministic power-of-two* bins.
   - It is not what ships by default.
   - The archived U2 report shows the no-suppression variant scoring 6/9–7/9.
   - Its benefit over whole-bin exclusion has never been measured.
   - H2 in §4.2 would measure part of this.
2. **Exact RoPE conjugation** for a second-cumulant correction to a *summarized bin's* logit. Expected Attention uses the same identity, but query-side and for pruning.
3. **The differentiable parallel-fold distillation surrogate**, as distinct from RL-through-eviction.

**Sequencing flags for counsel**
- **The dead-head skip may already be disclosed.** It is on the novelty map's filing list (`NOVELTY_MAP:62`, item 4). But the τ formula, the constant and the precision claim are already in the explorable repo's `origin/main` (commit `20e50e0`, 2026-08-19), whose pages carry the canonical URL `lattice.project89.org`. I did not check whether that repo or site is publicly reachable. If it is, that component is already disclosed.
- **The explorable does not describe Fold-KV.** A grep of its tree found only a "KV cache" row in the oscillator identity table.
- **Any fold filing should cite RetroInfer, SpeCache and NSA** as closest prior art and must not rely on the "nobody maintains both representations" language.
- **The CLR provisional draft contains results with no artifact** (C12, C13). It should not be filed in that form.
- **A private benchmark is not a disclosure.** Running published baselines in a private repo is not one either.

---

## 6. The transformer-as-oscillator lens and the Living Mind thesis

**Short answer: they are independent lines.** No compression result bears on the thesis, and the lens as a scientific claim has not yet been tested.

1. **The program's own architecture already says so.**
   - `FND/program/architecture/living_mind.json` (LM-ARCH-V3) sets these global invariants:
     - "Scale invariance, substrate invariance, **transformer oscillator identity** and resource advantage remain frontier claims until their own transfer verdicts pass."
     - "Every positive beats the strongest preregistered null under symmetric selection budget."
     - "Coherence is credited only by intervention against spectrum, time-constant, capacity, EBM and recurrent nulls."
   - Its THESIS-TRANSFORMER boundary reads: "Geometric resemblance is not mechanistic identity without held-out dynamics and interventions."
   - The claim record `FND/program/claims/XFER-OSCILLATOR-IDENTIFICATION.json` (status `frontier`) names its strongest falsifier: "Matched generic low-rank/kernel/SSM models equal or beat the oscillator model on held-out trajectories and interventions."
   - Its next obligation is "Pre-register one layer-evolution and one causal-ablation prediction with matched alternative models."
   - `XFER-COMPRESSION-GEOMETRY` states that it "does not import [the compression mine's] prose as Foundation truth".
2. **No compression experiment is a test of oscillator identity.**
   - Every compression result asks whether a heuristic *derived from* the lens compresses well. None fits an oscillator dynamical model and compares it with matched low-rank or state-space alternatives on held-out layer evolution.
   - The strongest-sounding lens result, rank-2 projection at logit cosine 1.0000 (S7: GPT-2, layer 11 only), is generic low-rank structure. That is exactly the alternative the falsifier names, so it cannot separate the two readings.
3. **The lens-derived heuristics that met a control tied or lost** (§3.2 item 1). This is evidence against the lens *as a source of better methods*. It is not evidence against the lens as a description, which remains untested.
4. **The published theory that licenses the lens concerns a different axis.**
   - Geshkovski et al. (arXiv 2312.10794 §7) show that in stylized models, tokens evolving over *depth* follow Kuramoto dynamics exactly at d = 2, β = 0.
   - Fold-KV operates over *sequence position* in the cache.
   - The published attention-as-oscillator language model (arXiv 2606.11585) is trained from scratch at 1–5M parameters and comes within ~0.01–0.02 bits of a standard transformer (`SP/baselines.md` §5).
   - Even a decisive Fold-KV win would therefore say nothing about oscillator identity.
5. **The side chat's win condition (local, continual, low-energy learning) is untouched by compression.**
   - Compression acts on models trained by backprop.
   - The one "beyond baseline" result was produced by backprop (C04).
   - The program's own spec says equilibrium propagation "never applies" to a frozen, directed transformer (`COMPRESSION_STACK_SPEC:64-66`).
   - So the compression line's success or failure does not move the thesis. What it does affect is the program's *credibility*: overclaims on the public dead-head page sit next to the Living Mind material and will be read as the same program.
6. **The one descriptive bridge runs through memory, not oscillation.**
   - The companion review found that in R46–R48 the same retrieved fact helps in one arrangement of the context and hurts in another. That fits receiver-conditioned memory, but it is a spent-bank observation, not a test.
   - Living Mind's ARCHIVE-3 rung ("Consolidation preserves utility over a lifelong stream"; nulls "unbounded archive" and "recent-only"; status `open`, `synthesis_only`) uses exactly the nulls of arms A0 and B1/B2 in §4.2.
   - The Fold-KV benchmark therefore doubles as an ARCHIVE-3-style test on a transformer host. Attach it there with an honest tier. Do not attach it to the oscillator claim.
7. **What *would* bear on the thesis** is the ledger's own obligation, run once and pre-registered:
   - On GPT-2 and Qwen2.5-0.5B, fit a Kuramoto/Lohe layer map on training layers and prompts.
   - Compare it, at a matched parameter budget, with a linear low-rank map, a kernel regressor and a small linear state-space or DMD model.
   - Score all of them on held-out layer evolution *and* on predicting the effect of real head ablations applied to the transformer.
   - By my rough estimate that is a few GPU-days, and it is the only experiment that tests the lens rather than borrowing its vocabulary.

---

## Appendix A: lower-weight claims not verified by this review

| # | Claim | Status |
|---|---|---|
| C19 | "≈10× on governed heads… fidelity guaranteed by the gate" (`THE_GEOMETRY:311-313`, opened) | The program's own S16 marks it DESIGN (4× imported, 1.015× global) and S17 UNRUN, and P1/D4 refute the gate. The public-facing text was never updated |
| C20 | Compressibility is a phase diagram | S10 marks it "MEASURED (Gemma4-26B) — sound", but it rests on one model and one 16K context. Not verified here |
| C21 | Rank-2 logit cosine 1.0000, "384× with exactly zero loss" | S7: GPT-2 only, layer 11 only. The inventory notes (`SP/notes_02_inventory_findings.md`, source not re-opened) record one 2-sentence calibration string, 3 prompts and last-token cosine |
| C22 | README comparison table: GPTQ +5–10%, llama.cpp Q4_K_M +5–8% at 4-bit (`README.md:163-173`, opened) | Competitor costs are inflated. Published figures are Q4_K_M +2.4–2.8% on Llama-3-8B (`SP/computed.txt` §A) and GPTQ-4 +2.6% on Qwen3-8B (§C). CLR's own weight stage is 216/252 GPTQ layers |
| C23 | SpectralQuant 5× at ΔCE −0.017 | Not verified |
| C24 | 6 architectures, "9–18× wider than random" | Only 5 ablation JSONs exist (C12). Not verified further |
| C25 | K over V, 200–800× | The program's own D3: magnitude is prose-only |
| C26 | K_eff damage law, R² 0.9997 | Not verified |
| C27 | 82% MLP sparsity, 1.3–3× decode | `NOVELTY_MAP:46,129` says prior-art-covered (CATS). Not verified |
| C28 | Unfold-trigger study "rejects" H2O/StreamingLLM | Overstated. It shows the program's own bin mass is query-independent, which says nothing about H2O's accumulated scores on exact tokens. If anything it supports "the bins act as a sink" (C02) |
| C29 | Geometry transfer adds nothing beyond KD | Holds as a negative (`KD_VS_GEOMETRY:40-60`, `_V2:48-58`, opened). The primary result is INCONCLUSIVE by the power gate |
| C30 | Best-of-k lattice verifier: "TEST-TIME UTILITY CONFIRMED" (`BESTOFK_VERIFIER_2026-07-18.md:14-42`, opened) | Not verified. Its own table shows CONFOUND-ALONE at 0.556, so the lattice-specific gain is ~0.04 (0.597 − 0.556) with no CI of its own. One 0.6B model, one task cell, 72 problems |
| C31 | CLR-a9 repair causes v12's knowledge damage (`VETO_ATTRIBUTION_FINAL:8-28`, opened) | The measured negative holds. The triangle isolates "CLR pipeline vs quantization", not repair vs pruning: v12 also had its heads pruned ("conservative" tier) and 10% of channels removed (`run.log:4-5`) |
| C32 | Edge Law: transformers "must have" knife-edge states | D2: DERIVED-by-analogy |
| C33 | Channel and expert pruning figures | Not verified |

## Appendix B: verification log

**Re-opened or recomputed by me for this report**
- **README and pipeline JSONs:**
  - `CLC/README.md:1-20, 56-70, 84-118, 163-175`.
  - `CLC/results/{qwen3_8b_full_pipeline, opus_27b_full_pipeline, reap_25b_full}.json`. I recomputed 27.06/19.27 = 1.404, 22.26/11.46 = 1.942 and 30.75/27.99 = 1.099, and read `n_gptq` 216/252.
- **KV sweep:**
  - `CLC/results/kv_bit_sweep_qwen3_8b.json` (byte-identical to the paper copy by `cmp`).
  - `ROOT/scripts/kv_bit_sweep.py`: MPS/CPU device, seq_len 128, n_eval 8, and the residual V code for layers at ≤2 bits.
  - `SP/kv_effective_bits.py`.
- **KV paper:** `CLC/papers/kv_compression/paper.tex:75, 158, 586-604, 653, 820, 900-905`.
- **Dead heads:**
  - `ROOT/papers/publication/coherence_guided_transformer_pruning/paper.tex:534-570`.
  - `ROOT/papers/standalone/coherence_lattice_alpha/explorable/transformers/sections/02-dead-heads.html:7, 72-76`, plus that repo's git log, remote and branch containment, and a grep of its tree for fold terms.
- **Program self-audit and strategy documents:**
  - `CLC/GEOMETRIC_STANDING_2026-07-08.md:19-115`.
  - `CLC/THE_GEOMETRY_OF_INTELLIGENCE_2026-07-07.md:309-315, 411-415`.
  - `GENERAL_THEORY.md:20-24`; `PUBLICATION_MAP_2026-08-13.md:29-40`.
  - `CLC/docs/CALIBRATION_AUDIT_2026-07-06.md:58`; `COMPRESSION_STACK_SPEC_2026-07-08.md:64-70`; `CLC/MASTER.md:51-61`.
  - `NOVELTY_MAP_2026-07-11.md:10-62, 95-99, 125-139`.
- **Fold runtime:** `FOLD_RUNTIME_README.md:1-16, 160-216, 352-358`; `CLC/docs/analysis/FOLD_C3L_GATED_2026-07-11.md:190-228`.
- **Analysis documents:**
  - `KD_VS_GEOMETRY_2026-07-17.md:40-60` and `_V2_2026-07-18.md:48-58`.
  - `BESTOFK_VERIFIER_2026-07-18.md:14-42`.
  - `VETO_ATTRIBUTION_FINAL_2026-07-18.md:8-28`; `KNOWLEDGE_DAMAGE_AUDIT_2026-07-17.md:1-20`.
- **v12 repair:** `CLC/results/v12_gemma4_it_beyond_baseline/run.log:1-26, 128-136`; `CLC/clr_optimize/clr_optimize/shannon_recovery.py:950-966`.
- **Investor package:** file listing, dates and a keyword grep.
- **Model config:** `SP/gemma4_26b_a4b_config.json`. `max_position_embeddings` is 262144; 5 of 30 layers are full attention with 2 global KV heads × 512.
- **Foundation:**
  - `FND/program/architecture/living_mind.json`: north star, global invariants, `thesis_boundaries`, ARCHIVE-1/2/3.
  - `FND/program/claims/XFER-{OSCILLATOR-IDENTIFICATION, COMPRESSION-GEOMETRY, TEACHER-LATTICE}.json`.
  - `FND/generated/program_status.md:20-30`.
- **Prior art:**
  - `SP/papers/2505.02922.txt`: RetroInfer's zones, Eq. 2 and the Jensen bound.
  - `SP/papers/2503.16163.txt`: SpeCache's mechanism.
  - arXiv API check of 2504.19874 (TurboQuant: Zandieh, Daliri, Hadian, Mirrokni) and 2502.04420 (KVTuner), saved to `SP/arxiv_verified_final_report.txt`.
  - The remaining cited IDs are in `SP/arxiv_verified.txt` and `SP/c06/arxiv_c06.txt`. The exceptions are KV-CAT and ForesightKV, cited only as named by `NOVELTY_MAP`.
- **Earlier outputs from this review, re-read:** `SP/computed.txt` §A, C, I, J; `SP/baselines.md` §3 and §5; `SP/c18_outputs.txt`; `SP/c07/c07_out.txt`; `SP/c02_adv/C02_adversarial_notes.txt`; `SP/fold_series/FOLD_SERIES_REVIEW.md`.
- **Arithmetic in this report:**
  - 5.0 GiB and 2.66 GiB at 262,144 tokens.
  - A prefill rate of 345–439 t/s from the 1M ladder.
  - The 32.7% matched-budget figure.
  - The 0.041 best-of-k increment.

**Taken from the per-claim verifier and challenger records, not re-opened by me.** The scripts and outputs are in `SP/c01…c18`.
- C01: ladder log values and stock-16k analysis.
- C02: M2/M3/Gate C/SWAP numbers and the table-of-contents tokenization.
- C03, C12, C15: the de-calibration and boundary-random sweeps.
- C05: context recomputation.
- C06: memory estimates, gate recounts and the bin-suppression code reference.
- C07: the relabel provenance, read via `git show ce5521620`.
- C08: cross-run PPLs and the Qwen2.5 run.
- C09: the running-PPL bug.
- C13, C14: per-run numbers.
- C16, C17: recomputes.
- C18: the dose correction and cross-run margins.
- The companion fold-series review's R-series numbers.
