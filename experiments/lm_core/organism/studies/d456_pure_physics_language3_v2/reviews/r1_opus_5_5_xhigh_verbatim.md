# R1 referee report: Stage S16 (`d456_pure_physics_language3_v2`) on `living-mind v0.0.2-dev` @ `76aaa87`

## 1. Verdict: **REJECT**

The engineering is genuinely good now:
- Custody, statistics and bit-exact reproduction all pass.
- The coordinate-wise `tanh` bug is properly fixed: Gate 18 is exact, and TV-01 now covers `W_ep` and `n_lit ≥ 2`.
- The corpus is external and 8-gram clean.

The science repeats the d455 failure pattern. Live, a simple baseline ties or beats the organism on four of six primaries:
- **L3-2:** Softmax-kNN ties it exactly. An EMA-cue recency baseline ties it exactly.
- **L3-5:** OnlineDedup at a matched threshold ties it exactly.
- **L3-1:** a slot-dump with no syntax and no stored strings nearly doubles it.
- **L3-3:** the polarity "reader" is a 33-token lexicon. It scores 10/27 on new sentences.

The two remaining passes are narrow, and their stated mechanisms don't drive them. In L3-4, `SO(12)_self` changes 0 of 240 decisions. In L3-6, plain memory recall beats the EP effect by about 3×.

The preregistered gate G1 fails on 3/20 seeds, and REPORT.md says nothing about it.

## 2. Issue tally: **4B / 5M / 11m**

## 3. Prior d455 R1 scorecard

| Prior item | Status | Evidence |
|---|---|---|
| Opus B1 / Neon B3: comparators unable to win; override conflated; L3-2(b) never generated text | **FAIL** (form fixed) | Fixed: `recall_mode` and `vocal_oscillator_override` are now decoupled, and Type II text is really generated. Not fixed: VC C0 = Softmax_kNN on 20/20 seeds (Δ = 0.0000). Hysteresis is still won against a 1-step recency that cannot win; EMA-cue recency = 1.000 = C0 (live, 3/3). |
| Neon B3: Argmax_kNN beats C0 on L3-1 | **FAIL** | C0 − RecallOnly_ArgmaxKNN = −0.026 on the primary metric (4/13/3, p = 0.011); S5 = −0.044. This arm is left out of the L3-1 comparator max. |
| Opus B2 / Neon B2: Z₂ = `" not"` | **PARTIAL** | Fixed: no pre-"not" slicing; 5 negation subtypes. Not fixed: the anchor is now a supervised 33-token lexicon plus a "not only/just/merely" bigram rule. Ear agrees with the evaluator's word list on 26/27 sentences and scores 10/27 on new adversarial ones. |
| Opus B3: L3-5 is eviction arithmetic | **PARTIAL** | Fixed: full sweep and noisy `v_seq`. But the whole gain comes from a mismatched OnlineDedup threshold (B2). |
| Neon M3: OnlineDedup ties Sleep | **FAIL** | At 0.72, OnlineDedup = StayAwake on 19/20 seeds. At 0.50 or 0.36 it equals Sleep exactly (live). |
| Opus B4: synthetic margin-0 class (L3-4) | **PASS** (needs scoping) | All prompts natural; `k_cue == prompt` verified (`d456_voice.py:327-328`). Δ ≈ 0.5 query/seed; Full = Oracle_2D. |
| Neon M1: `s_self` write-only; cue ≠ prompt | **PARTIAL** | `s_self` is now read, and cue = prompt. But removing it changes 0/240 decisions. |
| Opus B5: bag-of-lemmas factuality; kNN-recite wins | **FAIL** | Still a sentence ingested moments earlier. "Ordered propositional pair F1" is just the order of content words. Recite = 0.925; an O(D)-safe slot-dump scores 0.71–0.76 vs C0 0.36–0.47. |
| Neon M2: lemma mislabel; gallery domains | **PARTIAL** | Renamed, and all 4 domains shown. But "propositional" is a new mislabel. |
| Opus M1: n-gram label and size | **PASS** | Honest label. 35,516,791 stored elements; 35.40M "live" (verified). |
| Opus M2 / Neon B4: corpus leakage | **PASS** | 4 public corpora; content-hash split; word-8-gram gate verified. Source-level siblings are a separate minor (m2). |
| Opus M3: external PPL | **PARTIAL** | Human NLL is now reported. But generated text still scores better than human (6.204 vs 6.423), and there is no grammaticality judge. |
| Opus M4 / Neon B1: `tanh` breaks O(D) | **PASS** | Radial now. G5 max 2.5e-16 / 4.4e-16. TV-01 covers `W_ep`, `ep_predict` and `n_lit ≥ 2`. |
| Opus M5: L3-6 in-sample | **PASS** (form) | Tested on held-out `sent[3..4]`. Effect is small; framing problems in M3. |
| Opus M6 / Neon M5: Procrustes misattributed; G8 tautological | **PASS** (form) | Rebased-vs-unaligned is now causal. G8 is cross-epoch. Recall F1 is only 0.06 (M3). |
| Neon M4: write-only organs | **PARTIAL** | `T_hom` → C0 gain is live (`organism.py:426-428`). `s_self` is read but inert. N2, TEMPORAL and WORLD sit outside the language loop (disclosed). |

