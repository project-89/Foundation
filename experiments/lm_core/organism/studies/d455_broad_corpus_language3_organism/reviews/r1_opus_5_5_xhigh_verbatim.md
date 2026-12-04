Warning: this sign-in can end at any time from now until 2026-12-06. Renewing it does not move that date. Run claude auth login now, or use claude setup-token for unattended jobs.
# R1 adversarial referee report: Stage S15 (`d455_broad_corpus_language3_organism`) on `living-mind v0.0.1-dev`

## Verdict: **REJECT (5 Blockers / 6 Majors / 9 minors)**

Custody, statistics and reproducibility are clean, and several d454 defects were genuinely fixed.

The primaries still fail on what they measure. Five of the six are won by construction, against comparators that cannot win, or on a metric the d454 review already rejected. The sixth (L3-6) is an in-sample fit. In every case a one-line baseline ties or beats the organism:

- **L3-2:** two stateless one-liners tie C0 exactly.
- **L3-1:** stateless argmax-kNN recall matches or beats C0 recall.
- **L3-3:** the Z₂ axis is the embedding of the single token `" not"`.
- **L3-5:** the sleep win appears only when chatter equals exactly `M_fast = 24`.
- **L3-4:** the win comes only from a synthetic query class built to have margin 0.
- **L3-6:** the gain vanishes on held-out pairs.

Gate 18's G5 and G6 misses both trace to the coordinate-wise `tanh` in the EP settle step.

All probes ran from `/tmp` with `python3 -I -B` via stdin (or `-O`), plus `pytest -p no:cacheprovider`. No repository file was written.

---

## 1. Custody, statistics, reproducibility (all pass)

| Check | Result |
|---|---|
| `PREREG_LOCK.json` re-hash | **27/27 match**, 0 missing. Every locked file's mtime is ≤ the 16:51:08 lock. Implied run start is 16:51:22 (`results` mtime 17:15:27 minus 1444.8 s). |
| Transitive cache chain | `corpus_tokens.npz`, `val_episodes.json` and `test_episodes_SEALED.json` match the manifest. The atlas, syntax, ext-MKN4 and org-MKN4 npz files match their meta `npz_sha256`. |
| Manifest | 6/6 split pairs show 0 overlap. `wt103_test_data2_touched=false` and `external_wt103_cache_used=false`. The external MKN-4 is fit only on `d["ext_fluency_ref"]` (`d455_multidomain_mkn4.py:280-289`) and scores continuation tokens only (`:556-570`). |
| Statistics, own implementation | Exact midranks and dict-DP over 2^m. **0 mismatches** across 6 Holm + 6 BH contrasts. All 7 diff fields re-derive from arm fields. 63/63 means and every REPORT table row match. |
| Live bit-reproduction | **Seeds 45511 and 45530: 0 differing keys.** The 45511 gallery is identical. The `python3` and `python3 -O` hashes both equal `e6827209…4072`, matching `py_hash` and `pyo_hash`. |
| Spine | `ci/check_ast_invariants.py` passes. `pytest` 6/6 pass. d455 imports `living_mind` directly; there is no body fork. |

---

## 2. Blockers

### B1. "Oscillator necessity" is not shown: comparators are incapable by construction (L3-2, S2, S3, S4, G2, G12; d454 B4 and Conditions 1 & 3)

**By construction:** `L3_2_hyst_argmax = 0.500` and `dual_nlit_argmax = 1.0` on **20/20 seeds**. A stateless top-1 arm cannot use turn history and cannot light two pages (`organism.py:298-303`).

**Live, 3 seeds (45511 / 45512 / 45515):**

| Task | C0 | Trivial stateless baseline |
|---|---|---|
| Hysteresis | 1.000 / 1.000 / 1.000 | `argmax(K·unit(cue + 0.1·prev_cue))`: **1.000 / 1.000 / 1.000** |
| Dual coverage | 0.198 / 0.635 / 0.874 | threshold-kNN (cos > 0.21 or cos > 0.5): **identical 0.198 / 0.635 / 0.874** |

The two targets have *exactly equal* cosine (the cue is their normalized sum), and distractors sit at ≤ 0.18. Any threshold in between solves the dual-coverage task.

**G2 "0% identical" deletes history, not oscillator dynamics.** The override zeroes `r_ref_vec`, `r_bi_vec` and `q_clause`, and skips `c_slot` (`organism.py:437-443`). The final readout is `np.argmax` in both arms (`d455_voice.py:425`).

**L3-1 decomposition (live, 3 seeds; F1 and paragraphs identical to Pure):**

