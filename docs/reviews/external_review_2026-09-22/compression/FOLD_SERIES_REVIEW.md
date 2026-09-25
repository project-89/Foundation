# Fold series review: geometric folding after July (R1–R48, Lean, intake)

**INTERNAL / pre-patent-filing. Do not paste into external tools, searches or public repos.**

- **For:** the program lead.
- **Date:** 2026-09-22.
- **Scope:** what the parallel July-corpus review cannot see:
  - the wayfaring branch `codex/fold-shannon-recovery` ("FS"): R1–R48, committed 07-30 → 09-03, plus uncommitted work up to 09-16;
  - the `fable-geometric-transfer` worktree (branch `codex/nds0-carrier-stream-v1-2`, "FG");
  - the Foundation Lean formalization of Fold;
  - the Foundation compression intake.
- **Method.** Read-only throughout: no git state changes, no model runs, no downloads, no web searches. The inputs were:
  - three sibling notes (`r_series.md`, `lean_fold.md`, `topology.md`);
  - nine per-run verifications (R3, R6, R17, R18, R34, R36, R37.2, R45, R48), each of which recomputed from raw artifacts where they exist;
  - my own re-checks this session.
  - §8 lists which numbers I recomputed or re-opened myself and which I took from a sibling without re-opening.

**Path shorthands**
- `BASE` = `/Users/parzival/workspace/oneirocom/project89/worktrees/fold-shannon-recovery/06_intelligence/coherence_lattice/coherence-lattice-compression`
- `DA` = `BASE/docs/analysis`
- `OUT` = `BASE/out/cloud_runs`. This directory is gitignored by `06_intelligence/coherence_lattice/.gitignore:40`.
- `F` = `/Users/parzival/workspace/foundation-main` (HEAD `d6ce82b5`)
- `L` = `F/Foundation/Rung0_Substrate`
- `SP` = `/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-intelligence-coherence-lattice-foundation/89541405-bcd3-4b07-922d-bb4d6b4daa5d/scratchpad/compression_review/fold_series`

**Plain-language glossary**

| Term | Meaning |
|---|---|
| **Fold** | A KV cache that keeps the last 256 tokens exact and squeezes older tokens into a logarithmic number of summary "bins". |
| **Fold floor** | Fold with nothing restored. |
| **Unfold** | Put one or more exact old rows back into the live cache. |
| **Native** | Choose which rows to unfold by the model's own query–key similarity. |
| **Physical route** | The physics-derived selectors: phase, current, coherence, resonance and similar. |
| **Authorizer** | The rule that decides *whether* to unfold at all. |
| **Relation-oracle pool** | A candidate list the experimenter builds from the answer's own label, so it contains only facts of the right relation type. |
| **NLL, nats/token** | Teacher-forced loss on the answer sentence. A negative difference means the arm helped. |
| **Active cell** | A cell where the selector chose to act. Everywhere else it falls back to native. |

---

## 1. Bottom line

1. **The work exists, but almost none of it is on wayfaring main.**
   - FS is 418 commits ahead of wayfaring HEAD and fully pushed.
   - Behind it sits an uncommitted 2.6 GB tail in the FS worktree that exists nowhere else (§5).
   - The worktree named `fable-geometric-transfer` holds Living Mind work, not folding.

2. **The experimental discipline is real, and the reported numbers are honest.**
   - I re-checked nine load-bearing runs. In every one, the frozen decision rule was applied as written. Three of those verdicts cost the authors a pass: R3's worst-cell neutral clause, R17 at 5/6 gates, and R6's authorizer.
   - Wherever the raw rows are on disk, every headline number reproduces exactly, typically to 0.0 or 1e-12: R3, R6, R34, R36, R37.2, R45, R48.
   - R17's and R18's sealed plans rebuild byte-for-byte without a model. Their outcome rows exist only in a private bucket.

3. **The one large positive is exact recall, not semantic memory.**
   - In R3, folding costs +6.99 nats/token against full attention, and unfolding 8 rows recovers 58% of that.
   - But recovery is **95%** in the 79/144 cells where the unfolded rows contain part of the answer sentence, and **9%** in the other 65.
   - Where neither native nor random selection touched the answer (61 cells), native was 0.15 nats/token *worse* than random.
   - The R3 result doc's framing, "those rows causally repair", is not supported for broadly related rows.

4. **The related-memory effect is small and partly generic.**
   - R17's own verdict is **NOT-CONFIRMED** (5 of 6 gates).
   - Of its −0.351 vs the floor, −0.152 is what unfolding an *unrelated* fact also gives. The relation-specific part is −0.199 vs unrelated, and it ties a shuffled same-relation pick (−0.054, CI crosses 0).
   - The "related" candidate is chosen from the answer's label. Same-relation neighbours share 13.7% of the answer's words; unrelated ones share 5.2%.

5. **The physics-derived selectors win narrowly inside oracle pools and lose outside them.**
   - Inside the pools:
     - R34 and R36 pass. Their all-cell gains are 0.025–0.033 nats/token on a floor of about 9.4.
     - R36's advantage over random has a t-interval that crosses zero, and one cluster carries it.
   - Without the pool:
     - R37.2 found the right relation in 1 of 32 active cells.
     - On the R45 banks the route is worse than native: by 0.244 over 104 units, and by 0.302 on the 129 cells where it fires. It is also worse than an equal-budget random pick.
     - In R48 the route is no better than doing nothing (+0.012 vs floor) and 0.239 worse than native.
   - The only replication ever attempted of a passing law (R25 replicating R24) failed.

6. **Why nothing deployable emerged (my inference; the numbers are in §2.3).**
   - From R16 on, the answer itself is forbidden from unfolding. Every arm then sits at 9.2–11.5 nats/token.
   - That is closer to a uniform guess over Gemma's 262,144-token vocabulary (12.48) than to R3's full-attention level (1.16).
   - The selector contests were fought over 0.3–4% of a loss that stays near chance. The design removed the one effect that is large.

