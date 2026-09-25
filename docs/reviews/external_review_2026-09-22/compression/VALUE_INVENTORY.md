# Compression and folding: what is worth keeping

**INTERNAL / pre-patent-filing.** This document describes Fold-KV results and the runtime. Do not paste it into external tools, searches or public repositories until counsel clears sequencing.

- **For:** Michael
- **Date:** 2026-09-22
- **Question:** "So what is useful in all our compression work? And our folding?"
- **How this is different from the earlier reviews.** Those reviews audited *claims*: 0 of 18 headline compression claims beat a matched baseline, and the post-R16 fold series sat near chance. This document inventories *value*. A tool, an instrument, a clean negative, a design lesson or a dataset counts here even when the headline claim it served failed.
- **How it was built.** Four lenses (software and instruments; findings; transfer to the oscillator mind; product, IP and publication). A skeptic challenged each one. Sections 2 to 5 contain only items that survived a skeptic, at the skeptic's rating. Items a skeptic rated *not useful* are in section 6. Where two skeptics rated the same thing differently, I give both ratings and explain why they differ, which is usually tool vs finding or small scope vs large scope.
- **Method.** Read-only. This session I re-ran the custody checks with read-only git queries (`GIT_OPTIONAL_LOCKS=0`, no fetch), confirmed that every path cited below exists and noted whether it is tracked, and re-opened the documents listed in the appendix. I ran no models, used no GPU and made no web calls.

**Ratings** (from the skeptics)

| Rating | Meaning |
|---|---|
| **HIGH-VALUE** | Act on it; it changes a decision or protects the one asset |
| **USEFUL** | Keep and use at the stated scope |
| **MARGINAL** | Keep as a note, recipe or reference; no new investment |
| **NOT USEFUL** | Stop, archive, or stop citing (section 6) |

**Path shorthands**

| Short | Full path |
|---|---|
| `ROOT` | `/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice` |
| `CLC` | `ROOT/coherence-lattice-compression` (wayfaring main) |
| `FS` | `/Users/parzival/workspace/oneirocom/project89/worktrees/fold-shannon-recovery/06_intelligence/coherence_lattice/coherence-lattice-compression` (branch `codex/fold-shannon-recovery`, HEAD `76c5cdf9e`; the September work is uncommitted) |
| `LC` | `ROOT/llama.cpp` (branch `fold-kv`, HEAD `df1494949`) |
| `F` | `/Users/parzival/workspace/foundation-main` (HEAD `d6ce82b5`) |
| `L` | `F/Foundation/Rung0_Substrate` |
| `SP` | `/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/89541405-bcd3-4b07-922d-bb4d6b4daa5d/scratchpad/compression_review` |
| `DRAFT` | `SP/../design/NEGENTROPY_LOOP_DESIGN_DRAFT.md` (the stage-1 oscillator design draft) |

Lens write-ups with full evidence: `SP/value/lens_software.md`, `lens_findings.md`, `lens_transfer.md`, `lens_product.md`.

---

## 1. The short answer

Ranked by what to do first.

1. **Protect the one engineering asset today.**
   - **What it is.** The Fold-KV llama.cpp fork: 37 commits and +7,337 lines on upstream master of 2026-04-05. The CLR branch is its ancestor, so one bundle covers both.
   - **Where it is.** Exactly one place: `LC`. The only remote is upstream `ggml-org`, no remote branch contains `fold-kv`, wayfaring gitignores the directory (`.gitignore:82`), and it is missing from the 08-27 backup bundles. I re-checked all of this today.
   - **State.** It builds, and `test-fold-state` passes.
   - **Fix.** A `git bundle` into the private bucket that survived the 09-16 GCP retirement takes about 15 minutes.
   - **Same day:**
     - Commit the FS worktree. It has 376 status entries in the compression directory: 369 untracked paths and 7 modified files. The fold-series review counted 2,767 untracked files totalling 2.6 GB.
     - Push Foundation main, which is 2,016 commits ahead of the origin ref it last fetched.

2. **The one large effect is exact recall, not summarization.**
   - In R3, putting back the exact rows that contain the answer recovers **95%** of the fold loss (79 cells). Rows that do not contain it recover **9%** (65 cells).
   - In R6, the model's own query-key top-8 contains the answer fact in **244 of 288** cells, against 24 of 288 for random selection.
   - Summaries carry almost nothing.
   - This is the result to build on. It is also the main thing that transfers to the oscillator mind: specifics must live in an exact store reached through an index over exact keys.

3. **Plain quantization beats every summary representation tested.**
   - On 864 SmolLM2 rows, int8 K+V at 0.53x native bytes gives 0.68% attention-output error.
   - The best nonlinear summary gives 4.42% at about 1.91x native bytes, and int8 beats it on 759 of the 864 rows.
   - Stop developing summaries as a way to save bytes.
   - The same numbers show that Stage 2T in `DRAFT` rests on an overread. Rewrite it before it is registered.

4. **Run one benchmark in stages, and run H1 first.**
   - H1 asks whether the fold's summary bins beat 4 sink tokens plus a recent window at the same number of live cells.
   - Run H1 on Gemma-4-E2B with the Python reference and the fork. That takes days.
   - Commit the 110-140 machine-hours of the full equal-budget benchmark on the public Gemma-4-26B only if the bins show a gap.
   - This is the only route to a Fold result an outsider would credit, and it doubles as the ARCHIVE-3 test.

5. **One cheap run decides whether a bounded-cache product exists on Gemma-4 at all.**
   - The run: stock with `swa_full=false` against fold at 32k, 131k and 262k tokens on a public quant, about 2-4 machine-hours.
   - The program's own data lean toward about 2.5x at 131k, but that has not been measured cleanly.
   - Any fixed-budget cache, including sinks plus window, gets the same flat speed. So this run answers whether any bounded cache is worth shipping, not whether Fold is.

6. **Fix the public dead-head page this week.**
   - Precision of τ = 0.96/√d equals the base rate of individually safe heads.
   - The page has been public since 2026-08-19.
   - The fix takes hours and is the best credibility return in the corpus.

7. **Deciding *when* to recall is the unsolved problem, and it is now well posed.**
   - Retrieval was easy. Authorization failed:
     - the R6 authorizer did no better than random;
     - R37.2 and R45 failed once the oracle candidate pool was removed.
   - Do not restart the authorizer search on transformers.
   - Carry the question to the oscillator ARCHIVE as experiment E5. There, the baselines to beat are readout confidence and always-on maintenance.

8. **The instruments outlive the claims.** Four are worth keeping:
   - the Python fold reference, which is the only path that runs dense models;
   - the attention-output error harness, once int8 and int4 controls are added;
   - a small seal-and-verify preregistration kit, starting from pieces that are already extracted;
   - the five-model per-head ablation data.

9. **The evaluation lessons are the cheapest residue to transfer.** They explain why 0 of 18 claims survived:
   - run sinks plus window as the first baseline;
   - count stored bytes;
   - use KLD plus top-1, not PPL on instruction-tuned models over raw WikiText;
   - strip the table of contents out of haystacks;
   - name the checkpoint behind every number;
   - compare every detector with free confidence;
   - remember that seals do not ensure construct validity.