| Variant | Cont-F1 | Identical to Pure |
|---|---|---|
| Pure (replicates stored) | 0.394 / 0.657 / 0.461 | 10/10 each |
| **Recall-only stateless argmax** | **0.488 / 0.711 / 0.461** | 8, 8, 10 /10 |
| `q_clause` zeroed | 0.394 / 0.646 / 0.461 | 8, 9, 10 /10 (effectively inert) |
| Refractory zeroed | **0.444 / 0.706 / 0.622** (ext-NLL also better on 3/3) | 0/10 |
| `c_slot` zeroed | 0.286 / 0.420 / 0.311 (rep4 0.06–0.09) | 0–3/10 |

- C0 recall dynamics contribute nothing or hurt; the d454 finding "recall is argmax-kNN" stands.
- The load-bearing state is `c_slot`, which is a coverage counter.
- `r_ref` and `r_bi` are exponentially decayed repetition penalties, and removing them *improves* F1.
- All of these are leaky linear recurrences over the emitted token sequence. A stateless decoder conditioned on the context can compute them exactly. They are not Stuart–Landau dynamics.

### B2. Natural-text Z₂ polarity is the single token `" not"` (L3-3, G9; repeat of d454 B2, Conditions 2 & 4 unmet in substance)

- **The axis is one token.** `e_pol_in = W_cent[" not"]` and `e_pol_out = U_cent[" not"]` (`d455_multidomain_atlas.py:453-455`). `e_pol_ear` is built around `" not"` after a hard-coded list of 7 auxiliaries (`:457-476`).
- **The live `pol_joint` ranking** puts `' does'` (0.528) and `' must'` (0.449) above `' never'` (0.392), `"n't"` (0.160) and `' no'` (0.060).

**Live Ear readings (negative = read as negated):**

| Sentence | Reading | Correct? |
|---|---|---|
| "He was **not only** a painter but **also** a celebrated poet." | **−0.993** | wrong (affirmative) |
| "The company **does** business in Ohio." | **−0.266** | wrong (affirmative) |
| "He **never** returned to Paris." | +0.298 | wrong (negated) |
| "**No** survivors were found." | +0.984 | wrong (negated) |
| "She **didn't** attend." | +0.898 | wrong (negated) |

- **G9 (≥ 90%) passes only because of item selection.** Negated items must contain the literal word "not", and each prompt is cut immediately before it (`d455_probes.py:65-76`). This is d454's copula-prompt design again.
- **The mouth is essentially a `' not'` boost:** `+8.5·pol_debt·pol_joint^6` (`d455_voice.py:401-409`).
- **Live output:** "This is a research note, **not** a legal and the design of an engineering and the code…"
- **Word-list claims are false.** The "ZERO … word lists" and "strictly from raw natural text" claims (`PREREGISTRATION_D455.md:15,19`; `REPORT.md:12`) are contradicted. The atlas also builds `v_pred_orth` and `u_junc` from hand-picked pairs (`" ." "He"`, `" in" "the"`, `" years" ","`; `:431-446`).

### B3. L3-5's sleep advantage is eviction arithmetic at a single preregistered chatter count (repeat of d454 B1)

Three code facts fix the outcome:

1. Corroboration only fires when no empty slot exists (`organism.py:131`), so the awake arm can never corroborate.
2. Eviction priority is `100·corrob + 0.01·age` (`:155`), so sleep's 3 prototypes (corroboration 4) cannot be evicted.
3. Exactly 24 = `M_fast` chatter writes (`d455_probes.py:473`) evict exactly the awake arm's 12 core slots. Stored awake F1 is **0.000 on 19/20 seeds**.

Also, `v_seq` is written noise-free (`:461-468`), so "denoising" is never measured.

**Live chatter sweep (Sleep − Awake F1):**

| Seed | N = 0, 6, 12 | N = 18 | N = 24 (preregistered) |
|---|---|---|---|
| 45511 | **−0.243** | −0.077 | +0.356 |
| 45512 | +0.081 | +0.357 | +0.579 |
| 45515 | +0.002 | +0.224 | +0.429 |

The effect is essentially absent until chatter flushes the awake arm.

### B4. L3-4's calibration win comes only from a synthetic, margin-0 query class (repeat of the d454 B3 pattern)

- **The gate is a two-threshold rule.** `g_speak = σ(14(peak−0.36)) · σ(24(margin−0.14)) · g_mono` (`thought_n2.py:157-163`). The code comment states it was designed to beat a one-number threshold on collisions.
- **The "ambiguous" queries are synthetic.** They are `unit(k_i + k_j)`, with live margin **0.00 on every item**. Their utility is −1 by query kind, while their prompts are ordinary single-topic text (`d455_probes.py:364-374, 424-427`).
- **The ID query is also inconsistent:** its speak decision uses a partial-text cue, but its utility is scored on a generation from a different 4-word prompt (`:356-362, 411-424`).