7. **No run was ever compared with a published KV-cache method, and no numbered run after R15 has a full-attention arm.** So no post-R15 result says how much of the folding gap it closes.

8. **Lean.**
   - The 11 fold files (4,955 lines) are sorry-free, and the memory bound is a real theorem.
   - But every runtime-facing theorem is conditional on a certificate that nothing constructs. The headline top-1 theorem does not distinguish candidates, and its error budget grows with context length.
   - No theorem bounds accuracy. The Lean "repair gate" passes on R35 data even though R35's preregistered gate was NO-GO.

9. **Custody is the most urgent operational risk.**
   - Uncommitted: 2,767 untracked files (2,607,014,251 bytes) plus 8 modified tracked files. A further 309 MB sits in the gitignored `OUT`, and it holds the R34 raw evidence and the R36 per-cell rows.
   - Also only local: the R48 result, the September pivot, and the donor bytes the Foundation intake cites by hash.
   - 9 of the files exceed 100 MiB.
   - Five runs have no committed result document.

10. **Recommendations, in order.**
    1. Secure custody today (§5).
    2. Do not restart the authorizer search.
    3. Run one preregistered benchmark built around exact-recall unfolding against full KV, a plain window, StreamingLLM, SnapKV and a Quest/InfLLM-style retrieve-everything baseline at equal live budget (§6).
    4. Fix the reporting errata in §3.3.
    5. Before anything else is pushed, confirm that both GitHub remotes are private (§5).

---

## 2. The arc, July → R48, in plain language

### 2.1 The question

Fold keeps memory small by summarizing old context, and summaries lose facts. Every run in the series asks some version of one question: can the model **unfold**, cheaply and without labels, the few old entries that matter now, **without harming unrelated text**?

### 2.2 What happened, phase by phase

**Phase 1 (07-30, R1–R5): retrieval and repair both exist, but always-on unfolding is unsafe.**
- R1 and R2 were offline scoring on a Gemma-4 26B harvest.
- From R3 onward, every run uses `google/gemma-4-E2B-it`.
- R3 showed large repair and failed its neutral-safety clause. My re-reading of the repair is in §1.3.
  - The doc reports only the worst neutral cell (+1.53 vs a +0.05 ceiling).
  - In fact 10 of 48 neutral cells break the ceiling, and the rotate-16 placement averages +0.54 (`SP/r3_verify/recompute_out.txt`).
- R4 and R5 tried to abstain. They either rarely opened or harmed a hard negative.

**Phase 2 (08-01 → 08-07, R6–R13, cloud runs): finding memory is easy; deciding when to open is hard.**
- R6 on a fresh bank (my recompute from `DA/fold_retrieval_authorization_unfold_r6_results.json`):
  - Top-8 contained a same-relation non-answer fact in 264/288 cells; matched random did so in 165/288.
  - Top-8 contained **the answer fact itself** in 244/288 cells; random did so in 24/288.
  - The consensus authorizer opened on 14/288 cells, 13 of them for the exact answer. It did no better than exact-budget random.
- R7 died operationally.
- R8–R11 were voided *before scoring* because of leaks (length, question marks, a shared second word) and one late randomness beacon. This is good practice.
- R12 and R13 searched 1,148 and then 47,264 candidate laws. None passed.

**Phase 3 (08-07 → 08-12, R14–R19): measuring causal effect directly.**
- R15 is the last numbered run with a full-attention arm. The R16 design records that "cells with no exact-target selection showed only a small generic recovery" (`DA/FOLD_R16_EXACT_EXCLUDED_BROAD_MECHANISM_DESIGN_2026-08-10.md:17-22`).
- **R16 then excluded the answer from unfolding, and every later run kept that exclusion.**
- R17 (NOT-CONFIRMED, 5/6) and R18 (a descriptive atlas) measured what related neighbours do; see §1.4.
- R18 has no numeric decision rule, and its four "discriminator" verdicts are hard-coded in an analysis script committed after the run.

**Phase 4 (08-13 → 08-26, R20–R34): physics-derived selectors on fresh synthetic banks.**
- Candidates tried: path deformation, phase order, current integrity, transitive triads, margin locks, dynamical robustness and continuous certificates.
- NO-GO: R21, R22, R23, R25, R27, R30, R32.
- R24 "passed all seven gates", but the only committed evidence is one sentence (`DA/FOLD_R25_CURRENT_INTEGRITY_REPLICATION_PREREGISTRATION_2026-08-18.md:5`), and its exact replication R25 failed.
- R31 supported selection *stability* only.
- R34 was the first fresh-bank causal support. Its all-cell upper bound was −0.000355.

**Phase 5 (08-26 → 08-28, R35–R37.2): beat random, then remove the oracle.**
- R35 and R36 beat an equal-budget random same-relation pick. R35 failed its own damage test; R36 passed 12/12 gates.
- **R37.2 removed the relation-oracle pool.** The route then found the right relation in 1 of 32 active cells, and native found it in 27. On NLL they tied.
- The authorizer fired mostly where native was already right, which is adverse selection.

**Phase 6 (08-28 → 09-03, R38–R48): autopsies and anatomy.**
- Six label-free scoring ideas were tried on already-used data, with AUC 0.48–0.58.
- The fresh three-shard confirmation **R45 failed** (AUC 0.548), and the route it would have authorized was itself net harmful (§1.5).
- R46–R48 show that the same retrieved fact helps in one arrangement of the context and hurts in another:
  - R47 found 283/625 fixed-fact work reversals.
  - R48 found 202/720 benefit reversals, only weakly tied to R47's (86/253 = 34.0% vs 97/306 = 31.7%; odds ratio 1.11).