10. **For the oscillator program, what transfers is retrieval-store engineering for ARCHIVE, plus a handful of nulls.**
    - ARCHIVE is the least oscillator-specific organ. Nothing lands on BODY or LEARNING.
    - The oscillator-native assets are:
      - the Lean coarse-graining theorems the fold work produced (`ApproximateLockedQuotient.lean` and its siblings);
      - one counterexample showing that only phase-locked groups can be merged.

11. **Stop:**
    - summaries as a way to save bytes;
    - the authorizer search;
    - the knife-edge, deep-capture and phase-allocation lines;
    - clr-optimize as a product, including the release plan in `OPEN_SOURCE_TODO.md`;
    - the Rust runtime, `geometric_kv`, `chart_phase` and the GCP runners;
    - new Lean fold bookkeeping.

    And force the IP decision within about two weeks: either one cheap provisional or a deliberate defensive publication.

### Order of operations

| When | Action | Effort |
|---|---|---|
| Today | Bundle `LC` (`git bundle create … --all`) to `gs://p89-argos434718-fold-r7-anchor` or a private remote, with a sha256 manifest | 15-60 min |
| Today | Commit all FS text, code and small JSON. Put the `*.pt` captures (ignored at `FS/.gitignore:30`) and the files over 100 MiB in the bucket, with hash manifests | 1-3 h |
| Today | Push Foundation main. Local main is 2,016 commits ahead of the origin ref it last fetched (`2134b89d`, 2026-08-28), and `OscillatorySystemRealization.lean` and `CLRCouplingFieldDynamics.lean` are missing from that ref. Fetch first to confirm | 30 min |
| This week | Fix the public dead-head page. Commit the drafted FS fixes (`anatomy.py`, `98_verify_threshold_bundle.py`). Cancel or rescope `OPEN_SOURCE_TODO.md` | 1 day |
| This week | Stock `swa_full=false` vs fold speed run on a public quant | 2-4 machine-h |
| This week | Add an equal-byte int8/int4 arm to the error harness and run it on the Qwen3-8B captures. This settles the September summary line | 1-3 CPU-days |
| Next 2 weeks | Run H1 (bins vs sinks plus window) on E2B and small dense models. Make the IP decision | days |
| Only if H1 shows a gap | Full equal-budget benchmark (see COMPRESSION_REVIEW §4.2 and FOLD_SERIES_REVIEW §6.2) | 110-140 machine-h + GPU-days + 3-4 weeks |

---

## 2. Keep and use: software and instruments

| # | Asset | Rating | State today | Next step | Effort |
|---|---|---|---|---|---|
| 2.1 | Fold-KV llama.cpp fork + `llama-fold-bench` | **HIGH-VALUE** | Builds; unit test passes; a single local copy | Custody bundle; README note on ubatch > W; small B1/B2/B4 baseline patches | 15 min; then days |
| 2.2 | Python fold reference + HF runners | **HIGH-VALUE** | Tests pass on CPU; 20 September files untracked | Commit; separate the core from the R-series variants; run H1 here | Hours; H1 days |
| 2.3 | Attention-output error harness | **USEFUL** | Untracked; captures ignored or untracked | Commit scripts; move captures to the bucket; add int8/int4, sinks+window and eviction arms with measured bytes | 1-2 days |
| 2.4 | Seal / verify / cluster-bootstrap kit | **USEFUL** (small kit) / **MARGINAL** (full library) | Works (byte-identical replays) but copied into every run | Build a small kit from pieces already extracted | 2-3 days |
| 2.5 | Per-head ablation data, 5 public models | **USEFUL** (data) | Committed; validator broken; fix drafted in FS | Commit the validator fix; use it as ground truth for any head ranker | Hours |
| 2.6 | Knowledge-damage battery | **MARGINAL** (tool) | Runnable; 37 hand-graded probes, one model | Keep as a smoke test; use standard closed-book QA for outsiders | 1 day to auto-grade |
| 2.7 | clr_optimize introspection/export | **MARGINAL** | 49 synthetic tests pass; README overclaims | Commit the FS `anatomy.py` fix; correct README/pyproject; internal only | 1-2 days |
| 2.8 | CLR llama.cpp branch | **MARGINAL** | Ancestor of `fold-kv` | Covered by the 2.1 bundle | 0 |
| 2.9 | Fold-aware fine-tuning surrogate | **MARGINAL** | Committed; not runnable offline (model not cached) | Keep as the recipe for training a sinks+window control | — |
| 2.10 | LivingCache prototype | **MARGINAL** | Tests pass | Only if ARCHIVE-3 runs; re-baseline against stock state save | < 1 day |
| 2.11 | Decode-path needle/KL scripts | **MARGINAL** | Brittle (hard-coded deleted binary) | Discard the scripts; keep the lessons (§5) | 0 |
| 2.12 | KV bit-sweep harness + stored-byte counter | **MARGINAL** | Committed; `SP/kv_effective_bits.py` in scratch | Where stored-byte accounting should live | — |
| 2.13 | Lean fold bookkeeping | **MARGINAL** (3 skeptics) / **NOT USEFUL** for product (1) | Fold files on origin, sorry-free | Use only to scope honestly; stop investing | 0 |

### 2.1 Fold-KV llama.cpp fork (HIGH-VALUE)

- **What it is.**
  - A bounded live cache for Gemma-4's full-attention layers: W = 256 exact rows plus about log₂(T/256) summary bins.
  - An exact-recall unfold from a host store.
  - Server and CLI integration.
  - `tools/fold-bench`, which does prefill-from-file, decode speed per bucket, needle mode, and a `--tf` teacher-forced dump of decode-step logits.
  - `tests/test-fold-state.cpp`.
  - Main sources: `LC/src/llama-kv-cache-fold.{cpp,h}` and `LC/src/llama-fold-state.h`.
- **Why it is the most valuable object.** It is the only performant embodiment of the one reproduced engineering result, and the cheapest substrate for the equal-budget benchmark, whose B1, B2 and B4 arms are small patches. Measuring quality above about 31k tokens on the 26B model needs it, because the Python reference uses pure-Python attention.
- **Verified today.**
  - The remote is `ggml-org` only.
  - `git branch -r --contains fold-kv` is empty.
  - `clr/coherence-optimizations` is an ancestor.
  - `master..fold-kv` is 37 commits.
  - The working tree is clean.
  - Binaries dated Jul 30 exist at `LC/build/bin/llama-fold-bench` and `LC/build/bin/test-fold-state`.
  - The ignore rule is `.gitignore:82`.
- **Scope limits.**
  - Single sequence only.
  - Gemma-4 iSWA hybrids only; it refuses dense models.
  - State save and load, `seq_add` and `seq_div` abort.
  - 18-26 environment switches, depending on how they are counted.