**Opus resubmission conditions 1–8:**
1. Capable baselines — **FAIL**
2. Polarity — **PARTIAL**
3. Sweep with noisy `v_seq` — **PASS as worded**, undermined by B2
4. Factuality — **FAIL**
5. Fluency — **PARTIAL**
6. Corpus — **PASS**
7. Equivariance — **PASS**
8. Labels — **PARTIAL**

## 4. Live verification evidence

**Method.** All probes ran via stdin with `python3 -B` (or `-O`) and `pytest -p no:cacheprovider`. No repository or `/tmp` files were written. The only filesystem side effect was the `living-mind/.git` directory mtime, from `git status`'s index lock; HEAD is still `76aaa87` and the tree is clean. A parallel reviewer wrote `d456/reviews/r1_neon_xhigh_verbatim.md` at 19:30. I did not read it, to stay independent.

**Custody**

| Check | Result |
|---|---|
| `PREREG_LOCK.json` re-hash | **24/24 match, 0 drift.** Every mtime is ≤ the lock (18:51:53.885 local). `results_d456.json` is at 19:10, which fits 1059 s of runtime plus the `-O` subprocess. |
| Cache chain | **7/7 match** their manifest/meta SHA-256: corpus tokens, val, SEALED, 2× MKN-4, manifold, epoch-0. |
| Timeline | SEALED written 18:03:27. Its atime of 18:03:29 matches the builder's in-memory hash, so atime tells us nothing. Manifold rebuilt 18:38:58. Spine retunes at **18:42:43 and 18:47:35**, then the lock at 18:51:53. |
| Corpus | 290 sealed episodes (120/72/35/63). 0 project-internal doc IDs; no torch/transformers/scipy imports. |
| 8-gram leakage | The word-8-gram claim holds. Independent token-space check: 54/2,379 sealed sentences share ≥8-token phrases with train (max 12 tokens, 0 word-8-grams in spot checks; e.g. "the opening of the Mackinac Bridge"). |
| Same-source leakage | **31/35 Brown and 61/63 Gutenberg sealed docs** share their source text (sample half / novel) with `train_org`. |

**Spine**

| Check | Result |
|---|---|
| pytest | **6/6 passed** under both `python3` (0.43 s) and `python3 -O` (0.44 s). |
| AST gate | **PASS** in both modes. It has loopholes (m1). |

**Statistics and reproduction**

| Check | Result |
|---|---|
| Statistics | Re-derived independently (Fraction midranks + exact DP): **0 mismatches** across 6 Holm and 6 BH contrasts, all diffs re-derived from arm fields, 81/81 means. |
| Seed 45611 | **0 differing keys out of 83**, gallery byte-identical. Hash `caa5e296…8341` matches both `py_hash` and `pyo_hash` live under `python3` and `-O` (48 s per seed). `PoisonMKN4` = True. |