### 2.3 The design turn at R16, in numbers

All values are mean teacher-forced NLL in nats/token on the answer sentence.

| Run | Answer may be unfolded? | Fold floor | Native unfold | Best other arm | Full attention | Source |
|---|---|---:|---:|---:|---:|---|
| R3 | yes | 8.156 | 4.086 | — | **1.165** | `SP/r3_verify/recompute_out.txt` |
| R34 | no | 9.379 | 9.270 | deployed 9.245 | not run | `SP/r34_verify/recompute_stdout.txt` |
| R36 | no | 9.357 | floor −0.116 | — | not run | `SP/r36_verify/recompute_r36_out.json` |
| R37.2 | no | — | floor −0.077 | — | not run | `SP/r37_2_verify/recomputed.json` |
| R48 | no | 11.475 | 11.224 | fixed native 11.160 | not run | my rerun of `SP/r48_recompute.py` |

- **Reference point.** A uniform guess over the vocabulary scores ln(262,144) = 12.48 nats/token. The vocabulary size comes from the logits shape `[960, 262144]` at `DA/FOLD_R41_NATIVE_CHORD_CONSERVATIVE_AUTOPSY_PREREGISTRATION_2026-08-29.md:92`.
- **Reading (inference).** After R16, the model cannot produce the answer in any arm, and the selector differences are at most a few tenths of a nat.
- **Two things follow:**
  1. A good authorizer was always going to be statistically hard to find.
  2. The benefit being measured is mostly priming: template words, topic, and generic "any extra context" effects. It is not memory repair.
- **Credit.** R36's gain is not lexical. The deployed and native picks have equal word overlap with the answer, and only 1 of 224 sibling pairs shares a content word (`SP/r36_verify/lexical_r36_out.json`).

### 2.4 Where it stands

**On 09-03 (committed HEAD `76c5cdf9e`):**
- R48 appears only as launched.
- Its untracked result doc concludes: "Candidate recovery alone cannot supply our invariant authorizer." It adds: "No universal semantic law, full-KV dominance, Shannon repair … or larger-model transfer is claimed" (`DA/FOLD_R48_FIXED_FACT_QUALITY_RESULT_2026-09-04.md:77, 93-94`).

**After 09-03 (uncommitted, 09-04 → 09-16).** The work pivoted from *which rows to unfold* to *how to summarize a block better*.
- **SmolLM2-135M.** Keeping the nonlinear response of per-block covariance modes cut median attention-output error 4.56× at 512 tokens and 5.46× at 2,048, relative to the linear response. The doc calls it "an error reduction, not speedup" (`DA/FOLD_NONLINEAR_MECHANISM_2026-09-12.md:27-29, 154-157`).
- **Qwen3-8B on 8 LongBench contexts** (`DA/FOLD_SCALE_STAGE1_READOUT_2026-09-13.md:53-60`; `BASE/artifacts/fold_scale_stage1_readout_20260913/result.json`):
  - Median projected error: nonlinear 7.62%, linear 24.67%, random modes 30.47%. Nonlinear wins 240/240 projected rows, but the rows are dependent.
  - The representation costs **2.78× the native KV bytes**. The artifact's own status is `MECHANISM-SUPPORTED-CURRENT-CANDIDATE-EXCEEDS-NATIVE-KV-BYTES`, with `no_new_speed_or_quality_measurement: true`.
- **Retirement.** The GCP research machines were retired on 09-16 (`GCP_RESEARCH_RETIREMENT_2026-09-16.md`, untracked, per `topology.md`).

### 2.5 What "Shannon recovery" in the branch name means

1. **Original meaning:** the weight-repair optimizer `clr_optimize/shannon_recovery.py` in the Gemma-4 26B pipeline.
   - The R1 guard passed as an implementation, but the 26B test never ran.
   - The R2 protocol was judged unable to answer its own question.
   - R2.1 was frozen but deferred because the checkpoint was missing.
   - **No 26B repair ever ran on this branch.**
2. **Later meaning:** from R35 on, the phrase meant recovering Fold-caused answer loss, and R35 failed that gate.
3. **Recommendation:** retire the phrase. Living Mind invariant [9] forbids treating Shannon entropy as a synonym for other quantities (§7).

---

## 3. Scorecard of load-bearing results

**Tier definitions**
- **T1:** preregistered, fresh data, verdict applied as frozen.
- **T2:** preregistered, but on already-used data or with no numeric decision rule.
- **T3:** exploratory or autopsy.
- **X:** no committed result.

**What "Checkable" means.** No outsider can check any of this today, because both repos are internal and pre-filing. The column therefore asks something narrower: can someone *with repo access* recompute the result from committed files alone?

### 3.1 Table