**Live, all 20 seeds (all replicate the stored values exactly):**

| Comparison | Result |
|---|---|
| C0 vs hard `peak ≥ 0.36 ∧ margin ≥ 0.14` (no oscillators, no monologue) | 0.1708 vs 0.1667; **17/20 ties**, 2/1 |
| C0 vs per-seed 2-D (peak, margin) oracle | 0.1708 vs 0.2375; **loses 12/20, never wins** |
| Ambiguous class removed: C0 vs max(1-D MaxCos oracle, abstain) | 0.256 vs 0.350; **loses 11/20, never wins** |

### B5. Factuality is still bag-of-lemmas recitation of a just-ingested sentence (L3-1, S1; Condition 6 and d454 M1)

- **What F1 measures.** It is content-lemma overlap with the one source sentence (`d455_evaluators.py:86-97, 138-159`). The organism ingests that sentence immediately before it is prompted with its first 4 words (`d455_probes.py:147-158`).
- **Precision is largely built in.** The −18 spherical cap restricts open-class tokens to the stored sentence's tokens (`d455_voice.py:316-327`).
- **The gallery shows word salad scoring well:**
  - **F1 = 1.000:** "The company's turnaround is just a complete, the beginning of many crucial to tests, and the far, are in the company '), are"
  - **Precision 1.0, F1 0.632, meaning inverted:** "He is also a not repeat the first level of this is able to 19, the half of some success."
- **A trivial baseline wins outright.** Top-1 cosine kNN plus reciting the remainder scores **F1 1.000 and precision 1.000 on 3/3 seeds** (10/10 retrievals), against Pure's 0.39–0.66.
- **The control set is incomplete.** `max(Blurred, Severed)` omits the ArgmaxSwap arm, whose F1 is computed but never stored.
- **The report's claim is false.** `REPORT.md:14` ("factually faithful … occasional phrase-ordering stiffness") is contradicted by `SPEECH_GALLERY.md`.

---

## 3. Majors

- **M1. "PurePhysics_0NGram / 0 MB n-gram table" is mislabeled.**
  - **It is a factored n-gram model.** The syntax score is `log P₁(w) + ⟨W_syn[w], U_syn[c]⟩ ≈ log P(w|c)` from a rank-256 signed lag-1 log-PMI SVD (`d455_signed_syntax_chart.py:8-14, 346-356`). It has 512 per-pivot 256×256 trigram operators.
  - **Its size is GPT-2-small scale.** Live npz headers: syntax chart **85.2M** parameters, atlas **81.7M** (1,024 per-pivot 128×128 trigram operators). That is ≈167M stored, ≈135M excluding the Epoch-0 copies.
  - **Honest label:** "factored low-rank n-gram (PMI-SVD), no explicit count table".

- **M2. The "broad corpus" is mostly WikiText plus this project's own repository, and "0 overlap" is tautological.**
  - **Doc-key overlap cannot be non-zero.** The split bucket is a function of the document key (`d455_multidomain_corpus.py:103-106, 671-677`).
  - **Three of five domains come from project repos** (`:443-493`):
    - "science" is `foundation/docs` plus the platonic-manifolds papers, including AI-audit prose ("What I could not check: this session has no shell or file access.").
    - "dialogue_narrative" is wayfaring canon markdown (it includes GLB render notes), not dialogue.
    - "code_math" is Lean and Python comments.
  - **Live 8-gram leakage, by domain:**

    | Domain | Sentences fully in `train_combined` | In `ext_fluency_ref` | ≥ 50% of 8-grams in train |
    |---|---|---|---|
    | dialogue_narrative | **75/171 (43.9%)** | 48/171 (28.1%) | — |
    | science | — | — | 23/200 (11.5%) |
    | wt103 | 0/1,175 | — | — |

- **M3. External PPL is not a valid fluency measure here.**
  - **Human text scores worse.** The true human continuation gets *worse* ext-NLL than Pure on 3/3 probed seeds: 5.437 vs 4.996, 6.715 vs 5.462, 5.769 vs 5.551.
  - **Loops score better.** ArgmaxSwap loops beat Pure on ext-NLL on **14/20 seeds** (5.119 vs 5.239). This is omitted from `REPORT.md:13`.
  - **The lowest-PPL gallery item is a stock phrase.** At PPL 45.5 it is the memoryless attractor "…the city's death, he is the two-cl.", which recurs across seeds.
  - **No independent grammaticality judgment exists.**