**G1 diagnosis (live).** On all three failing seeds, the only failing sub-check is `g18_wrong_err > 0.5` (`behavioral_gates.py:258, 285`).

| Seed | Wrong-frame recall | L∞ (gate) | L2 | cos to target |
|---|---|---|---|---|
| 45617 | ignited, `n_lit=1`, peak 0.188 | 0.171 | 0.766 | +0.707 |
| 45619 | ignited, peak 0.255 | 0.354 | 1.416 | −0.002 |
| 45626 | ignited, peak 0.246 | 0.357 | 1.414 | +0.000 |
| Passing seeds | abstained; gate assigns 1.0 | — | — | — |

Counterfactual, in memory:
- Restoring the pre-retune C0/homeostat values gives **20/20 pass**. Those values are h̄ 0.24/0.15/0.38, β 2.8, γ 0.72, 36 steps.
- Restoring only h̄ gives 19/20.

**Capable-baseline probes.** Each replica was first checked to reproduce the locked numbers exactly.

| Contrast | Organism | Capable baseline |
|---|---|---|
| L3-1 signed ordered F1 (45611/12/13) | 0.404 / 0.364 / 0.470 | **Slot-dump** (argmax recall, decode stored slot vectors in order): **0.729 / 0.709 / 0.759**; same with C0 recall: 0.617 / 0.477 / 0.657 |
| L3-1, 20 seeds | 0.4307 | RecallOnly_ArgmaxKNN 0.4567 (C0 4/13/3); Hybrid 0.5343 (C0 1/19/0) |
| L3-2 VC | 0.5698 | Softmax_kNN 0.5698 (**0/0/20 ties**) |
| L3-2 hysteresis | 1.000 | Existing `recency_knn` fed an EMA cue history (ρ = `c0_turn_persistence` = 0.65): **1.000** (3/3) |
| L3-3 Ear | 100% on preregistered items | **10/27** on new sentences: implicit negation 0/6; compositional affirmatives 0/11; BPE traps 6/6 correct |
| L3-4 | 0.1792 | `SO(12)_self` removed: **0.1792 (0/240 decisions change)**; grounding removed: 0.1583 (5/240); Oracle_2D 0.1792 |
| L3-5 (45611/12) | Sleep 0.3724 / 0.3333 | OnlineDedup @0.50 or @0.36: **0.3724 / 0.3333**, identical at N=0 and N=24 |
| L3-6 held-out cosine | EP_On 0.24 / 0.26 / 0.34 | Plain C0 recall on the EP_Off organism: **0.875 / 0.750 / 1.000** |

## 5. Detailed findings

### Blockers

**B1. L3-2 is won by construction.** This repeats d455 Opus B1 and fails resubmission condition 1.

- **The VC trials are hand-built.** The probe sets the cosines directly: Type I 0.84/0.50 vs Type II 0.48/0.47, with distractors orthogonalized (`d456_probes.py:329-338, 346-355`). `behavioral_gates.py:81` states the intent: "NO fixed Threshold_kNN(theta) can EVER score 2/2".
- **C0 is a relative-margin rule at steady state.** Two candidates co-activate iff (h₂−h̄) > γ(h₁−h̄) (`organism.py:432-437`), so Softmax ties it on 20/20 seeds.
- **The hysteresis comparator cannot win.** Recency is fed `prev_cue_vec=kc_noise`, the orthogonal pulse (`:463-466`). Any comparator that carries turn-1 information breaks the exact tie, and the EMA cue does.
- **Result.** The whole +0.2500 (SD 0) equals 0.5 × (1.0 − 0.5). Argmax and recency sit at 0.500 on 20/20 seeds.
- **Fix:** put Softmax_kNN, a relative-margin kNN, and a val-tuned EMA-cue recency in the primary max, and use natural cue geometry. Otherwise withdraw L3-2.

**B2. L3-5 and S2 use a crippled OnlineDedup.**