| Result | Plain claim | Frozen verdict | Reproduces? | Baselines run | Tier | Checkable from committed files? |
|---|---|---|---|---|---|---|
| **Memory bound** (`L/FlatFoldRuntime.lean:360`) | Live cache ≤ 256 + log₂T + 1 entries | proven | Proof, plus runtime test `test_fold_cache.py:39-49` | n/a | math | **Yes.** Not a quality claim. It excludes unfolded rows and eviction overflow. |
| **R3** | Unfolding 8 rows recovers 58.2% of a +6.99 nats/token folding gap; 134/144 cells improve | **FAIL 6/7** (neutral +1.53 vs +0.05) | **Yes, exactly** (sha256 `780718c2…98ccd`). Recovery is 95% where the answer is covered, 9% where it is not | **Full KV**, floor, stable random, deranged, neutral | T1 (fail) | **Yes.** The best in the series. |
| **R6** | Top-8 finds a related fact in 264/288 cells (random 165/288); authorizer opens 14/288 | **PREREQUISITE-FAIL** | **Yes, exactly**, including both bootstrap hashes | Floor, matched and exact-budget random | T1 (fail) | Yes. The "signed" terminal ships its own key, so it proves consistency, not authenticity. |
| **R17** | Related non-answer fact −0.351 vs floor, −0.199 vs unrelated | **NOT-CONFIRMED 5/6** (ties shuffled) | **Partly.** The plan replays byte-exact; outcome rows exist only in private GCS | Floor, unrelated, shuffled, two neutral sets | T1 (fail) | No. Uses an oracle relation. About 43% of the effect is generic unfolding. |
| **R18** | 73.8% of neighbours help; score does not predict utility (r ≈ 0); best-neighbour oracle −0.871 | No decision rule | **Partly.** Plan rebuild matches the file hash `5699babc…`; outcome rows private | Floor, best-of-k oracle | T2 | No. The oracle is a best-of-3-to-7 statistic. |
| **R24** | "Passed all seven gates" | — | **Failed replication (R25)** | — | **X** | No. One sentence in the R25 prereg; the same numbers sit uncited in a Lean docstring. |
| **R34** | Coherence-lock route beats native on 37 active cells (−0.224, 27/37); all-cell −0.0246 | SUPPORTED | **Yes, to 1e-12** | Floor, native | T1 (narrow) | **No.** Rows are in gitignored `OUT`. Cannot show that the coherence lock adds value. |
| **R35** | Beats exact-budget random; damage not identifiable | NO-GO (damage) | Not re-verified | Floor, native, random | T1 (mixed) | Partly |
| **R36** | Beats native (−0.322) and random (−0.214 [−0.425, −0.018]) on 36 active cells / 15 clusters | **SUPPORTED 12/12** | **Yes, exactly** | Floor, native, exact-budget random | T1 (narrow, fragile) | Summary only; rows in `OUT`. The t-interval vs random is [−0.450, +0.022]. |
| **R37.2** | Without the oracle: relation hit 1/32; ties native on NLL | **NO-GO** | **Yes, exactly** | Floor, native, random | T1 (clean negative) | Summary only; raw files untracked |
| **R45** | Fresh 3-shard authorizer test: AUC 0.548 | **NO-GO** | **Yes, exactly**, plus an independent re-join with 0 mismatches | Floor, native, random, chance | T1 (clean negative) | Yes for the gates; causal inputs untracked |
| **R48** (uncommitted) | The same fact's benefit reverses sign in 202/720 re-arrangements | Descriptive; no gate | **Yes**; frozen-analysis replay byte-identical | Floor, natural native, fixed native | T2 | **No.** Untracked. |
| **Qwen3-8B stage 1** (uncommitted) | Nonlinear mode response has about 3× lower attention error than linear | Development | Numbers re-read | Exact attention, linear, random modes | T3 | No. It also costs 2.78× native KV bytes. |

**Scale in context**
- R34: the all-cell gain is 0.26% of the per-token floor.
- R36: it is 0.36%.
- R3: the full-KV gap closed is 58%.

### 3.2 What the input arc summary gets right, and what it should change

**Right**
- There is no deployable authorizer.
- R34 and R36 are narrow wins in oracle pools, with bounds that barely clear zero.
- R37.2 and R45 fail.
- No published baseline was ever run, and no full attention after R15.
- Custody of R48 and the September work is at risk.
- R17's layer mismatch is real: the prereg says `(10,13,15)` at `DA/FOLD_R17_BUDGET_ONE_CONFIRMATION_PREREGISTRATION_2026-08-11.md:35`, while the code enforces `(4, 9, 14)` at `BASE/clr_runtime/fold_kv/retrieval_authorization_unfold_r6.py:30`.
- The recomputed −0.244 (R45) and −0.239 (R48) both hold.

**Should change**
- **"R3 showed unfolding really repairs answers."** Say instead that R3 shows unfolding the rows *that contain the answer sentence* restores copying it: 95% recovery where covered, 9% otherwise. It does not show broad semantic repair.
- **"R17 confirmed."** The frozen verdict is **NOT-CONFIRMED** (5/6). Of the −0.35, −0.15 is generic unfolding. The relation label comes from the answer. Same-relation neighbours share 2.6× more of the answer's words, so topic or template priming is not ruled out. The intervals cluster over 24 facts, not 8 relations.
- **"R18: the score does not rank neighbours."** Almost. Rank-1 beats the all-neighbour mean by 0.08, so there is a weak rank-1 edge and nothing beyond it. Also, "−0.35 as a class" is the rank-1 value; the class mean is −0.27.
- **R36.** Add that 17 of the 36 active cells win against random, 7 tie and 12 lose. The median active difference vs random is exactly 0. Dropping the best cluster moves the mean to −0.140, and the percentile upper bound then crosses zero.
- **R45.** Add that the route was worse than native (+0.302 [0.132, 0.482]), worse than random (+0.169) and roughly equal to the floor (+0.133) on its 129 active cells. So R45 is also a fresh failure to replicate R37.2.
- **R48.** Add that the natural route is no better than the floor (+0.012; 381 better / 483 worse) and the fixed-fact route loses to fixed native by −0.322 (228 / 522 / 114). All arms sit between 11.16 and 11.48 nats/token.
- **Missing result documents.** R32's adjudication does survive, but only locally, in gitignored `OUT/fold_r32_20260825t_receipt_repair2/evidence/fold_r32_adjudication.json` (status `R32-SINGLE-QUERY-CAUSAL-NO-GO`, sha256 `ff90ad2e…`). R16, R26 and R29 have only launch state and source tarballs locally. R24 has nothing.

### 3.3 Reporting errata for the program to fix (none reverses a verdict)