- **Caveats that travel with it.**
  - **Checkpoint.** Every speed, RSS, needle and task-battery number was measured on the v12 CLR-a9 Q3_K_M checkpoint. That checkpoint has a confirmed knowledge corruption and random-rotation KV (`CLC/FOLD_RUNTIME_README.md:70-89`, re-opened). The public base quant runs 14-32% faster under fold, so none of the v12 numbers transfer. Re-baseline everything on a public quant.
  - **Streaming prefill.** Prompts larger than the allocation stream at `-b 2048` and are folded *during prefill*: "a >8k-token doc folds during prefill" (`FOLD_RUNTIME_README.md:137-152`, re-opened). That is query-agnostic prefill compression, the class SCBench finds weakest. Position the runtime for long append-only sessions, not one-shot document QA.
  - **Speed variance.** Decode speed varies a lot between runs at the same length: 131k measured 15.49 and then 44.58 t/s; 262k measured 33.47 and 38.80. The 524k and 1M rungs run past Gemma-4's 262,144-token position limit. Source: the software skeptic's reading of `CLC/docs/analysis/fold_alloc_ladder_2026-07-10.log`.
- **A cheaper scoring path, unverified.** The software skeptic read the code and concluded that `llama-perplexity --kl-divergence` with a small `-b`/`-ub` should exercise the fold streaming path:
  - `tools/perplexity/perplexity.cpp:503-506` allows `n_batch < n_ctx`;
  - the fold only switches to exact prefill when the ubatch is larger than W (`src/llama-kv-cache-fold.cpp:179`).

  If that holds, the decode path can be scored with a KLD metric outsiders already use. It was not run. Either way, the README should say that a ubatch larger than W silently runs exact stock prefill.
- **Effort.**
  - Custody bundle: 15-60 minutes.
  - B1, B2 and B4 arms: a few days.
  - Re-download a public Gemma-4-26B GGUF.
  - Rebase onto current upstream: days to weeks. Do it only if the benchmark lands.

### 2.2 Python fold reference (HIGH-VALUE)

- **Where.**
  - `CLC/clr_runtime/fold_kv` on main (`fold_cache`, `unfold`, `qwen_fold`, `gemma_fold`, tests; about 2.3k lines).
  - `FS/clr_runtime/fold_kv`, the later branch: `fold_cache.py` is 1,238 lines, `fold_runner.py` covers dense Qwen2/3, Llama/SmolLM2, Phi-3 and Mistral, and 20 September files are untracked.
- **State.** CPU tests pass: 146 + 70 on FS and 24 on main. A skeptic re-ran 21 core cases; run them from the package root. Its moment arithmetic is cross-checked bit-exact against the C++ host state.
- **Why keep it.**
  - It is the only dense-model path.
  - It is the cheapest place to run the H1 development test.
  - It is the vehicle for the E2B and Qwen3-8B benchmark in FOLD_SERIES_REVIEW §6.2.
  - Its property tests (monoid exactness, the popcount bound, batch = incremental) double as a specification.
- **Caveats.**
  - The reusable core is about 2.7k lines. Another roughly 8.8k lines are R-series selector variants that tested near chance, such as `hub_debiased_unfold_r4` and `retrieval_authorization_unfold_r7`. Archive them.
  - It measures error only, never speed.
  - A kvpress "press" port would be harder than the lens's 2-4 days: bins need a per-entry log-mass logit bias (`fold_cache.py:1123`), and unfold happens at decode time, which kvpress treats as experimental. Use kvpress, if at all, only as a source of baseline implementations.

### 2.3 Attention-output error harness (USEFUL)

- **Where.**
  - `FS/scripts/analysis/fold_scale_core.py` (75 lines, untracked, sha256 `b34a731c…`), plus `fold_scale_{worker,readout,prepare,assets}.py` and `fold_attention_error_bound.py` (untracked).
  - Captures: `FS/artifacts/fold_long_history_nonlinear_20260912` (25 MB of `*.pt`, excluded by `FS/.gitignore:30`) and `FS/artifacts/fold_scale_stage1_status_20260913_1` (3.2 MB, untracked).
- **Why keep it.** Once captures exist, it screens any KV idea before end-task evaluation without running the model. With the reviewer's int8 arm added, it would have stopped the September candidate on day one.
- **Honest scope.** The fold-specific arms are hard-coded in one function, and a generic per-head error panel is about 50 lines to rewrite. What lasts is the captured data and one rule: always include int8 and int4 at matched, measured bytes.
- **Custody catch.** Committing the scripts does not preserve the captures, because git ignores `*.pt`. Put the captures in the bucket with a hash manifest.

### 2.4 Preregistration kit (USEFUL at small scope; MARGINAL as a library)

- **Evidence it works.** R3, R6, R34, R36, R37.2, R45 and R48 replay exactly. The R17 and R18 plans rebuild byte-for-byte.
- **Evidence it is not factored.**
  - `canonical_sha256` or a variant is defined about 51-53 times.
  - 169 run-numbered scripts total 114,690 lines.
  - On macOS, 2 of 912 and 2 of 240 replay vectors drift by 8.9e-16.
- **Start from the pieces already extracted, not from the 4,281-line R6 harness:**
  - `FS/scripts/analysis/fold_scale_common.py` (26 lines, untracked);
  - `repair_precision_preregister.py` and `repair_transaction_custody.py` (untracked);
  - `FS/scripts/cloud/fold_gcp_artifact_custody.py` (388 lines, tracked).
- **What the kit should contain:**
  - seal, verify, a platform-stable cluster bootstrap and a replay command;
  - hashes of canonically rounded values;
  - a **required external-baseline arm field**.
- **What to leave out:** NIST-beacon certificate-chain validation.
- **Why the baseline field matters.** Across 125 preregistrations the seals did not catch the oracle pools, the slot-0 layout artifact or the answer exclusion. Seals verify procedure, not construct validity.
- **Effort.** About 2-3 days for the small kit. The product skeptic rates a 2-3 week library build MARGINAL unless the benchmark or methods paper goes ahead.

### 2.5 Per-head ablation data (USEFUL, data)

- **Where.** `CLC/papers/head_pruning/data/*.json`: GPT-2 (144 heads), GPT-2-medium (384), Qwen2.5-0.5B (336), SmolLM2-360M (480) and OpenLLaMA-7B (1,024).
- **What each row holds.** delta_loss plus magnitude, activation and structural scores.
- **Use.** Ready-made ground truth for scoring any head-importance ranker against the base rate.
- **Fix needed.** The bundled validator fails on its own artifacts. A drafted fix sits uncommitted at `FS/papers/head_pruning/scripts/98_verify_threshold_bundle.py`: it adds a threshold variant and recomputes combined_delta. Commit it rather than redo it.
- **Limit.** It is 3.4 MB and cheap to regenerate, so keep it but do not build on it.

### 2.6-2.13 in brief

- **Knowledge-damage battery (MARGINAL tool).**
  - The Kuramoto loss was found by hand first, and the battery was built afterwards.
  - The control is E2B, because the f16 26B checkpoint was deleted.
  - Keep it as a smoke test. The *finding* it documents is USEFUL (§3).
- **clr_optimize (MARGINAL).**
  - The anatomy metric is about 40 lines and belongs to the same layer-redundancy family as ShortGPT's Block Influence score.
  - `ModelInfo` is thin plumbing.
  - Commit the FS `anatomy.py` rewrite (FS status: modified): missing measurements now raise an error instead of being counted as dead.
  - Correct `pyproject.toml` and the README.