- **M4. The spine is not O(D)-equivariant; this is the root of G5/G6.**
  - **Cause.** `_settle_ep_phase` applies coordinate-wise `np.tanh` (`living_mind/learning.py:34`). This contradicts `learning.py:6` and `config.py:11`.
  - **Size.** The live `ep_predict` equivariance error is **1.6e-3 to 5.3e-3 on every probed seed**.
  - **G5.** The error reaches recall only when `n_lit = 2`: seed 45512 gives 5.33e-5. With `W_ep = 0` it drops to **2.2e-16**.
  - **G6 (seed 45515).** The stored-vector error is 1.4e-16, but a 2.4e-4 peak shift flips frame B from speaking to abstaining:
    - Frame A: "Offices were set up to jose, the san, the franc."
    - Frame B: "Offices were set up to be the most important for the city."
    - With `W_ep = 0`, parity is 3/3.
  - **The test misses it.** Spine test TV-01 (`tests/test_unified_spine.py:94-108`) only exercises an `n_lit = 1` path.
  - **Why Major, not Blocker:** the failure is structural, not numerical, but it was honestly reported as FAIL.

- **M5. L3-6 is in-sample.** It trains and tests on the same six `k₀→v₁` pairs (`d455_probes.py:508-524`).
  - Live held-out gain: **+0.006 / +0.013 / 0.000**, against in-sample +0.104 / +0.103 / +0.095.
  - "Unseen discourse transitions" (`PREREGISTRATION_D455.md:33`) is false.

- **M6. S5 is misattributed to Procrustes re-basing.**
  - `Q_rebase` is orthogonal, so every inner product is invariant and the re-basing contributes exactly zero (`d455_multidomain_atlas.py:531-536`).
  - S5 actually measures an Epoch-1 refit on `train_combined`, with non-wiki documents upweighted 4–6× (`d455_multidomain_corpus.py:607-612`). It is scored on domains with the M2 overlap.

---

## 4. Minors

1. **Pre-lock read of the sealed file.** `d455_test_episodes_SEALED.json` has atime 15:58:40, about 52 minutes pre-lock, in the same second as the val JSON and the manifest. This could be a hash check, but "Locked BEFORE first read" (`PREREGISTRATION_D455.md:3`) cannot be verified.
2. **Lock scope and spine history.**
   - The lock omits `ci/`, `tests/` and `run_d455_dev_workbench.py`.
   - `living-mind`'s only commit is at 16:51:07, one second before the lock.
   - Spine files were edited 16:27–16:33, during d455 development.
   - `README.md` was modified after the lock, at 17:02 (docs only).
3. **AST gate scope.** It exempts `organism.py` and `behavioral_gates.py` entirely (`ci/check_ast_invariants.py:32-40`), despite its docstring claiming branch-scoped permission (`:13-14`). It never inspects `d455_voice.py` or the atlas.
4. **G7 is vacuous on abstentions.** Wrong-frame parity equals the number of natural-prompt abstentions on every seed where it is non-zero (45514/18/21/30).
5. **Tautological gates.** G12, S2 and spine Gate-1 sub-gates hold by definition: argmax gives `n_lit ≤ 1`, and `q_clause_argmax = 0.0` because the override zeroes it (`organism.py:439`).
6. **A false code comment.** `d455_probes.py:242-243` says "evaluated on ACTUAL GENERATED CONTINUATION". Coverage is actually computed on the recall field `v_seq_combined`.
7. **The report shows the wrong Gate 18 statistic.** REPORT §5 shows the mean (9e-06); the gate uses the max (6.26e-5).
8. **Discount anomaly.** The org-MKN4 4-gram D3+ discount is 0.05 (`d455_org_mkn4_meta.json`). This affects the Hybrid arm only.
9. **Placeholder review file.** `reviews/r1_opus_5_5_xhigh_verbatim.md` in d455 contains only a sign-in warning from a failed earlier run. It must not be read as a review.

---

## 5. d454 resubmission conditions