1. **R3 result doc.**
   - It claims that broadly related rows "causally repair" (`DA/FOLD_NATIVE_SEMANTIC_UNFOLD_R3_RESULTS_2026-07-30.md:42-45`).
   - It omits the exact-target breakdown and the 10/48 neutral ceiling breaches.
   - It omits KL and first-token NLL, which the prereg asked for and which are in the JSON (KL to full: floor 6.06, native 2.87, random 4.94).
2. **R17 prereg.** The layer text should read (4, 9, 14).
3. **R18.**
   - The discriminator verdicts are literals in `…r18_model_free_autopsy.py`, committed after the run.
   - The within-cell Pearson is computed but not reported.
   - The "variance decomposition" is really a set of overlapping marginal η² values.
4. **R34.** The claim ceiling "DEPLOYABLE-SINGLE-QUERY-BUDGET-ONE-CAUSAL-SUPPORT" overstates a result that depends on an oracle pool.
5. **R37.2.**
   - It mixes cell means with cluster intervals; in the handoff section, the paired mean and its CI centre have opposite signs.
   - It omits the 4 physical = random ties that the prereg required it to report.
6. **R45.** The doc and ledger say 6 high-score placements; the correct count is 5 (rotate-40 has none). The gate needs 4, so the verdict is unaffected.
7. **R48.** The doc omits:
   - the prereg-required observed-work table (93/283 vs 109/342);
   - the per-shard spread (20.4% to 33.3%);
   - the fact that the route is no better than the floor.
8. **Portability.** On macOS, the strict replay fails on 2 of 912 (R17) and 2 of 240 (R18) score vectors, off by 8.9e-16. The cause is last-bit rounding in `(v-m)**2`. An outside replicator will hit this.

### 3.4 Credit where it is due

- **Discipline that is genuinely unusual.** Pre-reveal voids in R8–R11. No rescue of R17 at 5/6. A self-reported law/code mismatch in R19B. A float16 precision enclosure before interpreting R47. A byte-identical R48 replay.
- **Clean freeze-then-run timing.** R36's prereg was committed 2 minutes before launch. R37.2's law 2 minutes before the run. R34's gates were unchanged after freeze.
- **Clean, informative negatives.** R6 separated retrieval from authorization. R37.2 cleanly killed natural relation discovery. R40–R45 killed six response-score variants without refitting.

---

## 4. What the Lean fold formalization certifies, and what it does not

**Inventory**
- 11 files in `L`, 4,955 lines (re-counted).
- Zero `sorry`, `admit` or `native_decide`, and no `axiom` declarations. The only textual hit is a "no sorry" docstring at `NestedDepth.lean:74`.
- All files are on `origin/main`. `FoldRuntimeNPDComposition.lean` was last changed at `333ff846` (08-27).
- `lean_fold.md` reports 26 registered nodes, all `proven`. I did not rebuild.

### 4.1 Certified, and it matters

| Result | Location | Note |
|---|---|---|
| Live cache ≤ W + log₂T + 1 | `FlatFoldRuntime.lean:360` | A genuine consequence of the binary-counter bookkeeping. |
| Merges conserve mass and order; unfold followed by refold restores state exactly | `FlatFoldRuntime.lean` (see `lean_fold.md` §2.1) | |
| Exact recall costs O(T) archive storage, separate from the O(W + log T) live set | `frontier_archiveNodeCount_le_twice_historicalMass` | An honest statement worth keeping in any external write-up. |
| Computable error bound for approximately locked clusters | `ApproximateLockedQuotient.lean:96` | |
| Sharp minimum-eigenvalue coercivity | `FoldCurrentIntegrity.lean:163/184` | |
| Rank-25-of-32 threshold is deterministic | `FrozenPhysicalCandidateLaw.lean:546` | Matches R35 data on 288/288 cells (`lean_fold.md` F8). |
| NPD depth ≤ N | `NestedDepth` | Explicitly declines to claim log N. |

### 4.2 Not certified, or weaker than it reads

- **No accuracy theorem.** Nothing bounds the attention-output error, KL, perplexity or NLL of folded versus exact attention.
  - The unmerged Foundation intake `1ccb10d5` *proposes* a finite softmax folding-error bound.
  - Its empirical check holds in 122/122 cases but is loose: median bound/error is about 19× at key radius 0.001 and about 278,000× at radius 3.0 (`topology.md` §3).
- **Nothing is instantiated.** `FoldRuntimeNPDCompositionWitness` is never constructed. Its only uses outside its own file are as structure fields in `OscillatorySystemRealization.lean` and `OscillatoryStructuralCapitalGrowth.lean` (re-grepped).
- **F1: the headline top-1 theorem does not model per-candidate folding.**
  - `quotient_steps_are_hierarchy_steps` (`FoldRuntimeNPDComposition.lean:190-191`) forces every candidate's folding step to be *the same* hierarchy step.
  - The theorem therefore certifies an arbitrary per-candidate function of one shared number.
  - `lean_fold.md` sketches that constant scores satisfy the witness. That sketch is not machine-checked.
- **F2: the O(log) work bound does not cover the certified decision.** The deployed winner comes from scoring all ⌈T/W⌉ candidates with full-set normalization.
- **F3: the error budget grows with context length.** `uniformLocalError` *sums* over candidates (`NestedFoldComplexity.lean:447-452`, re-read). That is a factor of 2,048 at T = 524,288, W = 256.
- **Frontier gaps.**
  - Insertion is a premise, not a computed step.
  - The popcount equality that the runtime test checks is unproved.
  - The live bound excludes unfolded rows (capped at 64) and eviction-barrier overflow.