- **CLR llama.cpp branch (MARGINAL).** Per-layer KV cache types are its only feature still missing upstream. They serve mixed-precision KV allocation, which lost to uniform 4-bit except at 2 bits on a single draw.
- **Fold-aware fine-tuning, LivingCache, decode-path scripts, KV bit-sweep (MARGINAL).** See the table above.
- **Lean fold bookkeeping (MARGINAL).**
  - `FlatFoldRuntime.lean:360` proves the live-cache bound from two invariants that are fields of the frontier structure.
  - `test-fold-state` already checks the popcount form at runtime.
  - Its value is one honest sentence: memory is proved, quality is only measured.

---

## 3. Findings worth keeping, and where to record them

**Where these records live in Foundation**
- `F/program/architecture/living_mind.json` has ARCHIVE-1, ARCHIVE-2 and ARCHIVE-3. All three are `status: open`, `evidence_class: synthesis_only`, `artifacts: []`.
- `F/program/claims/LM-ARCHIVE-REPLAY.json` is at frontier. Its strongest falsifier reads: "Exact ID/entity lookup with equal storage matches the system, or replay/no-replay/random-replay arms show no causal consolidation benefit".
- `F/program/claims/XFER-COMPRESSION-GEOMETRY.json` is at frontier. Its only evidence is a parent-synthesis prose document. Its next obligation is to "Export one transfer packet per measured operator".

**Tier labels** follow FOLD_SERIES_REVIEW §3:
- **T1:** preregistered, fresh data, frozen verdict.
- **T2:** preregistered, but on reused data or with no numeric decision rule.
- **T3:** exploratory.
- **HOST:** measured on a transformer host only.

### 3.1 High-value findings

| Finding | Honest tier | Record it in | Carry this caveat |
|---|---|---|---|
| **Exact-row unfold restores recall.** R3: 95% recovery where the unfolded rows contain the answer (n = 79), 9% where they do not (n = 65). R6: native top-8 holds the answer fact in 244/288 cells vs 24/288 random. E2B: fold alone 0/36, fold + unfold 36/36, equal to stock. 26B v12: unfold 9/9 = stock 9/9 | T1 on a HOST: one 2B model, synthetic facts. R3 failed its neutral-harm clause | R6 → ARCHIVE-1. R3 → ARCHIVE-2. Both into `LM-ARCHIVE-REPLAY.json` evidence as HOST-tier | Close to tautological: restore the answer and the model copies it. When random selection happens to cover the answer it recovers 6.55 nats, against native's 6.93. Where neither covers it, native is *worse* (0.60 vs 0.73). So native selection helps only by covering the answer more often. The effect is not new externally (Quest, InfLLM, RetroInfer) |
| **Every summary tested loses to plain int8 at fewer bytes.** SmolLM2, 864 rows: nonlinear summary 4.42% at about 1.91x bytes; int8 K+V 0.68% at 0.53x, winning on 759/864; int4 11.37% at 0.28x. The program's own Qwen3-8B status is `…CURRENT-CANDIDATE-EXCEEDS-NATIVE-KV-BYTES` | T3 reviewer probe: not preregistered, one 135M model, attention-output error rather than NLL. Backed independently by the program's own byte status | An addendum to `FS/docs/analysis/FOLD_SCALE_STAGE1_READOUT_2026-09-13.md`, and to `DRAFT` Stage 2T | Byte correction (`SP/astra_verify/adversarial/NOTES.txt`): the 7.62% Qwen arm costs about 1.91x native bytes; the 2.78x figure belongs to the value-code arm |
| **Dead-head τ = 0.96/√d measures the base rate.** Precision vs base rate across 5 models: 0.952/0.932, 0.982/0.994, 0.955/0.955, 0.996/0.978, 1.000/0.999. Precision is flat for any constant from 0 to 3. Removing the whole dead set together costs +0.87 to +2.84 nats | Measured on 5 public models; externally checkable | Fix `02-dead-heads.html:70-76` on the public repo. Record as a failed operator transfer under `XFER-COMPRESSION-GEOMETRY` | The GPT-2 cumulative curves rank heads by a March PAS coherence proxy, not by τ, and they are mixed: guarded 0.32 vs random 0.165 at k = 16, but 0.468 vs 0.93 at k = 32. Do not claim "the guard does the work" from one run |

### 3.2 Useful findings

| Finding | Tier | Record it in | Caveat |
|---|---|---|---|
| **Summary bins carry no content signal.** The preregistered trigger study was NOT VIABLE: a needle-shaped query about a fact never inserted fires the needle bin just as hard. Fold alone scores 0/72 exact past the window. Prose top-1 agreement with stock is 0.445-0.656 | T1 (thresholds committed before measurement) | Correct the `FOLD_RUNTIME_README` band, which was measured on a table of contents. Use it as the benchmark's prior that H1 may fail | The v12 needle model itself fails stock at 16k, so the fold-caused loss is measurable only at 4k (18 instances) |
| **Retrieval is easy; authorization is hard.** The R6 authorizer opened 14/288 cells, no better than exact-budget random. Always-on unfolding in R3 broke the neutral ceiling in 10/48 cells | T1 | ARCHIVE-2; `LM-ARCHIVE-REPLAY` (neutral harm as two endpoints) | Harm is overstated as a blanket claim. The mean neutral delta is −0.206, a net help. The harm depends on placement and has a heavy tail (rotate-16 averages +0.54). Clean support comes from pre-R16 runs only |
| **Physics-derived selectors win only inside oracle pools.** R36 won only with contiguous placements (slot 0 in 23/24 contiguous cells; cluster level −0.319 contiguous vs +0.009 permuted). R37.2 without the oracle: 1/32 relation hits vs native 27/32. R45: worse than native by +0.302. R48: +0.012 vs the floor. R25 failed to replicate R24 | T1 (clean negatives) | `XFER-COMPRESSION-GEOMETRY`, as a failed transfer of lens-derived heuristics in the memory-selection role | Record it **not** against `XFER-OSCILLATOR-IDENTIFICATION`. It tests heuristics derived from the lens, not whether transformers are oscillators, so it cannot count against the physical-mind thesis |
| **After R16 the regime is near chance.** Every arm sits at 9.2-11.5 nats/token, against 1.165 for full attention in R3 | Arithmetic on T1/T2 outputs | A program process rule: keep the answer reachable and always include a full-KV arm | ln(vocab) = 12.48 is a weak "chance" reference for 14-18-token synthetic sentences. The accurate statement: once the answer is unreachable, selector differences measure priming |
| **Perplexity hid knowledge erasure.** v12 is clean-known on 1/8 long-tail physics facts and 1/8 long-tail non-physics facts. The attribution triangle implicates the CLR-a9 repair | Preregistered, hand-graded, n = 4-8 per category | Evaluation rule; withdraw "6.34x better" in `CLC/MASTER.md`; never use v12 as a benchmark base | The phenomenon is known in the literature (LLM-KICK). The counts are tiny |
| **Fold-KV flat decode and memory.** 44.58/44.73 t/s at 131k/524k; RSS 13.19-13.26 GB; live cells exactly 256 + log₂(T/256) | Measured, single setting | ARCHIVE-3 host engineering, not physics | Flat by construction. On the v12 checkpoint. Runs vary. Prefill dominates wall time (3-10 min at 131k, 40-51 min at 1M). Rungs past 262,144 tokens exceed the position limit |
| **`swa_full=true` inflated memory.** llama.cpp defaults `swa_full` to true. That produced the RSS growth from 20.4 to 43.0 GB at 32k → 131k | Documented (`CLC/docs/FOLD_ALLOC_FIX_LADDER_2026-07-10.md`, re-opened) | The benchmark's A0 arm must set `swa_full=false`. Correct the README stock column | **Attribution correction.** The ALLOC_FIX doc also calls it "the decode-slope culprit". M3's gate-2 table (`CLC/docs/FOLD_LLAMACPP_PORT_M3_2026-07-09.md:109-115`, re-opened) contradicts that. Both arms went through the same fold-bench defaults, yet fold stayed flat (44.85 → 44.51 t/s from 1k to 16k) while stock sloped (45.05 → 39.98 from 1k to 8k). By my arithmetic that is about 0.39 ms per 1k tokens for stock and about 0.01 for fold. The speed prior therefore leans toward the upper bracket (§5) |