- **The threshold is set above the noisy-copy cosine.** `VAL_TUNED_ONLINEDEDUP_THRESH = 0.72` (`d456_probes.py:72`). With σ = 0.85, noisy copies have cos ≈ 1/(1+0.85²) ≈ 0.58, so OnlineDedup never merges. It equals StayAwake on 19/20 seeds.
- **Sleep merges at a lower threshold.** Sleep's own clique threshold is 0.36 (`config.py:76`). `archive_dock.py:226-228` admits pairs "sit below a safe online … threshold".
- **At a matched threshold, the gain vanishes.** OnlineDedup at 0.36 or 0.50 equals Sleep at every N. So +0.3428 (L3-5) and +0.2675 (S2) are artifacts of the threshold.
- **Verified sound:** write-time corroboration is checked first (`organism.py:200-247`), and `M_fast = 24` is equal across arms.
- **Fix:** val-tune OnlineDedup on the same grid as Sleep, and add a StayAwake arm that pools at read time. Otherwise rescope to "equal-capacity deduplication protects memories".

**B3. L3-3 and G9 measure lexical negation, not natural-text Z₂ polarity.**

- **The axis is a lexicon.** It is a logistic fit with `pos_weight=800` on 33 seed tokens (`d456_atlas.py:71-84, 501`). 35 tokens clear threshold: the seeds plus `" scarcely"` and one other.
- **Ear:** a sentence reads as negated if any token's score exceeds threshold, minus a {not}×{only, just, merely} bigram rule (`d456_voice.py:125-155`).
- **Mouth:** boosts the same field (`:487-494`).
- **No_Z2 cannot win.** It is stripped by construction, because negation tokens are excluded from `open_class` (`:78-80`).
- **Items are chosen by the same lexicon** (`d456_evaluators.py:80-126`). The Ear agrees with that word list on 26/27.
- **The Opus 5-probe was published in d455 R1.** That amounts to training on the test. Novel variants fail: "doesn't just", "isn't only", "not uncommon", "no doubt", "failed to", "far from complete".
- **The held-out receipt comes from a different fit** (`:490-498`). There `" without"` ranks 1346 and `" nor"` 971; the deployed axis includes both as seeds.
- **Fix:** rescope to "lexical negation-marker transfer over a 33-token learned lexicon". Otherwise, in d457, hold the lexicon out at fit time, use a fresh implicit and compositional set, and give No_Z2 a capable form that keeps negation tokens in `v_seq`.

**B4. L3-1 "propositional grounding" is not established.** This fails condition 4 and repeats d455 B5.

- **The task is immediate recall.** 16 sentences are ingested, then each is prompted with its first 4 words (`d456_probes.py:156-160, 236-247`).
- **The metric is word order, not propositions.** It is pairwise precedence of first-occurrence content words (`d456_evaluators.py:95-172`).
- **The comparator max omits two stronger arms:** RecallOnly_ArgmaxKNN and Hybrid (`:903-910`). C0 loses to both.
- **Content order is lost in the voice.** An O(D)-covariant slot-dump nearly doubles C0, so the syntax/phase-clock voice throws away about half the recalled order.
- **The gallery is word salad that scores well.**
  - "By this time, the walk of rain was a reached for Mrs." scores 1.000.
  - "Cynfarwy was a Christian and the 7th in his about whom were century by little known." scores 1.000.
- **BPE pieces are scattered.** `open_class_mask` admits subword pieces (Shannon ≥ 5.95, `d456_voice.py:80`), and the cap pulls each one in separately. Examples: "aribut…ary" (tributary), "leg, and theumin ofous" (leguminous), "aharm…wereonic" (Philharmonic), "wh…acked…ump". This deflates C0's score, but the slot-dump shows the metric doesn't need language anyway.
- **The abstention fallback is identical across arms:** "It was designed as the last of his career and were not know that the song in a."
- **Earned:** the phase clock does improve content-word order over its own Unordered ablation (+0.19, 20/0/0).
- **Fix:** include RecallOnly_ArgmaxKNN and slot-dump in the max. Use word-level slots, blind subject-predicate-object judging plus a grammaticality judge, and real delay/interference.