- **Exact recall differs between Lean and runtime.** In Lean it is true by typing. The runtime keeps a flat float16 host store and retrieves by top-1 cosine (`lean_fold.md` F5).
- **Premise mismatch with data.** R25's measured work budgets are signed, but `FoldCurrentIntegrity` requires them to be nonnegative.
- **Uncited numbers.** The R24 figures in the `FoldCurrentIntegrity.lean:29-31` docstring (288 cells, 30 authorized, mean −0.0378295) appear in no committed compression artifact at FS HEAD. I checked with `git grep` on HEAD.
- **The Lean repair gate is weaker than the empirical gate** (`lean_fold.md` F8; not re-run by me).
  - All five per-cell conditions hold together in only 8/28 R35 active cells.
  - The summed version passes (ratio 5.737), yet R35's preregistered gate was NO-GO.
- **Overstatement in a consumer.** `OscillatorySystemRealization.lean:341-342` calls this witness "the already-completed Fold/NPD composition witness" and promotes it to the system's memory layer, using the sum-over-candidates envelope. "Already-completed" overstates what exists.

### 4.3 Suggested fixes, in order

1. Give each candidate its own folding path, and bind the folded score to runtime output.
2. Replace the sum over candidates with a max.
3. Tie the work bound to how the decision is actually computed, or say openly that it needs full-set scoring.
4. Add a computable insertion step, the popcount theorem, and a checker over runtime-emitted frontier JSON.
5. Add one accuracy-facing theorem. The Jensen under-weighting direction of the log-mass bin readout is signed and testable.
6. Allow signed work in `FoldCurrentIntegrity`, or record that R25's states fall outside the type.
7. Register the runtime-facing theorems. Fix the stale "not integrated" ledger flag: the donor files are byte-identical on Foundation main. Cite or remove the R24 numbers.

---

## 5. Custody risk

| # | Where | What exists only there | On a remote? | Verified |
|---|---|---|---|---|
| 1 | **FS worktree, untracked** | R48 result and readback; the 09-04 → 09-16 pivot (28 docs in `DA`, 20 new `clr_runtime/fold_kv` files, scale pilot); the Foundation intake's donor bytes; GCP retirement records; R37.2 raw result/plan/selection/checkpoint; R45 causal inputs | **No** | 2,767 files, 2,607,014,251 bytes; **9 over 100 MiB**, the largest two `size-envelope*.bin` at 314,572,800 bytes each (recounted this session) |
| 2 | **FS worktree, modified tracked** | Ledger (`COMPRESSION_EXPERIMENT_LEDGER.json`), `shannon_recovery.py` and 6 others | **No** | 8 files, +996/−291 |
| 3 | **FS gitignored `OUT`** | R34 raw evidence; R36 per-cell rows; R32 adjudication; R17/R18 launch inputs | **No** (the bucket holds copies) | 309 MB, 355 files |
| 4 | Private GCS bucket | R17/R18 outcome rows; R45 raw matrices | Cloud only; VMs retired 09-16 | Per the verifications and `topology.md` |
| 5 | FS branch, committed | R1 → R48 launch | Yes | 0 ahead / 0 behind origin (re-checked) |
| 6 | FG branch | 95 post-07-29 Living Mind commits and 2.3 GB of CC-1 raw data | **No**; the tree survives as a squash snapshot minus `cc1_raw` | `topology.md` §1.3 |
| 7 | `codex/video-folding-program` | 27 commits (08-27 → 09-03) | **No** | `topology.md` §2 |
| 8 | Foundation intake `1ccb10d5` | Two formal proposals | **No**, and unmerged | `topology.md` §3 |
| 9 | Foundation main | The Lean fold files are safe on `origin/main`; local main is 2,016 commits ahead | Fold files yes; later state no | `topology.md` §3 |

**Hazards**
- **One cleanup destroys a lot.** A single `git worktree remove` or `git clean -x` on FS permanently destroys:
  - R48;
  - the September pivot;
  - the R34 and R36 per-cell rows;
  - the only bytes that the Foundation intake's hashes resolve to. The committed `shannon_recovery.py` hashes to `31437b42…`, not the cited `caea410f…`.
- **Five runs have no committed result document:** R16, R24, R26, R29 and R32. R24 matters most, because its numbers feed a Lean docstring.
- **Patent timing.** The novelty map says to file before any public disclosure, and it lists "open-source commit to a public repo" as disclosure (`BASE/docs/analysis/NOVELTY_MAP_2026-07-11.md:52`).
  - The fold runtime source is pushed to `git@github.com:Viridientia/wayfaring.git`.
  - The Lean files are pushed to `git@github.com:project-89/Foundation.git`.
  - I could not check repo visibility without an external call. **Confirm both are private.**

**What to do, in order**
1. **Today.**
   - Make a new commit on FS containing all text, code and small JSON from the worktree, and push it.
   - Include the `OUT` evidence for R32, R34 and R36: each file is under 3.4 MB.
   - Move the 9 over-limit files to the bucket or LFS, and commit a manifest of their SHA-256 values and object generations.
2. Push `codex/video-folding-program`. Give FG an upstream or an archive ref so its prereg-before-result order is kept. Put `cc1_raw` in the bucket with a hash manifest.
3. Push the Foundation intake after the donor bytes are committed, and re-cite committed blobs. Push Foundation main.
4. For R16, R24, R26, R29 and R32, either commit result docs from the bucket evidence or mark them "result not preserved".
5. Decide what, if anything, from Fold should reach wayfaring main. So far nothing has: 0 patch-equivalent commits.

---

## 6. The most externally checkable result, and the smallest benchmark that would make it credible

### 6.1 Which result: R3

**Why R3.**
- It is the only result that combines:
  - a **public model** (`google/gemma-4-E2B-it`, pinned revision);
  - a **full-attention reference**;
  - a simple metric;
  - a committed, hash-verified JSON (13.4 MB, sha256 `780718c2…98ccd`) from which every number reproduces exactly;
  - frozen code and data sufficient for a rerun.