### 3.3 Marginal findings: one paragraph each, no new work

- **Cauchy-Schwarz value-fold certificate.**
  - Zero violations only confirms a correct inequality.
  - What matters is that it is *tight*: median bound/error 3.0x, p10-p90 1.5-4.3x, over 216 rows.
  - It is not cheap. It needs the exact softmax probabilities, so every key is still read, plus about 3.5-4.0T of extra work.
  - It was tested at T = 47-85.
  - The "top-k by mass beats dyadic bins" control is the per-query oracle heavy-hitter result.
- **Nonlinear covariance-mode response.**
  - A mechanism note for why mean and linear summaries fail.
  - It is a local expansion around a nearby anchor query: error is 3.45% at +1 and about 6.4-9.1% at +2 to +8.
- **Fold-aware LoRA (42-62% KL cut).**
  - Extreme setting: exact window 32, 25 positions.
  - Top-1 agreement at 512 fell from 0.52 to 0.44.
  - Folded CE after training is still 4.75-6.44 nats, against about 3.56 with full KV.
  - The reference moved with the LoRA.
- **Other minor negatives:**
  - Moment (Laplace) corrections are regime-dependent, and copy heads need exact rows. This repeats §3.1 row 1.
  - Geometric distillation vs KD was INCONCLUSIVE, because KD itself did not beat the untrained baseline. Its value is that it was reported against interest.
  - PyTorch-level folding never beats fused SDPA. Its only use is to stop Python prototypes being quoted as speed evidence.
- **Sound certificates with slack too large to use** (about 340,000x at key radius 3).
  - The program's own doc already says this.
  - The exception is the Cauchy-Schwarz value-fold bound, at about 3x.
- **Eval-chunk noise.**
  - The lens's inference is wrong: paired deltas on the same chunks cancel chunk-level variance.
  - The real instance is in `CLC/results/qwen3_8b_role_aware_comparison.json`. There, `old_stored` delta 0.3393 (measured against baseline 2.9586) sits next to new deltas measured against 3.1365. Against the same baseline the old delta is about 0.16.