### Majors

**M1. Preregistered gate G1 fails on 3/20 seeds, and REPORT.md doesn't discuss it.**

- **Cause:** the pre-lock retune in commit `5465b3d`, 69 minutes before the lock. It lowered h̄ 0.24→0.19 (`config.py:38`) and doubled β, so C0 now ignites on noise-level cues (cos 0.19–0.26).
- **The gate norm is also wrong.** L∞ > 0.5 on S¹²⁷ can only pass via abstention, because orthogonal unit vectors give L∞ ≈ 0.35. On 45619 and 45626 the wrong-frame recall is orthogonal to the target, so a cosine/L2 gate would pass. On 45617 it is a genuine partial false recall (cos 0.707).
- **pytest checks only seeds 45501 and 45503** (`tests/test_unified_spine.py:23,64`), and both pass.
- **Blocker or Major?** Major for d456: it is not a primary, the root cause is known, and the primaries don't depend on it. But a silent preregistered FAIL is a reporting-integrity defect, and it **blocks v0.1.0**.
- **Fix:**
  - Preregister an "abstain OR cos ≤ 0.5" criterion for d457; d456 cannot be re-scored.
  - Report the noise-ignition rate.
  - Parametrize pytest over ≥ 20 seeds.

**M2. L3-4/S1: the `SO(12)_self` attribution is unsupported.**

- **`s_self` is reset each query** (`d456_probes.py:618-621`), so `self_trust` is a deterministic function of grounding, margin and peak (`thought_n2.py:153-187`). Removing it changes 0/240 decisions.
- **The real driver is lexical prompt-to-memory overlap** (`organism.py:498-506`), worth 5/240 decisions.
- **"NoSelf" is not an ablation.** It is a separate hand formula (`:644-648`).
- **The effect is about half a query per seed:** Δ = +0.042 (9/1/10). Full = Oracle_2D.
- **The REPORT row is mislabeled.** It reads "vs Best Val/1D-Oracle Ctrl" (`run_d456.py:215`), but the code excludes the oracles (`d456_probes.py:955-958`).

**M3. L3-6, S3 and G8 are framed too strongly.**

- **The EP gain is small:** +0.047 cos, measured against a no-learning null.
- **The organism's own memory already does better.** Plain recall returns the target at cos 0.75–1.0. The target is the training-article centroid (`:762`), so this is within-article association rather than generalization.
- **Most of the recall loss remains.** S3 rebased F1 is 0.0617, against an in-epoch lemma F1 of about 0.637. The "unaligned" arm is a strawman.
- **G8's F1 floor (0.05) was cleared at 0.0602** only after the gate-motivated commit `76aaa87`: "relax c_slot … for cross-epoch Procrustes" (`organism.py:603`).

**M4. Fluency and grammaticality are overclaimed.**

- **The external NLL is still inverted.** Generated text scores 6.204, better than human text at 6.423. The slot-dump scores 8.9, so the metric tracks how generic text is, not fluency.
- **There is no independent grammaticality judgment** (condition 5). Seed 45611 has `dbl_verb` 0.3156 and `dangling` 0.3125.
- **The headline is unqualified.** REPORT's "Calibrated Fluency" line and the "grounded, phase-ordered synthesis" framing aren't scoped by the gallery's evidence.

**M5. Reporting integrity.**

- **S5 is labeled "Non-Inferiority"** (`run_d456.py:224`). No margin was preregistered, and the result is significant *inferiority* (−0.0441, 4/14/2, p = 0.001).
- **S6 is described as "− Argmax Type II"** (`:225`) but computed against the constant 0.0 (`:257`).
- **REPORT omits the decisive comparisons:**
  - C0 < ArgmaxKNN on the L3-1 metric
  - Hybrid > C0 on 19/20 seeds
  - VC Softmax tie on 20/20 seeds
  - Full = Oracle_2D
  - OnlineDedup ≡ StayAwake on 19/20 seeds