- It is also the claim that the program's own novelty map ranks first, "index-triggered unfold" (`NOVELTY_MAP_2026-07-11.md:17`). The same map rates the O(log T) cache itself as "incremental" against StreamingLLM, CaM and exponential histograms (line 40).

**What it shows, stated neutrally:** unfolding exact rows that contain the answer restores the model's ability to reproduce it. This is exact recall.

**What an outside reviewer will immediately object to**
- The facts are synthetic.
- The task is paraphrase-queried copying.
- R3's semantic bank keeps only about 39% of the evicted 32-token windows, and holds the full answer span in only 54/144 cells.
- Eight rows are always unfolded.
- The neutral-harm clause failed.
- There is no published baseline.

**Runner-up: the Qwen3-8B stage-1 error result.** It uses a public model and public LongBench contexts, but it is uncommitted, measures error rather than quality, and needs 2.78× the native bytes.

### 6.2 The minimal outside-credible benchmark

Running this privately is not a disclosure; only publishing is.

**Setup**
- **Models:** `google/gemma-4-E2B-it` (pinned) and Qwen3-8B (already pinned in the September work).
- **Data** (public, naturally long, grouped by document):
  - an exact-recall task, either a single-needle or multi-key task in the RULER style, or the LongBench contexts already pinned;
  - held-out long-document text for NLL;
  - neutral continuations, to measure harm.
- **Context length:** about 6k tokens, the R6 scale, which the existing harness already runs. Add one longer setting.

**Arms.** All arms except full KV use the same live budget: 256 exact rows plus exactly as many other live entries as Fold uses, counting both bins *and* unfolded rows.

| # | Arm | What it isolates |
|---|---|---|
| 1 | Full KV | The ceiling |
| 2 | Fold floor | What folding alone keeps |
| 3 | Recent window; StreamingLLM (sinks + window) | Whether the bins beat a plain window |
| 4 | SnapKV; H2O | Published query-aware and heavy-hitter eviction |
| 5 | Retain-all host store plus query-aware top-k block retrieval at the same unfold budget, with no bins (Quest/InfLLM-style) | Retrieval without folding. R3's gains came from retrieval, so this arm decides the novelty question |
| 6 | Fold plus unfold, using the runtime's full host archive, not R3's bounded bank | The program's method |

**Metrics**
- Fraction of the full-KV gap closed.
- Exact-recall accuracy.
- Neutral harm, reported as the worst cell *and* the share of cells over a ceiling (R3 showed that both matter).
- Live bytes.
- Latency, only if a speed claim will be made.

**Rules**
- Preregister.
- Keep development and confirmation document sets disjoint.
- Use a cluster bootstrap by document.
- Report per-model results.

**Decision rules**
- The bins earn their place only if arm 2 beats arm 3.
- The dual-representation mechanism earns its place only if arm 6 beats arm 5 at equal budget.
- Any claim of "fraction repaired" must use arm 1.

**Why this is the right size**
- It needs no new selector.
- It reuses the runtime and harness on FS.
- It answers the two questions an outside reviewer asks first, which no run has answered since R15:
  - *compared to what?*
  - *how much of the gap to full attention?*

---

## 7. Relation to the Living Mind thesis

1. **The Living Mind architecture already specifies these experiments, and they were never linked to it.**
   - `F/program/architecture/living_mind.json` (LM-ARCH-V3 3.5.1; north star: "a grounded, persistent, continually learning resonant mind") has an **ARCHIVE** organ with three rungs.
   - All three rungs are `status: open`, `evidence_class: synthesis_only`, `artifacts: []`.

   | Rung | Predicate (nulls) | Fold evidence that maps onto it |
   |---|---|---|
   | **ARCHIVE-1** | Meaning-preserving keys retrieve the correct episode (nulls: exact ID, random key) | **R6:** paraphrase queries put the answer's own rows in the top 8 of 67 in 244/288 cells, vs 24/288 for random (my recompute). R3: native covers answer tokens in 55% of cells, random in 10%. Preregistered, one 2B model, synthetic bank. |
   | **ARCHIVE-2** | Replay causally improves later behaviour (nulls: no replay, random replay; must survive fixed budgets) | **R3:** replaying the right episode recovers 95% of the loss where it is covered; random replay 19% overall. Failed neutral safety. **R17–R48:** replaying a *related* episode gives small, oracle-dependent, context-reversing effects, and fails without the oracle. |
   | **ARCHIVE-3** | Consolidation preserves utility over a lifelong stream (nulls: **unbounded archive**, **recent-only**) | **Untested.** These nulls are full KV and a recent window, exactly the comparisons the series stopped making after R15. §6 is an ARCHIVE-3 test. |

   Attach the Fold evidence to these rungs with honest tiers, rather than leaving it as a separate lane.

2. **The formal memory layer rests on the weakest part of the Lean work.** `OscillatoryMemoryRealization` promotes a witness that:
   - has never been constructed;
   - does not distinguish candidates (F1);
   - carries a margin that grows with context length (F3).

3. **The physics-derived selectors were held-out tests of the oscillator reading of transformers in the memory-selection role, and they failed.**
   - Invariant [10] and THESIS-TRANSFORMER ("geometric resemblance is not mechanistic identity without held-out dynamics and interventions") keep that claim at the frontier until transfer verdicts pass.
   - The R-series *is* such a set of interventions: phase order, current integrity, resonance, basin Lyapunov and response compasses (R19–R25, R37.2, R38, R40–R45). Across banks the result is negative.
   - Record them as failed transfer verdicts for this role, not as open questions. R48's own wording is appropriately careful: "not an empirical identification of a Lohe equation".