- **Task battery (mildly negative; add it to the benchmark's priors).**
  - At 16k with 3 needles, stock recovers the fact while fold and fold + unfold both fail it completely.
  - Multi-needle recall is "NOT solved". Cells are n = 1, and the E2B floor correction was never run.
  - Source: `CLC/docs/analysis/FOLD_TASK_BATTERY_2026-07-18.md:24-45`, re-opened.

---

## 4. What transfers to the oscillator mind

**The bridge.**
- Attention is not an oscillator. It is a normalized-exponential (Gibbs/modern-Hopfield) readout over a stored item set.
- It is *directed*, and the program's own spec says equilibrium propagation never applies to it.
- So the transferable content lands on **ARCHIVE** (retrieval, replay, consolidation) and on the nulls of RETENTION and BINDING. Nothing lands on BODY or LEARNING.

**A skeptic's correction.**
- In `living_mind.json`, ARCHIVE is `out_of_energy` and keyed by a semantic episode key. So the Gibbs-readout mathematics applies to ARCHIVE by design choice, not as a physical fact.
- Experiment E1 below tests the *body's* associative recall.
- The honest bottom line: what transfers is retrieval-store engineering for the least oscillator-specific organ, plus nulls and process rules.

### 4.1 Design constraints (act on these)

| # | Constraint | Rating | Basis | Where it lands | Converting experiment |
|---|---|---|---|---|---|
| C1 | **Specifics live in an exact store reached by an exact-key index. Summaries serve gist and a "where to look" prior only** | **USEFUL** | Needle and trigger studies (preregistered, with a mismatched-query confound check); SCBench: "O(n) memory is crucial for exact match retrieval" | ARCHIVE-1/3; supports ARCHIVE's `out_of_energy` store | E4 sink test: do mismatched cues retrieve merged states as often as matched ones? That oscillator summaries become sinks is HOST-grade until E4 runs |
| C2 | **Store more items at lower precision rather than fewer rich summaries. Rewrite Stage 2T** | **HIGH-VALUE** | §3.1 row 2. `DRAFT:152-166` premises Stage 2T on "decision-relevant structure lives in geometry-aligned nonlinear response modes". The readout itself says no downstream NLL or answer measurement was made. The nonlinear arm reads all original values; generic key-value-shared PCA gets 4.89% vs 4.42% | `DRAFT` Stage 2T; ARCHIVE memory format | Rewrite Stage 2T as a same-law test in both substrates (E1-E4). Arm F, the exact-memory null, is the one to fear. **Correction:** int8 is a compression-efficiency comparison and is off-target for "does local learning reproduce response structure". Stage 2T is gated on stage 1, so the saving is real but deferred |
| C3 | **The recall gate is the largest ARCHIVE risk. Any gate must beat readout confidence and always-on maintenance, and report neutral harm as both worst cell and share of cells over the ceiling** | **USEFUL** | R6 (authorizer = random), R3 (10/48 over the ceiling). The July probe scored AUC 0.617 vs 0.742 for free max-softmax confidence, but their CIs overlap | ARCHIVE `agency_write_gate`; ARCHIVE-2 | E5. **Contested sign:** the program's own geometric-transfer lane (EXP-LT-217, Rung 2, per the transfer skeptic; see `FS/docs/analysis/SHORT_LADDER_GT_HANDOFF_2026-07-23.md`) found cheap always-on maintenance beat on-demand allocation. Treat always-on as a serious arm, not a harm control. ARCHIVE already takes `semantic_margins`; make confidence the *mandatory* null |
| C4 | **Rebase the formal memory layer off the physical selector** | **USEFUL** | `L/OscillatorySystemRealization.lean:343-358` (re-opened by grep) requires a winner margin on `foldNPD.deployment.selector.physical`. That comes from a witness never constructed, which does not distinguish candidates and whose error budget grows with T | Foundation Lean | Rebase on native-overlap retrieval plus an exact archive. **Custody:** this file and `CLRCouplingFieldDynamics.lean` are **not** in the origin/main ref last fetched; they are in the 2,016 unpushed commits. **Caveat:** the "negative prior against coherence/phase keys" does not transfer to a real body, where native overlap is itself the physical quantity |
| C5 | **Only phase-locked groups can be merged. Centroid or moment memory cannot keep key-value binding** | **USEFUL** (skeptic-added) | `FS/docs/analysis/FOLD_RUNTIME_FIDELITY_AND_REPAIR_PREREG_2026-09-04.md` (untracked, re-opened): identical content keys at phases 0 and 2π with an exact row at 4π give a bound below 1e-5 but an actual error above 0.4. Positioned-key centroids were accepted in 0/216 cases. `COMPRESSION_CORRECTNESS_AND_GEOMETRY_RESULTS_2026-09-04.md` (untracked, re-opened): reversing the value pairing flips the output between +0.761594 and −0.761594 with identical marginals ("Average geometry can hide the direction of transport") | ARCHIVE-3 consolidation; BINDING | Add a "merge an incoherent-phase group" negative arm to E2/E3 and to ARCHIVE-3 |
| C6 | **Use the oscillator-native coarse-graining theorems the fold work already produced** | **USEFUL** (skeptic-added) | `L/ApproximateLockedQuotient.lean`: `massWeightedAggregateComponent_approx_locked` (l.96), `massWeightedPhasor_approx_cluster_merge` (l.204), `foldErrorEnvelope` / `foldError_le_envelope` (l.235/241), all re-opened. Also `WeightedDirectedQuotient.lean`, `NPDGeometricCoarsening.lean` and `NestedDepth.lean`. All are in the origin ref | Stage-1 body; Stage 2 scale-up (64-256 oscillators); BINDING/SEPARATION readout | Instantiate the locked-cluster error bound on the stage-1 body. This is worth more than writing a new Lean lemma for the softmax certificate. **Caveat:** the bounds are elementary Lipschitz bounds, never instantiated, and cover the directed field; the reciprocal quotient is separate |
| C7 | **Cheap nulls to add** | **MARGINAL** each | R36 slot-0 artifact; R17 generic priming; the τ constant-sweep; July CE/KL improving while top-1 stayed 0; EXP-LT-217 Rung 4 (a deliberation signature that turned out to be gradient descent, per the transfer skeptic) | Preregistrations | Slot-position permutation null for BINDING. Shuffled same-category replay for ARCHIVE-2 (random replay already exists). Constant-sweep null wherever K_BKT is imported. Decision endpoints primary. A dynamical-but-not-X control for any dynamics-signature claim |

### 4.2 Analogies (do not cite as oscillator evidence until converted)

| Analogy | Rating | Why it is only analogy | Converting experiment |
|---|---|---|---|
| Merge certificate for Gibbs-readout memories | **MARGINAL** | It bounds only the value-side error *given* the exact per-item weights p_i. In an autoassociative memory the stored pattern is the key, so merging destroys the p_i. The Jensen underweighting of a merged key is not covered | E2, gated on E1 |
| Group memories by cue-equivalence, not arrival time | **MARGINAL** | The 210/216 result is per-query oracle top-k, not write-time grouping reused across cues. The FS doc's direct test of cross-response grouping found "mixed small differences". Do not retype the `living_mind.json` consolidation port yet | E3 |
| "Free phase vs clamped-minus-free" mirror | **MARGINAL** | Textbook exponential-family fluctuation-response. Nothing new for LEARNING; its format consequence duplicates C1/C2 | E4 (the contrast-in-K arm vs the mean-only arm) |
| "43% of related replay is generic priming" | **MARGINAL** | From R17: NOT-CONFIRMED, oracle pool, near-chance regime. It is not a transferable magnitude | Only the shuffled same-category arm is new |
| Live/archive separation theorems | **MARGINAL** | That a fixed-N body cannot hold O(n) exact items is an information-theoretic triviality | None needed |
| Fold-KV as a host-side ARCHIVE testbed | **MARGINAL** | Effect sizes calibrated on a transformer do not calibrate an oscillator archive | The host benchmark belongs to §5 |
| Train with the bottleneck in the loop | **MARGINAL** | One 0.6B run; KD vs geometry INCONCLUSIVE | One extra arm in `DRAFT` T2 |
| Operating points and the BKT threshold null | **MARGINAL** | The null concerns a transformer port of the constant. It does not impugn K_BKT in a genuine 2D XY lattice | Keep only the constant-sweep null |

### 4.3 The experiment battery (stage-1 numpy Langevin body, N ≤ 8, exact basin probabilities, hours each)

The design is from `lens_transfer.md` §5, with the skeptics' amendments.

| ID | Question | Decision |
|---|---|---|
| **E1** (gate) | Is the body's cued retrieval a Gibbs readout over stored patterns? Fit a softmax to basin occupancies under held-out Zeeman cues | Pass at held-out KL ≤ ε. Fail → C-items resting on Gibbs math (and A-rows 1-2) are analogy for this body |
| **E2** | Does the merge certificate hold, and does it rank splits better than random? Include the incoherent-phase merge arm (C5) | 0 violations; certificate beats random refinement |
| **E3** | Temporal blocks vs response-similarity clusters vs random vs high-R phase label, at equal slots | Response clusters > temporal ≥ random |
| **E4** | Archive format at equal bits: low-precision exact items; mean only; mean + covariance; contrast in K. Each in a content world and a noise world, plus the sink test | Exact wins on content; contrast matches it on noise; mean-only fails and becomes a sink. If mean-only does not fail, the mirror is decorative |
| **E5** | Can any gate beat the settle margin? Arms include always-on and random at an equal rate | A gate counts only if it beats the settle margin **and** always-on, and passes the two-part neutral-harm ceiling |
| E6 | Receiver-conditioned replay | **Dropped.** R48 was rated not useful (§6). Run it only with a test-retest reversal floor |

A pass means both substrates share a readout law. It does not show oscillator identity (`XFER-OSCILLATOR-IDENTIFICATION` stays at frontier).

**Do not cite as oscillator evidence:**
- Fold-KV speed and memory;
- τ;
- CLR weight-pipeline ratios;
- rank-2 "384x";
- K-over-V magnitudes;
- knife-edge phase tables;
- REAP;
- R48 reversals;
- target-free CLR damage as support for arm H (the Lean theorem `one_drift_forbids_two_distinct_targets` already makes that prediction).

---

## 5. Product, IP and publication options

### 5.1 Product

| Option | Rating | What is true | Effort |
|---|---|---|---|
| **Fold-KV as a local long-session runtime** | **HIGH-VALUE** as an asset; product case unproven | Memory is not the selling point on Gemma-4: stock global-layer KV at 262k is 5.0 GiB f16 or 2.66 GiB q8_0, possibly half that if llama.cpp honors `attention_k_eq_v`. The case is decode speed on long **append-only** sessions. MLX-LM 0.31.2 already ships sinks plus window (`RotatingKVCache(keep=4)`) and quantized KV but leaves Gemma-4's full-attention layers unbounded. The gap is real, but the same baseline closes it trivially, so any moat must be quality at equal cells, which has never been measured | Split out CLR, remove the env switches, rebase: 2-4 weeks. State serialization and multiple sequences: 3-6 weeks. Dense-model support: weeks plus GPU-days. Gate all of it behind H1 and the speed run |
| **Stock vs fold speed run** | **USEFUL** | The bracket at 131k runs from 1.16-1.30x (bandwidth-ideal arithmetic) to 2.6-3.0x (the measured slope, confounded). The M3 data (§3.2) lean to the upper end. The ratio decides whether *any* bounded cache is a product, not whether Fold is | 2-4 machine-hours. Use a public quant (not v12), on current upstream as well as the April base. Run n ≥ 3 interleaved arms, with f16 and q8_0 KV, at 32k/131k/262k, and include fold at 262k |
| **clr-optimize / CLR weight pipeline** | **NOT USEFUL** as a product | The README is contradicted by its own JSONs (+40.4% and +94.2%). The weight stage is 216/252 GPTQ layers. Stock k-quants cost 0.02-0.10 nat against its 0.32-0.34 | §6 |

### 5.2 Publication (ranked)

1. **Equal-budget bounded-cache benchmark. HIGH-VALUE, as a staged decision experiment.**
   - **Stage A:** H1 (bins vs 4 sinks plus window at equal cells) on E2B and small dense models, through the Python reference and the fork. Days.
   - **Stage B, only if Stage A shows a gap:** COMPRESSION_REVIEW §4.2 on the unmodified public Gemma-4-26B-A4B-it Q8_0. Arms: A0 stock with `swa_full=false`; A1 q8_0 KV; B1 window; B2 StreamingLLM; B3 SnapKV; B4 retrieve-only; F1 fold floor; F2 fold + unfold. Suites: RULER, PG-19 with the table of contents stripped, and SCBench-style multi-query. Cost: 110-140 machine-hours, a few GPU-days for the dense Phase B, and 3-4 weeks of engineering and writing.
   - **Prerequisites:** custody; the stock `swa_full=false` rerun; README errata; the IP decision.
   - **Correction to the lens.** "Publishable whatever the outcome" is overstated. A null on one hybrid model, with SnapKV reimplemented inside an in-house fork, is workshop-grade and invites weak-baseline objections. Use existing public implementations of the baselines.
   - The priors are unfavourable: 0/18 claims beat a baseline, the task battery shows a fold loss, and the bins look like a sink.
2. **Dead-head correction. HIGH-VALUE as the page fix; a standalone base-rate note is MARGINAL.**
   - The page fix takes about a day, and `paper.tex:534-569` already carries the base-rate table.
   - "Most heads are individually safe" is the known Michel et al. result, so the note adds little outside.
3. **Methods and negative-results paper on R1-R48. MARGINAL.**
   - The lessons are real: oracle pools, the slot-0 layout artifact, answer exclusion, the failed replication.
   - But they are mostly the program's own design errors in forms already known in general, and the realistic venue is a negative-results workshop.
   - Cost: 3-5 weeks, plus custody of untracked rows, plus reframing onto a window-only floor for IP reasons.
   - Write it only if the benchmark lands.
4. **Nonlinear covariance-mode mechanism. MARGINAL.** Commit it, then run the 1-3 CPU-day equal-byte test on the existing Qwen captures, which will probably kill it. It is publishable only if it wins at equal bytes and survives an end-to-end quality check.
5. **Evaluation lessons as an internal checklist, and possibly a practitioner appendix. HIGH-VALUE.** The lessons:
   1. Flat cost is shared by every fixed-budget cache, so sinks plus window is the first baseline.
   2. Count stored bits honestly. The "2.4-bit" configuration stores 3.29-3.47 bits, and "8.6x/158x" is fp16-vs-fp16 arithmetic.
   3. Use KLD plus top-1. Never score an instruction-tuned model on raw WikiText (275.67 vs 8.43).
   4. Keep haystacks clean. The KL band was measured on a table of contents, and a fixed needle is too easy.
   5. `swa_full` inflates RSS and the SWA walk, but did not cause most of the stock slope (corrected, §3.2).
   6. Selector experiments need non-oracle pools, randomized layout and a full-KV arm.
   7. Missing instrumentation must never mean "prune".
   8. Keep the three memory products separate (hot fold, lossy fixed bank, archive-backed hierarchy). Only the archive supports exact recall, and it grows O(T).

   Three rules the product skeptic added:
   - Preregistration seals do not ensure construct validity.
   - Every detector needs a free-confidence baseline.
   - Every number must name its checkpoint.

   Applying all of this to the README, `pyproject.toml`, the KV paper, `FOLD_RUNTIME_README` and `NOVELTY_MAP` takes about a week.

### 5.3 IP

| Item | Rating | Status (verified where marked) | Action |
|---|---|---|---|
| **Force the Fold filing decision** | **MARGINAL** as an asset, but the decision is overdue | The "DO NOT PUBLISH until patent sequencing clears" gate (`ROOT/papers/publication/general_theory_intelligence_consciousness/PUBLICATION_MAP_2026-08-13.md:29-40`, re-opened) has held every Fold result since 07-11. Yet `ROOT/papers/patents` holds only three drafts (`adiabatic_pruning`, `coherence_guided_compression`, `universal_dimensional_threshold`): no Fold draft and no filing receipt (re-listed) | Decide within about 2 weeks. Either file one cheap provisional that bundles the three narrow elements, purely to keep the freedom to publish, or choose a deliberate defensive publication of the benchmark. The USPTO basic provisional fee is $65 (micro entity) to $325 (large entity) per `…/universal_dimensional_threshold/FILING_TODAY.md:47-49`. Counsel drafts |
| Narrow Fold elements: (a) exact per-row inverse inside position-deterministic power-of-two bins; (b) exact RoPE conjugation of the second-cumulant bin correction; (c) differentiable parallel-fold distillation surrogate | **MARGINAL** | None has a measured benefit. (a) is not the shipped default. (b) is not wired in and is net worse unconditioned. (c) rests on one 0.6B model. RetroInfer and SpeCache already cover the "both representations" premise | Strengthen claims only after H2 measures a benefit |
| **τ_death is already public** | **USEFUL** (settles a question) | `project-89/coherence-lattice-alpha` is public (`SP/value/cla_repo.json`: private false, created 2026-04-09). The formula first appears in commit `20e50e0` on 2026-08-19. Fold is not described there. wayfaring and Foundation return 404 without auth | Drop the τ provisional (τ also ties random selection). Have counsel confirm the US grace-period reading. Before any push, confirm both GitHub remotes remain private |

---

## 6. What to stop or retire

| Stop | Rating | Why | Action |
|---|---|---|---|
| Summary representations as a way to save bytes (the September line) | MARGINAL → stop | int8 dominates at fewer bytes (§3.1) | Run the one equal-byte test on the Qwen captures for the record, then stop |
| Authorizer / physics-selector search on transformers | — | Fails outside oracle pools, adversely selected, not replicated | Do not restart it. Move the question to E5 |
| Knife-edge single-global-head merge | **NOT USEFUL** | Per-sample CE is nearly identical at g = 4, 16, 64, 256 and 1024 and across two heads. One sample goes from 0.0 to 7.0-7.4 at about 1.08x compression. That points at the code path. No g = 1 identity control exists | Do not cite. If anyone must, run the g = 1 identity arm first. Shelve the knife-edge paper (**NOT USEFUL**) |
| Deep-capture susceptibility probe | **NOT USEFUL** | Same probably-defective pipeline; n = 26; free confidence does as well or better | Downgrade S15/P1 in `GEOMETRIC_STANDING` and in the paper |
| Phase-guided allocation; `chart_phase` classifier | **NOT USEFUL** | Every arm sits at +8.1 to +8.3 nats in the saturated pipeline. Merge-safety prediction AUC is 0.44-0.59 | Keep the phase map as description only; archive the code |
| `geometric_kv` merge library | **NOT USEFUL** | No method beat a matched control. kvpress ships merging presses | Archive it; the property tests are quick to rewrite |
| CLR KV allocation at 2 bits | **NOT USEFUL** | One draw of 1,016 tokens; uniform 4-bit beats every CLR configuration; KVTuner covers the idea | No action |
| Frozen CLR repair "recovers 0.0" | **NOT USEFUL** | The 0.0 follows mechanically from the rollback rule | No action |
| Receiver-conditioned reversal (R48) as a bridge to memory design | **NOT USEFUL** | Sign flips of an effect near zero (−0.028 mean, against |Δ| 0.59) in a near-chance regime. OR vs R47 1.11 | Do not offer it as a bridge. **Still commit R48 for custody** |
| Target-free CLR damage as support for arm H | **NOT USEFUL** | The Lean theorem already predicts it, and `DRAFT` rule 7 already tests it | No action |
| clr-optimize as a public product | **NOT USEFUL** | Checkable overclaims. `CLC/OPEN_SOURCE_TODO.md` still plans a pip release on the "BKT threshold", a model zoo ("REAP … −0.54% better") and a public llama.cpp CLR fork. Because `fold-kv` sits on top of the CLR branch, publishing the fork carelessly could also disclose Fold | Cancel or rescope the TODO. Correct the README and `pyproject.toml`. Keep the package as an internal harness |
| Rust runtime `CLC/clr_runtime_rs` | **NOT USEFUL** | Not built, last commit 2026-05-11; duplicates llama.cpp, MLX and candle | Archive it |
| GCP cloud runners `FS/scripts/cloud` | **NOT USEFUL** | Infrastructure retired 2026-09-16 | Archive them. Move the custody-gate logic (`fold_gcp_artifact_custody.py`) into the preregistration kit |
| New Lean fold bookkeeping | **NOT USEFUL** for product; **MARGINAL** otherwise | A binary-counter bound; there is no accuracy theorem, and the witness is never constructed | Stop investing. Fix only the memory-layer dependency (C4) |
| The R-series selector variants in `fold_kv` (~8.8k lines) | — | Near chance | Archive them apart from the ~2.7k-line core |
| The "Shannon recovery" name | — | Conflicts with Living Mind invariant 9 (FOLD_SERIES_REVIEW §2.5) | Retire it |

---

## Appendix: what was checked this session

**Re-run read-only this session** (`GIT_OPTIONAL_LOCKS=0`, no fetch)

- **`LC`:**
  - remote is `ggml-org` only;
  - HEAD branch `fold-kv` at `df1494949`;
  - `git branch -r --contains fold-kv` is empty;
  - `clr/coherence-optimizations` is an ancestor;
  - `master..fold-kv` = 37;
  - clean working tree;
  - binaries dated Jul 30.
- **wayfaring:** `check-ignore` gives `.gitignore:82`.
- **`FS`:**
  - HEAD `76c5cdf9e`;
  - 376 status entries in the compression directory (369 untracked, 7 modified);
  - tracking state of every FS path cited above: untracked, modified or clean, as marked.
- **`F`:**
  - HEAD `d6ce82b5`;
  - `origin/main..main` = 2,016;
  - the origin/main ref is `2134b89d` of 2026-08-28.
  - `OscillatorySystemRealization.lean`, `CLRCouplingFieldDynamics.lean` and `OscillatoryStructuralCapitalGrowth.lean` are absent from that ref.
  - Present in that ref: `FlatFoldRuntime`, `ApproximateLockedQuotient`, `WeightedDirectedQuotient`, `FoldRuntimeNPDComposition`, `NPDGeometricCoarsening`, `NestedDepth`, `FoldCurrentIntegrity`, `NestedFoldComplexity`, `FrozenPhysicalCandidateLaw`, `living_mind.json` and the three claim JSONs.

**Re-opened this session**

- **Prior reviews:** `SP/COMPRESSION_REVIEW.md` and `SP/fold_series/FOLD_SERIES_REVIEW.md` (both in full); `SP/value/lens_transfer.md` (in full); `SP/astra_verify/adversarial/NOTES.txt` (this settled the 1.91x vs 2.78x byte figure).
- **CLC documents:**
  - `FOLD_TASK_BATTERY_2026-07-18.md:1-50`;
  - `FOLD_LLAMACPP_PORT_M3_2026-07-09.md:99-135` (the speed arithmetic in §3.2 is mine, from that table);
  - `FOLD_ALLOC_FIX_LADDER_2026-07-10.md:1-24`;
  - `FOLD_RUNTIME_README.md:70-89, 137-152`;
  - `OPEN_SOURCE_TODO.md` (grep).
- **FS documents:**
  - `FOLD_RUNTIME_FIDELITY_AND_REPAIR_PREREG_2026-09-04.md:30-55, 112-124`;
  - `COMPRESSION_CORRECTNESS_AND_GEOMETRY_RESULTS_2026-09-04.md:134-148`;
  - `GCP_RESEARCH_RETIREMENT_2026-09-16.md:30-58`, plus a grep for the bucket name.
- **Foundation:**
  - `L/ApproximateLockedQuotient.lean:90-100` and the declaration lines;
  - `L/OscillatorySystemRealization.lean` (grep for `OscillatoryMemoryRealization` / `selector.physical`);
  - `program/claims/{XFER-COMPRESSION-GEOMETRY, LM-ARCHIVE-REPLAY, XFER-OSCILLATOR-IDENTIFICATION, LM-RETENTION-CRITICAL}.json`;
  - the ARCHIVE ladder in `living_mind.json`.
- **Other:**
  - `PUBLICATION_MAP_2026-08-13.md:29-40`;
  - the `ROOT/papers/patents` listing and `FILING_TODAY.md:47-49`;
  - `SP/value/cla_repo.json`;
  - `DRAFT` (grep for Stage 2T).

**Taken from the lens and skeptic outputs without re-opening**

- Test-pass counts: `test-fold-state`; pytest 146/70/24/21/49.
- Counts from the log and code reads: the ladder-log variance lines; the `perplexity.cpp` and `llama-kv-cache-fold.cpp` line references; the `canonical_sha256` and run-script counts; `fold_cache.py:1123`.
- Recomputations: the R3 coverage split (6.55/6.93, 0.60/0.73) and the knife-edge per-sample profile.
- Test and metric figures: the dead-head precision table; the certificate tightness recompute (3.0x); the EXP-LT-217 rung findings; the MLX-LM and kvpress feature notes.

Each comes with its source path in `SP/value/lens_*.md` or in the skeptic verdicts that fed this document.