| Condition | Status |
|---|---|
| 1. Matched argmax-kNN, argmax decoder, threshold gate and equal-capacity StayAwake; the organism must beat each | **Met in form only.** Each comparator is either tied by a one-line stateless baseline or defeated by construction (B1, B3, B4). |
| 2. Remove or disclose word lists | **Not met.** `" not"`, 7 auxiliaries and pronoun/preposition pairs are hard-coded into the geometric axes (B2). |
| 3. Purity as a data-flow test | **Partly met.** Argmax is now disclosed. But the "swap" deletes history information, not dynamics (B1). |
| 4. Polarity read from text; ablation non-degenerate | **Partly met.** No_Z2 is non-degenerate. "Reading" is single-token detection (B2). |
| 5. An uninspected evaluation split | **Met for wt103.** Content-level leakage exists for the project-doc domains (M2, minor 1). |
| 6. Independent grammaticality and factuality | **Fluency half:** the evaluator is document-disjoint but uninformative (M3). **Factuality half: not met** (B5). |

---

## 6. Earned vs Withheld

**Earned (engineering receipt):**
- Deterministic, NumPy-only, bit-exact under `python3` and `python3 -O`, with full custody.
- All 50,257 tokens are scored; there is no candidate pool, and the old injected lists are gone literally.
- An honestly disclosed argmax readout.
- An external fluency evaluator that is document-disjoint and continuation-only.
- O(128)×O(256) frame covariance of the memory and voice path to ~1e-16 when EP enrichment is off or `n_lit = 1`.
- An exact R3 reboot.
- A `c_slot` coverage counter that prevents greedy loops (rep4 0.0005 vs 0.437).
- Retrieval causally drives lexical overlap (vs Severed or Blurred).
- Honest 10/12 gate reporting.

**Withheld:**
- Any C0 or oscillator contribution beyond stateless argmax-kNN plus decayed penalties.
- Natural-text Z₂ polarity.
- Any sleep-consolidation benefit.
- Superior calibration.
- Factual faithfulness or propositional factuality.
- Any fluency claim from ext-PPL, and literary prose.
- "0-n-gram / 0 MB" and "pure physics" language.
- "Zero-leakage broad corpus".
- Online-learning generalization.
- Any Procrustes re-basing gain.
- Full-organism O(D) equivariance and exact 1e-13 Gate 18 with live coordinate-wise-`tanh` EP.
- Any LANGUAGE-3 promotion, or `v0.1.0` gating on d455.

---

## 7. Ledger wording

> **S15 (`d455`): REJECTED for LM-LANGUAGE-INTERFACE promotion (0/6 primaries earned as stated). Retained as an ENGINEERING RECEIPT for `living-mind v0.0.1-dev`.**
>
> A reproducible NumPy-only generator scores all 50,257 GPT-2 tokens with a ≈167M-parameter factored low-rank n-gram model (signed lag-1 PMI-SVD plus per-pivot trigram operators; no explicit count table). Open-class words are restricted to tokens recalled from a just-ingested sentence, and greedy argmax readout is disclosed. Custody is clean (27/27). Results are bit-exact under `-O` and the R3 reboot is exact.
>
> Recall is functionally argmax-kNN: stateless top-1 recall matches or beats C0 on F1. Hysteresis and multi-fact coverage are matched exactly by recency-kNN and threshold-kNN. The load-bearing "oscillator" is a coverage counter.
>
> - Z₂ polarity is detection and insertion of the token `" not"`.
> - The sleep gain exists only when chatter equals `M_fast` exactly.
> - The calibration gain comes only from a synthetic margin-0 class.
> - EP learning does not generalize to held-out pairs.
>
> F1 is bag-of-lemmas, and word salad scores 1.0. External PPL ranks the outputs above human text. The coordinate-wise `tanh` breaks O(D) equivariance (G5/G6 FAIL).

## 8. Conditions for resubmission

1. **Capable baselines in the primary family:** recency-weighted kNN, threshold or softmax kNN, a context-computed repetition-plus-coverage decoder, a (peak, margin) two-threshold gate, and an online-dedup StayAwake. The organism must beat each of them.
2. **Polarity:** derive the axis without single-token anchors. Test on `never` / `no` / `n't` / "not only" items, and use prompts not cut at the negation slot.
3. **L3-5:** run a full chatter sweep and use noisy `v_seq` so denoising is actually measured.
4. **Factuality:** judge it blind and propositionally, on facts not ingested seconds earlier, against a kNN-recite baseline.
5. **Fluency:** calibrate PPL against human references and add independent grammaticality judgments.
6. **Corpus:** deduplicate at the n-gram level across splits, and relabel or drop the project-internal domains.
7. **Equivariance:** replace coordinate-wise `tanh` with a radial nonlinearity, or scope the equivariance claims. Extend TV-01 to `n_lit ≥ 2`.
8. **Labels:** rename the arm (M1), and test L3-6 and S5 on held-out data under correct attribution.

*Note: this session had no file-write or ExitPlanMode tool, so no plan file was created. This report is the deliverable.*