4. **Coherence credit.**
   - Invariant [8] credits coherence only by intervention against named nulls.
   - The one place the series credited coherence, R34's coherence-nonweakening lock, cannot show that the lock adds value. The 36 cells that passed the strength lock but failed the coherence lock were never decoded on the physical path (`SP/r34_verify/recompute_stdout.txt`: 73 passed strength; 37 active).
   - THESIS-COHERENCE applies as written: "Correlation or dynamical usefulness does not establish coherence as the causal advantage."

5. **What *is* relevant to the thesis is descriptive.**
   - R46–R48 show that a memory's usefulness depends on the receiving state: the same fact helps or hurts depending on context arrangement.
   - That fits the "KV as delay line / thought as trajectory" framing (FG commit `5e582f774`, a development note with no rung), and it argues for receiver-conditioned memory.
   - But it is an observation on already-used banks, not a test.

6. **Process invariants.**
   - Invariant [7] requires every positive to beat "the strongest preregistered null under symmetric selection budget". R35 and R36 did this *within* the bank, which deserves credit. For a memory system, though, the strongest nulls are full KV and published methods, and neither was run.
   - Invariant [9] is a further reason to retire the "Shannon repair" name.
   - The CC-1 census on FG is Living Mind basin work that only shares the compression directory.

---

## 8. Verification log

### 8.1 Opened or recomputed by me this session

**Git and custody**
- FS HEAD is `76c5cdf9e`, 0/0 against origin.
- Untracked files recounted with `git ls-files --others --exclude-standard` plus `stat`: 2,767 files, 2,607,014,251 bytes, 9 files over 104,857,600 bytes (listed).
- `git diff --shortstat`: 8 files, +996/−291.
- 28 untracked files in `DA`; 20 in `clr_runtime/fold_kv`.
- `OUT` is 309 MB and 355 files. `git check-ignore` confirms `.gitignore:40`.
- The R34 and R36 evidence files exist in `OUT`. R37.2 `checkpoint.json`, `plan.json`, `result.json` and `selection.json` are untracked.
- `OUT/fold_r32_…/evidence/fold_r32_adjudication.json`: status `R32-SINGLE-QUERY-CAUSAL-NO-GO`, sha256 `ff90ad2e…`. `OUT/fold_r16`, `fold_r26` and `fold_r29` hold only launch state and tarballs.
- Remote URLs were read from git config.

**Recomputations**
- **R6**, from the committed results JSON and bank: forced 264/288 broad and 244/288 exact; random 165/288 broad and 24/288 exact; 8 groups of 8 facts.
- **R3**, from `SP/r3_verify/exact_target_rows.json`: 61 cells where neither arm covers the answer, where native minus random = +0.1535 and native wins 25/61. Coverage 54.9% vs 10.4%.
- **R17** lexical overlap: reran `SP/r17_verify/overlap.py` over the byte-exact replayed plan. Mean share of answer words: ranked 0.137, shuffled 0.135, unrelated 0.052.
- **R48:** reran `SP/r48_recompute.py` over the untracked readback. All figures quoted above, including arm means, 864-cell comparisons, both cross-tabs, the bootstrap replay and the replay controls.
- Vocabulary 262,144 from the R41 prereg line 92; ln(262,144) = 12.477.

**Documents and code**
- R3 result doc lines 40-48 (grep).
- R16 design lines 13-24.
- R17 prereg lines 35 and 41-44 and gates 90-95; results lines 15 and 30-40; `retrieval_authorization_unfold_r6.py:30`; `…r16_exact_excluded_scout.py:98`.
- R25 prereg line 5; `FoldCurrentIntegrity.lean:29-31`; `git grep` for `-0.0378295` at FS HEAD, with no compression hit.
- R48 result lines 77 and 93-94.
- Stage-1 readout lines 5, 20, 26-31, 40 and 53-60, and its `result.json` projection fields.
- Nonlinear mechanism lines 25-32 and 154-158.
- `NOVELTY_MAP_2026-07-11.md` lines 15-18, 33-41 and 50-53.

**Lean and architecture**
- Line counts of the 11 files; sorry/admit/native_decide/axiom scan.
- `FoldRuntimeNPDComposition.lean:188-192`; `NestedFoldComplexity.lean:447-453`; `FlatFoldRuntime.lean:358-362`; `OscillatorySystemRealization.lean:340-362`.
- Witness consumers (grep); last commit `333ff846` and its presence on `origin/main`.
- `living_mind.json`: north star, all 11 global invariants, thesis boundaries, and the ARCHIVE organ and ladder.

### 8.2 From the per-run verifications (scripts and outputs under `SP/<run>_verify/`)

I opened each output file listed here and quote from it.
- R3: `recompute_out.txt`, `exact_target_out.txt`.
- R6: `R6_VERIFY_NOTES.txt`.
- R34: `recompute_stdout.txt`.
- R36: `recompute_r36_out.json`, `lexical_r36_out.json`.
- R37.2: `recomputed.json`.
- R45: `NOTES.txt`.
- R48: `SP/r48_verify.md`.

For R17 and R18, the plan-replay scripts and their rebuilt plans are in `SP/r17_verify` and `SP/r18_verify`. The custody-timing and decision-rule findings for all nine runs come from those verifications' reports, and I did not re-derive them.

### 8.3 From sibling notes, not re-opened by me

- **`r_series.md`:** details of R1, R2, R4, R5, R7–R14, R19–R33, R35 and R38–R44; the Shannon R1/R2/R2.1 lane; the post-R48 SmolLM2 audit list.
- **`lean_fold.md`:** the registry and build traces; F1's constant-score sketch; the F8 R35 conformance arithmetic (288/288, 8/28, 5.737); the F7 R25 premise mismatch.
- **`topology.md`:** branch arithmetic (418/353/255/190/163); FG, video and archive branch internals; the intake hash table and the 122-case bound ratios; CC-1 contents; the GCP retirement record; Foundation main being 2,016 commits ahead of origin.