- **The "pure physics" label sits beside supervised logistic axes and about 15 hand-set energy constants** (`d456_voice.py:454-501`).

### Minors

- **m1. The AST gate is lexical only.**
  - It misses hand-rolled argmax/argmin loops: `organism.py:207-215` (dedup best match), `:257-263` (eviction), `archive_dock.py:246-253, 262-268`. It also misses `np.sort` at `organism.py:392`.
  - It never scans study files, where a second, undisclosed argmax sits at `d456_voice.py:394`.
- **m2. Same-source split.** 31/35 Brown and 61/63 Gutenberg sealed docs share source text with train (`d456_corpus.py:461-484`). "brown_science_learned" also includes reviews, hobbies and religion (`:99-108`).
- **m3.** Disclose that "0.00% 8-gram" is word-shingle; 54 sentences have token-level phrase overlap.
- **m4.** The FoldCore dependency (`clr_runtime/foldcore_archive` v0.2.2, `7360afc`) is not locked. It is unchanged since 12-02, so no drift.
- **m5.** No dev-val logs are archived for the two spine retunes made in the 70 minutes before the lock.
- **m6.** `GALLERY_DEV_VAL.md`'s header says "confirmatory seeds", and its seed-45602 section is empty.
- **m7.** `L3_3_ear_neg_non_not_acc` defaults to 1.0 when the list is empty (`d456_probes.py:944`).
- **m8.** REPORT's `|gap| = 0.951` is the mean of per-item differences, not the difference of means (0.219). It is unlabeled.
- **m9.** `d456/reviews/r1_opus_5_5_xhigh_verbatim.md` is again a 180-byte sign-in-warning placeholder.
- **m10.** The npz holds 35,516,791 elements. The "live" count leaves out `shannon_info`, which the voice uses live. ZCA whitening was audited only indirectly, via Gate 18.
- **m11.** In L3-4, Full also requires `not abstained` (`:642`); the val baselines don't (`:649-650`).

*Scope note:* the brief lists `living_mind/geometry.py`, but that file does not exist at `76aaa87`.

## 6. Milestone and release gate call

- **LANGUAGE-3: do not credit, even with scoping. Hold for a superseding d457.** After honest scoping, what survives is engineering, not LANGUAGE-3:
  - The phase clock orders recalled content words better than its unordered ablation.
  - Entity-grounding abstention gives about half a query per seed.
  - Equal-capacity deduplication protects memories, whether done online or in sleep.
  - Lexical negation markers transfer through memory.
  - Loop suppression works (rep4 0.000 vs 0.666).
  - Rotation equivariance is exact, and the R3 reboot is bit-exact.
- **`living-mind` v0.1.0: not ready**, regardless of the Wave 26 merge. Required first:
  1. Fix the G1 norm and preregister it. Either restore an ignition threshold that rejects noise, or measure and document the false-ignition rate.
  2. Run the behavioral gates over ≥ 20 seeds in CI.
  3. Either extend the AST checker or drop the claim of zero argmax in physical methods.
  4. Remove the causal `SO(12)_self` claim, or show it changes decisions.
  5. Pin the FoldCore dependency in the lock.
  6. Meet the README's own 0B/0M bar.
- **Minimal d457 conditions:** fix B1–B4 as described, add M1–M5's comparisons and labels to the report, and discuss every gate failure. All comparators should be val-tuned on the same grids the organism uses.

**Suggested ledger line:**
> S16 (d456): REJECTED for LANGUAGE-3 (4B/5M/11m). Clean engineering receipt for `living-mind v0.0.2-dev`: custody 24/24 + 7/7; exact stats; bit-exact reproduction under `python3` and `-O`; exact O(D) Gate 18 after the radial-`tanh` fix. Simple baselines tie or beat the organism on L3-1, L3-2, L3-3 and L3-5. Preregistered G1 FAIL (3/20), caused by the pre-lock C0 retune.

I couldn't save this to the plan file because this session has no Write or ExitPlanMode tool, so the report above is the deliverable.
