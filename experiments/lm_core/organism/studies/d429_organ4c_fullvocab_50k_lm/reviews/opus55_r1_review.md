**Opus 5.5 adversarial referee audit of `d429_organ4c_fullvocab_50k_lm`**

## TOP-LEVEL VERDICT: `MAJOR_ISSUES` (2 Blocking / 10 Major / 17 minor)

Every number I could recompute from `audit_extract.json` matches. The locked decision rules (exact Wilcoxon, Holm m=6, BH m=12, Nadeau–Bengio, McNemar arithmetic) were run as written, and I found no sign of altered or invented results. Within the study, the split hygiene for WikiText-2 `test` is real.

That is where the clean part ends:
- The audit bundle is missing one of the five external modules that actually run.
- FV4 cannot fail by construction.
- The "19/19 gates" are almost all true by construction.
- Most rungs claim a mechanism (curvature, folding, fiber, coherence-capital insertion) that their controls don't isolate. In several cases the data in the bundle points the other way.

The R1 audit's `PASS (0B/0M/3m)` does not hold.

---

## 1. Independent Arithmetic, Statistics & Lock Verification

### 1a. Recomputed and matching

| Check | Recomputation | Status |
|---|---|---|
| Exact Wilcoxon, 20/0/0 rows (FV1/2/3/4/6; S1–S6, S8, S10, S12 as Wilcoxon) | 2 / 2^20 = 1.9073486e-06 | ✓ |
| S7 (17/0/3) | Losses sit at \|d\| ranks 1, 3, 5, so W− = 9. There are 33 subsets of {1..20} with sum ≤ 9; two-sided p = 66/2^20 = 6.2943e-05 | ✓ |
| S9 (19/0/1) | Loss at rank 1, so W− = 1; p = 4/2^20 = 3.8147e-06 | ✓ |
| Sign test, S7 | 2·(1140+190+20+1)/2^20 = 0.0025768 | ✓ |
| Holm, m=6 | 6p = 1.1444e-05 (steps 1–5, kept monotone); FV5 step 6: 1 × 0.0014182 | ✓ |
| BH, m=12 | rank 8: 1.907e-6·12/8 = 2.861e-6; S9: ·12/9 = 5.086e-6; S7: ·12/10 = 7.553e-5; S10: 0.0020955·12/11 = 0.0022860; S11 0.98442 | ✓ |
| Means from the per-seed vectors | FV1 0.1001388, FV2 0.0077834, FV3 0.0294604, FV4 0.99700 (SD 0.006569), FV5 0.06325, FV6 0.0465033, S11 −0.0000875 (9/11) | ✓ |
| Student-t CIs | All match. FV4 upper bound is 1.000075, which exceeds the logical maximum of 1 (see m3) | ✓/✗ |
| NB, FV5 | ρ = 1/20 + 0.5/0.5 = 1.05; SE = 0.016547·√1.05 = 0.016956; t = 3.7303 (df 19); p = 0.001418; CI [0.027761, 0.098739] | ✓ |
| NB at the realized ratio | n_test/n_cal = 881/2225 = 0.39596; ρ = 0.44596; SE 0.011050; t 5.724 | ✓ |
| NB, S10 / S11 | SE 0.035278, t 3.559, p 0.00210 / SE 0.004423, t 0.020, p 0.984 | ✓ |
| McNemar arithmetic | FB vs Proc b=881, c=611: z ≈ 6.99, so exact 2.89e-12 is plausible. The others are also plausible. Validity fails (see M5) | ✓ arithmetic |
| FV5 canonical per-chain | Mean 0.0675; P495 0.15875; non-P495 0.006667 | ✓ |
| Counts | 4,970 LR targets; 19,090 folds; 3,639 FV6 queries; 231,466 − 231,404 = 62 articles; 601 + 180 = 781 (76.95% / 23.05%); 1 − 3192/4096 = 22.07%; 38,430/2,000 = 19.2×; PPL deltas −28.541 / −24.078 | ✓ |
| Rotation capacity | 3,525,984 / 2,016 = 1,749 curved O(64) cells vs 512 static cells, i.e. 3.42× | ✓ (feeds M3) |
| Lock inventory | 7 + 5 + 9 + 3 = 24 entries present. I can't recompute the hashes from pasted text | partial |

### 1b. New recomputations that change the interpretation

These all come from data already in `audit_extract.json`.

**1. FV3 against all four controls.** Per seed, FV3 − S9 = NLL(SpanDeletion) − NLL(NPD_NoRSuper). That difference is positive on 19 of 20 seeds (the exception is 42921). So the `R_super = I` ablation is the strongest control, and it is left out of "BestControl."
- With min(FV3, S9) per seed, the corrected contrast is **+0.015533 nats** (19/0/1, exact p = 3.81e-6, Holm-adjusted 1.14e-5). It is still significant.
- The reported +0.02946 is **1.90× inflated**.
- The addendum's D3 line, "SpanDeletion strongest on 20/20," is true only of the three controls that were included.

**2. Where FV1's gain comes from.** The token-weighted NLL gain of the hybrid over KN-3 is 0.099487. Each control hybrid recovers this share of it:

| Hybrid arm | NLL gain over KN-3 | Share of full gain |
|---|---:|---:|
| `StaticAtlas` (U_out only, no context, no gauge) | 0.084479 | **84.9%** |
| `R = I` | 0.086859 | 87.3% |
| `Static R_w` | 0.098545 | 99.05% |
| Curved | 0.099487 | 100% |

- The "curved gauge" is worth 0.000942 nats, i.e. **0.95% of the FV1 gain** and 0.26 PPL.
- The curved arm with a fixed blend weight (0.100798) beats the SM-gated intact arm.

**3. FV5 at the chain level (the real generalization unit, canonical `fresh_test`).**
- The 10 per-chain FB − Proc differences give 7 wins, 2 losses, 1 tie. Mean 0.0675, SD 0.0955, **t = 2.24 (df 9), p ≈ 0.052**.
- Exact Wilcoxon on the 9 nonzero chains: W− = 6, **p = 28/512 = 0.0547**.
- Chains also share relations (P150/P47), so even this is optimistic.

**4. FV5 canonical, query-weighted.** FB is 0.5297, below **Identity at 0.5344 and TransE at 0.5380**.
- P495 chains are 474 of 2,177 canonical queries (21.8%), but they carry 40% of the weight in the unweighted primary metric.
- On the two largest chains, FB is below chance: P27→P150→P47 = 0.3725, P27→P47→P150 = 0.455. Identity scores 0.4925 and 0.5125 on those chains.

### 1c. Statistical validity (beyond the arithmetic)

- **FV5's "Exact Sign p = 1.9e-6" in the REPORT table, and the addendum's D5 naive bootstrap CI [0.0565, 0.0706], are not valid.** The 20 "seeds" are re-partitions of one fixed pool. They share all 1,345 non-fresh calibration entities, the same 10 chains, 33 hubs and 109 tails.
- **NB's test_frac = 0.50 is conservative only relative to NB's own formula.** NB corrects for train/test partition overlap and nothing else. It does not resample hubs, chains, or the fixed calibration core. The 20-split variance is understated relative to the claim being made.
- **FV4's p-value tests a deterministic outcome** (B2).
- **FV6's 20 seeds each draw 64 words from the same 781-word pool** (about 1.6 appearances per word on average), so the Wilcoxon independence assumption only approximately holds.
- **Rank ties are scored optimistically** (strict `>`). This helps KN's Top-1/MRR (conservative for the claim) and is the reason the FV6 random-null MRR comes out at 0.074 ≈ H₆₄/64.

---

## 2. BLOCKING Findings

### B1. The audit bundle does not contain the executed, locked module `procrustes_gauge.py`. It ships `d425_engine.py` in its place.

- `PREREG_LOCK.json` locks `platonic_zero_nn/procrustes_gauge.py` (sha `b1b07f4f…`).
- `d429_engine._load_readonly_zero_nn_modules` executes it.
- It supplies `fit_procrustes_orthogonal`, `fit_abelian_torus_u1`, `fit_ridge_linear_operator`, `max_orthogonality_error`, `max_pairwise_commutator`, `real_schur_torus_basis`, and `relax_spherical_nematic_batch_diagnostics`.
- The shipped `external/d425_engine.py` is not imported by d429 and not locked. It cannot be a stand-in: it has no `fit_ridge_linear_operator` and no `relax_spherical_nematic_batch_diagnostics`.

Every orthogonality and commutator gate (`max_orth_err_all`, `fv4_comm_*`, `fv4_fb_*`), and every Procrustes fit in FV2–FV5, runs through code nobody has audited. The zero-assert, zero-NN and zero-pickle claims for that file are unverified.

The premise "all 5 read-only imported modules, zero truncation" is false. The addendum says the R1 auditor got "all 5 read-only external .py modules." Check whether that bundle had the same substitution.

**Required:** supply the file verbatim, match it to the lock SHA, and audit it (D1).

### B2. FV4 is analytically determined, and the REPORT backs its fairness claims with an unmeasured constant and a formula identity.

**Why two of the three controls must score exactly zero:**
- In `eval_fv4_joint_base_fiber`, only nouns get nonzero `Z_tok`. THE, THAT, OP1, OP2 and the verbs are zero vectors.
- Test pairs (kind 1 vs kind 2) differ only by swapping two adjacent zero-embedding operator tokens (positions 5 and 6).
- **`Base + SO(2)^120`:** h_T = Σ_t z_t Π_{s≥t} A_{op_s}. Every noun's suffix product contains either both swapped operators or neither. Commuting operators therefore give **h_kind1 ≡ h_kind2**.
- **`Base_Only` (BoW):** it sums identical token multisets, so again **h_kind1 ≡ h_kind2**.
- Embedded roles are (cx, cy) vs (cy, cx), and cx ≠ cy because categories are drawn without replacement. Both members of a pair cannot be decoded correctly from the same state.
- So the joint metric is **exactly 0 for any DOF, sweep budget or seed**. The table's 0.0000 ± 0.0000 (and the commuting arm's main-clause 1.0000 ± 0) is consistent with this.

**Why the third control is also designed to fail.** `Rigid_O(16)` is an isometry. It cannot discard the 75% random nuisance on unseen synonyms, and that nuisance lands in the slot 1–3 subspaces.

**The fairness claims are not real measurements:**
- `"sweeps_exact_match": True` is a **hard-coded literal** in the returned invariants.
- `dof_exact_match` compares two evaluations of the same formula, D(D−1)/2, so it is always true.
- Both fitters early-stop (`abs(cur-prev) < 1e-8`, `< 1e-7`), so "35" is a cap, not a matched count. BoW has no sweeps at all.
- The commuting arm also carries a 240×16 ridge readout (3,840 parameters) and a random lift, and it optimizes a different objective (MSE vs alignment).
- The REPORT's "All arms trained at **exact matched 35 sweeps**" is therefore an unverified statement resting on a constant.

**Consequence.** FV4 is one of the six members of the Holm family, so "6/6 CONFIRMED" overstates empirical confirmation.

**Required:**
- Relabel FV4 as a *constructive existence check*, not an empirical confirmation.
- Correct the sweeps and DOF text.
- Extract the stored `max_swap_state_diff` for the commuting and BoW arms (expected ≈ 0 to rounding) and the actual sweep counts (D7).

---

## 3. MAJOR Findings

### M1. FV1 compares an ensemble to one of its own parts, against a weak, untuned n-gram baseline.

**The comparison is ensemble vs component.** The hybrid is (1−w)·log P_KN3 + w·log P_cont, renormalized, so it contains KN-3. 85% of the gain comes from blending KN-3 with the context-free U_out atlas (1b-2).

**The KN baseline is weaker than the "TRUE KN / Chen–Goodman" branding suggests.** `TrueInterpolatedKNArchive` is a correct *single-discount* interpolated KN. However:
- It is not Chen–Goodman *modified* KN (which uses three discounts, D1/D2/D3+).
- Discounts are not tuned on validation.
- The lower-order discounts (d2, and d3 at the continuation-trigram level) are estimated from *raw* count-of-counts but applied to *continuation* counts.
- There is no beginning-of-sentence padding.

**Tuning is lopsided.** The hybrid has more than 20 dev-tuned configuration values (β, α_u, α_c, ρ_long, γ's, five gate parameters, ε0, two blend weights, three λ's, min-counts, k_ops, sector bits, CC dimension/steps, SIF a). KN has none.

**Standard non-neural controls are missing:**
- modified KN-4/5 with validation-tuned discounts, cross-checked against KenLM/SRILM on identical token streams;
- KN tempering P^(1/T);
- KN ⊗ unigram, log-linear;
- a unigram cache model (topic burstiness, which `s_long` partly captures);
- a class model.

Classic add-ons of exactly this kind (cache, clustering; Goodman 2001) are known to yield gains of this order. They have to be measured here before the gain can be attributed to geometry.

### M2. FV1's `<unk>` calibration confound is not quantified, and the PPL is not comparable to the literature.

**`<unk>` rates differ sharply between train and evaluation text.**
- Train in-vocab coverage is 0.987056, so `<unk>` is 1.29% of train tokens.
- Validation coverage is 0.959709, so `<unk>` is 4.03% (3.1× the train rate). Test coverage was computed when `include_test=True` but never reported.
- KN's P(`<unk>`|·) is calibrated to the train rate. Any smoothing that raises P(`<unk>`) earns NLL on about 4% of positions.
- For scale: a 1-nat gain per `<unk>` token would be about 0.04 nats, roughly 40% of FV1.
- The REPORT never breaks the gain down by target class (D2).

**The tokenizer makes the numbers incomparable.**
- `TOK_PATTERN` is ASCII-only, lowercased, and drops quotes, symbols and `@-@` tokens.
- It **splits any word with a non-ASCII letter into fragments**, which artificially inflates the type count.
- "Strictly larger than Merity et al.'s 33,278-word vocabulary" compares unlike things (that vocabulary is cased, includes punctuation and `<eos>`, and uses a different `<unk>` policy). It implies a harder task that hasn't been shown.
- 267–301 PPL cannot be compared to any published WT2 number.

### M3. FV2: the effect is tiny inside the actual LM, capacity is confounded, the curvature gate is tautological, and tuning favors the intact arm.

- **Inside the LM the effect nearly vanishes.** The primary contrast is between *standalone* continuous models (PPL 532 vs 536; KN alone is 301). Inside the LM, curvature is worth +0.000916 nats (273.104 → 272.847 PPL; 0.09%).
- **Capacity is confounded.** The curved arm has 1,749 fitted O(64) cells plus 4 sector-global rotations, against 512 for static. There is no DOF-matched static control (k_ops ≈ 1,750) and no random-sector control.
- **The curvature gate is tautological.** `fv2_mean_word_curvature_fro > 0.05` is guaranteed by finite-sample noise.
  - The statistic is the mean over words of the *maximum* pairwise ‖R_{w,k1} − R_{w,k2}‖.
  - It is not a curvature (there is no holonomy or loop).
  - No null was computed.
- **Tuning is lopsided.** The static-R_w and R=I arms are evaluated at α_u, α_c, β and gate settings tuned for the curved arm. `w_sm` is computed from `Q_curv_Rws` and reused for all `_sm` arms. `StaticAtlas` uses a different (fixed) gate.

### M4. FV3: the controls are misdefined, the targets are selected by outcome, and the regime is near-unigram.

1. **Best-control exclusion:** covered in 1b-1. The corrected effect is +0.0155 nats.
2. **Targets are chosen to reward the intact arm's buffer.**
   - Selection requires a rare content target with no trigram or bigram support and a strong-PMI trigger 5–30 tokens back.
   - NPD's `z_super` is a salience-weighted sum of span words, and salience under P_sal is highest for rare words. So the target definition and the intact arm's buffer content are aligned by design.
   - `Flat_Recurrent` (ρ = 0.65; the weight at distance 5 is 0.65^5 ≈ 0.116 of the current token's) has no buffer at all. S6 compares against a strawman.
3. **Near-unigram regime.**
   - NLL ≈ 10.1 is not a scaling bug. `_eval_lr` is a correct log-sum-exp over all 38,430 types, scoring continuous-only β·q·W_in + log-unigram on rare targets.
   - All arms sit at MRR 0.0023–0.0025 (identical to 4 decimal places across three arms) and median rank around 1,900 out of 38,430.
   - Unit vectors cap context's influence at |β·q·w| ≤ 7 nats around the prior, which compresses all differences. β was tuned on the all-positions FV1 setting.
   - The effect is 0.15–0.29% of NLL.
4. **Incomplete factorial.** The design is {NPD, Random boundaries} × {R_super, I} × {z, no z}. The `RandomBoundary_NoRSuper` cell and a salience-buffer-without-spans control are missing, so "boundaries" cannot be separated from "salient memory" or from "rotation."
5. **`R_super` is a fitted predictor, not unsupervised.** It is a Procrustes map trained to predict the next salient word after a span, so S9 shows that fitting a predictor helps prediction. "100% unsupervised" is inaccurate. NPD is never plugged into the FV1 LM, and there is no all-positions evaluation.

### M5. FV5's statistics don't support "CONFIRMED" at the level of generalization actually claimed.

- **Chain-level and query-weighted results.** Chain-level p ≈ 0.052. Query-weighted canonical FB is below Identity and TransE, and below chance on the two largest chains (1b-3, 1b-4).
- **The McNemar test violates independence.**
  - The gate uses McNemar on 4,000 pooled swap pairs: 400 per chain, sampled with replacement, including 400 pairs drawn from only 76 queries (P17→P150→P47).
  - p = 2.9e-12 is not a valid p-value.
  - The gate's other requirement uses entity-level clustering, the least conservative choice. Hub-level (n=33) is [0.0000, 0.1377] and two-way hub+tail is [−0.0503, +0.1838]. Those cluster bootstraps use only 500 resamples.
- **The 20-split and canonical results differ because of distribution shift.** 20-split FB is 0.6497; canonical is 0.5933. Putting half of `fresh_test` into calibration makes the 20-split numbers in-distribution. The canonical split is the out-of-distribution test, and it is where the effect weakens.

### M6. FV5's attribution is wrong, and its provenance is open.

- **The fiber does nothing.**
  - Base_Only ≥ FB on both protocols (0.6502 vs 0.6497; 0.5938 vs 0.5933); McNemar 16/18.
  - What FV5 shows is that rank-48 projected, clipped ridge beats orthogonal Procrustes on many-to-one relations. That is expected, and has nothing to do with fiber bundles.
  - The contrast name "FiberBundle_vs_RigidProcrustes" credits the wrong component.
  - "Unconstrained_Ridge" is λ=2 ridge, not unconstrained.
  - "22.1% fewer parameters" counts nominal entries, not effective DOF. Base_Only at 3,072 is the more economical equivalent.
  - "Statistically indistinguishable" rests on p = 0.98 non-significance, not an equivalence test (TOST).
  - S11 was a preregistered *positive* expectation that failed, and the report presents it as a win.
- **Order disambiguation shows no query-specific signal.** FB (0.7091) is **below its shuffled-query null (0.7265)**. The REPORT lists the number without saying so.
- **The `Z_L3_fc_lohe_g10` embedding has unknown provenance.** If the frozen embedding was built transductively from a graph that included `fresh_test` entities' edges, "zero-dev-overlap" covers split labels only, not information flow. **This escalates to Blocking if confirmed** (D9).
- **Dev touched `fresh_test`.** During dev, `cand_ids` ranges over all records, and `_reach` traverses the full adjacency. Dev evaluation therefore used `fresh_test` embeddings and edges, contradicting the `run_d429.py` docstring ("NEVER … touches Wikidata fresh_test").

### M7. FV6's gain comes from linear whitening, not from the physics arm.

- **The physics components don't help.**
  - The coherence-capital insertion (`Direct_SparseCC_FrozenBath`, PMI query) scores **0.4509 MRR, the same as `NaiveSpawn` at 0.4503**.
  - Nematic relaxation *hurts* (S7).
  - The +0.0465 comes from P₀ = (C_freq + εI)⁻¹ frequency whitening, a standard SIF/"all-but-the-top"-style linear correction. The addendum's "Fisher–Rao" label for it overstates.
- **Standard non-NN baselines are missing:** the à-la-carte linear transform (Khodak et al. 2018), and SIF- or PMI-weighted pulls with matched queries.
- **The OOV pool and its labels.**
  - The ASCII regex creates fragment "OOVs" (pieces of accented names), which are probably easy to retrieve.
  - 180 of the 781 words (23%) were seen once in train and absorbed into `<unk>`, so "genuine unseen" is inaccurate.
  - To answer the hapax question directly: **there is no word-specific leakage.** Those train co-occurrences went into `<unk>`'s row and column, and `<unk>` is not a retrieval candidate.
- **Latency is framed unevenly.**
  - Whitened latency is the *median* of per-token times, for a d=64 matrix-vector path. SCC latency is a *mean* amortized over a batch of 64 with up to 8 relaxation steps.
  - The pull vector is built inside the timed call, but harvesting and counting each word's context occurrences happens outside it and is never timed.
  - The recorded maximum is never reported.
  - At d=64, "< 1 ms" is trivial.
- **The inserted words never enter the FV1 LM** (KN archive or softmax vocabulary). This is not LM vocabulary expansion.

### M8. Of the 19 "deterministic algebraic gates," 14 are true by construction (or crash the run if false), 2 are numerical identities, and 3 are hygiene checks. None tests a hypothesis.

**True by construction:**
- `all_coherence_capital_monotone`: the history only records accepted, non-decreasing values. `_require` also enforces it.
- `fv6_lyapunov_violations_total`: `e_hist` only records accepted, non-increasing values.
- `fv4/fv5_max_base_spec_norm_le`: guaranteed by `np.minimum` clipping.
- `fv4_comm_max_commutator_fro_lt`: guaranteed by the block-diagonal construction.
- `fv4_dof_exact_match`: a formula identity.
- `fv5_orth_split_err_lt`: SVD output is orthonormal.
- `fv6_anchor_drift_exact`: read-only arrays.
- `fv6_inter_query_drift_exact`: per-row deterministic code, checked on query M−1 only.
- `fv2_mean_word_curvature_fro_gt`: guaranteed by sampling noise.
- `fv3_n_r_super_applied_total_gt` and `fv4_fb_min_of_max_commutator_fro_gt`: trivially true.
- `full_vocab_size_ge` and `fv1_max_prob_norm_err_lt`: also enforced by `_require`, so a completed run implies them.

**Numerical identities:** `max_orth_err_all_lt` (3.12e-13, a 3× margin) and `fv6_mdl_telescoping_err_lt`.

**Hygiene checks:** `zero_bare_asserts`, `pure_physics_ast_clean`, `py_vs_pyo_bit_exact`.

Reporting "19/19" as validation adds no evidential weight.

### M9. "Confirmatory" and "fresh seeds" are mostly cosmetic.

- FV1, 2, 3, 5 and 6 reuse the frozen test splits from d425/d427, and d429's design choices were "informed by prior audits" of those results. This is a third look at the same data. Disclosure doesn't control the cumulative error rate.
- The fresh seeds only *index* chunks, partitions, or subsets of a fixed pool. Seed disjointness (17,982 JSON files scanned) buys no data freshness, except in FV4, which is synthetic.

### M10. The scope claims and the "zero-NN" framing outrun what was built.

**The six rungs are disconnected.**
- The "Organ 4C Fiber-Bundle Language Engine" LM (FV1) contains no base/fiber split, no NPD, and no online insertion.
- FV3, FV4, FV5 and FV6 are separate experiments.

**"Zero-NN" holds only in the narrow sense of no autograd framework and no SGD.**
- The FV1 continuous model is a **log-bilinear LM** (Mnih–Hinton form), with embeddings from factorizing a PPMI matrix.
- FV3 and FV4 fit recurrences with hand-coded reverse-mode adjoints (b ← b Rᵀ, i.e. BPTT done by hand) plus line search.
- "Zero neural networks" should read as "no autograd framework / no SGD," not as a different model class.

**The AST hygiene audit has gaps.**
- The forbidden list omits `mlx` (the obvious autograd framework on this Mac), `autograd`, `optax`/`flax` and `scipy.optimize`.
- The audit is name-based, so it cannot see dynamic `importlib` loads (which d429 itself uses).

---

## 4. MINOR Findings

- **m1.** "Chen–Goodman" is the wrong attribution for a single-D interpolated KN. Lower-order discounts come from raw count-of-counts. There is no BOS context. The "TRUE" label overstates.
- **m2.** "Max normalization error … across all … continuous and hybrid batches" is wrong. Those arms are checked on only 3 batches per seed; KN is checked on every batch.
- **m3.** The FV4 t-CI upper bound of 1.0001 is impossible for a proportion difference. Use an exact or bootstrap interval, or none (the outcome is deterministic).
- **m4.** FV5's "Exact Sign p 1.9073e-06" (REPORT §3) and addendum D5's "all 6 primary CIs > 0" both rely on dependent splits. Mark them not applicable for FV5.
- **m5.** "Statistically indistinguishable" needs a TOST equivalence test. The NB CI [−0.0093, +0.0092] could support practical equivalence within ±0.01, but the report should say that explicitly.
- **m6.** Parameter counts are nominal, not effective DOF (trace of the hat matrix). The shared Q_B is uncounted.
- **m7.** The strict-`>` rank convention should be stated.
- **m8.** "SM-Gated" and "Sherman–Morrison" are misnomers in FV1 and FV3. P_sm and P_sal are fixed precision matrices with no rank-1 updates.
- **m9.** Cluster bootstraps use 500 resamples. The hub CI lower bound sits exactly at 0.0000, a sign of a discrete percentile.
- **m10.** The study ID says "50k"; V = 38,430.
- **m11.** The FV5 hub is defined as the minimum-ID first-hop target, which is arbitrary when an entity has multiple values (e.g. dual citizenship).
- **m12.** Library versions are recorded but never enforced. The BLAS backend is not recorded. The git commit of the external `coherence-lattice/` repo is not locked.
- **m13.** "ZERO pickle / zero queues" is false at runtime: `ProcessPoolExecutor` pickles results over IPC queues (harmless, but the claim is wrong). `_reach` is BFS by another name (evaluation-only), which shows the ban can't be enforced by name.
- **m14.** Storage accounting comes from seed 0 only and omits the 4 sector-global `R_glob_sec` rotations.
- **m15.** The FV3 `R_cls` operators are fit on spans from only the first few train articles (`[::2]`, stopping at 4,000 spans).
- **m16.** The test in-vocab coverage and `<unk>` rate are computed but not reported.
- **m17.** The addendum's final verdict string ("Independent claude-opus-4-6 R1 Audit: PASS [0B/0M/3m/8N]") and its "genuinely conservative" wording (D10) must be withdrawn or superseded.

---

## 5. Specific Read-Only Quantitative Diagnostics Required

- **D1.** Provide `procrustes_gauge.py` verbatim, verify its SHA against the lock, and run the AST audit on it. Dump `sys.modules` after one seed to prove the executed set is exactly the 12 locked files plus stdlib, numpy and scipy. Determine whether the R1 bundle had the same substitution.
- **D2.** Split FV1 by target class: `<unk>` targets, in-vocab targets, and positions with `<unk>` in context. Report:
  - per-arm NLL, PPL, Top-1 and MRR for each class;
  - each class's share of the Hybrid−KN3 Δ;
  - the train vs test `<unk>` rates;
  - PPL conditional on non-`<unk>` targets.
- **D3.** Baseline strength:
  - modified KN-3/4/5 with continuation-count discounts and with validation-tuned discounts;
  - KenLM or SRILM on identical token streams, to validate the KN implementation;
  - KN-3 with P^(1/T), T tuned on validation;
  - KN-3 ⊗ log-unigram, weight tuned on validation;
  - KN-3 linearly interpolated with a unigram cache;
  - KN-3 linearly interpolated with the static atlas.
- **D4.** FV1 Δ split by trigram-context novelty (c₂ = 0, 22.7% of positions, vs c₂ > 0) and by target frequency band.
- **D5.** FV2:
  - random-sector curved fits with matched counts, giving a null for both NLL and curvature norm;
  - static R_w with k_ops ≈ 1,750, to match DOF;
  - arm-specific validation tuning of α_u, α_c and β for the static and R=I arms;
  - each arm's own gate.
- **D6.** FV3:
  - unigram, KN-3 and Hybrid NLL on the 4,970 target positions;
  - an all-positions NLL for every arm;
  - `SalientBuffer` and `RandomBoundary_NoRSuper` controls;
  - the primary contrast recomputed against all four controls (my value: +0.015533, 19/0/1).
- **D7.** FV4:
  - extract `max_swap_state_diff` per arm from `results_d429.json` (expected ≈ 0 for the commuting and BoW arms);
  - record the actual sweeps run per arm and seed;
  - add a GL(16) ridge/ALS operator control and a position-tagged ridge on Base embeddings.
- **D8.** FV5 statistics:
  - chain-level tables for 20-split and canonical, unweighted and query-weighted;
  - a hub-cluster sign-flip or permutation test (33 hubs);
  - the FB − Identity and FB − TransE query-weighted contrasts;
  - effective DOF for ridge, Base and FB;
  - a TOST for FB vs Ridge;
  - a distribution-shift analysis (dev pool vs `fresh_test` features).
- **D9.** The exact construction of `Z_L3_fc_lohe_g10`: which edges and text were used, whether `fresh_test` entities' relations were in the coupling, and its creation date relative to the `fresh_test` harvest.
- **D10.** Count of `fresh_test` entities and edges reached during dev FV5 evaluation (candidates and intermediate hubs).
- **D11.** FV6:
  - the 781 OOVs classified as strictly unseen, hapax, non-ASCII fragment or numeric, with per-class MRR;
  - à-la-carte and SIF/PMI-pull baselines with matched queries;
  - mean, p99 and max latency, including context harvesting;
  - single-token SCC latency;
  - word-overlap across the 20 seeds, plus a word-level bootstrap.
- **D12.** Mutation tests in a scratch copy: perturb each of the 19 gates' inputs to show which ones can actually fail. Classify each as tautological, numerical, or empirical.
- **D13.** Git provenance: lock commit `98e93c8b` comes before any `results_d429.json` commit, and there was a single fresh execution. Also record `np.show_config()`.
- **D14.** A dev-iteration log: how many configurations were tried on validation before locking (forking-paths disclosure).

---

## 6. Gaps Missed by the Prior `opus-4-6` Audit & Required Prose/Scope Repairs

### Missed by R1

R1 reported 0 Blocking / 0 Major. It caught three real minors (aliasing, FB−Base verifiability, CI rounding) and correctly noted Ridge equivalence and the CI that crosses zero. It missed:
- **Both blockers:** the substituted module (B1) and FV4's mathematically forced zeros plus the hard-coded sweeps field (B2).
- **FV1:** the 85% atlas-blend decomposition; the single-D, untuned KN; the tuning asymmetry; the `<unk>` rate mismatch; tokenizer non-comparability.
- **FV2:** the 0.26-PPL in-LM effect, the 3.42× capacity gap, and the tautological curvature gate.
- **FV3:** the excluded strongest control (a 1.9× effect inflation, which I recomputed); the outcome-selected subset; the near-unigram regime.
- **FV5:** chain-level p ≈ 0.052; query-weighted FB below Identity and TransE; below-chance chains; the invalid McNemar; FB below its shuffled-query null; `Z_L3` provenance; dev touching `fresh_test`.
- **FV6:** the physics insertion ≈ naive; the missing à-la-carte baseline; the fragment OOVs; the latency framing.
- **Gates and framing:** the 14 of 19 tautological gates; the disconnected rungs; the log-bilinear and BPTT reality behind "zero-NN"; the `mlx` gap in the hygiene audit.

The addendum's corrections of R1's own factual errors (BH count 11/12, FV5 p-value, the fictitious assert quote) are correct.

### Required prose and scope repairs

1. **Headline.** Replace "PASS (6/6 CONFIRMED)" with "6/6 met preregistered criteria; 5 empirical rungs + 1 constructive (FV4, analytically determined)," and add the calibrated summary below.
2. **FV4 fairness text.** Delete "exact matched 35 sweeps" unless D7 shows it. Replace the DOF-fairness framing with "commuting/BoW controls are provably incapable on this task."
3. **FV1.** State that about 85% of the gain comes from blending KN-3 with the context-free atlas, and that curvature contributes 0.95%. Call the baseline "single-discount interpolated KN, untuned." Drop the Merity comparison and say the PPLs are not comparable to the literature.
4. **FV2.** Report the in-LM effect (+0.0009 nats, 0.26 PPL). Rename "curvature" to "sector-conditioned rotation divergence," and add a noise null.
5. **FV3.** Disclose the four-control result (+0.0155) and the selected-subset, near-unigram regime. Drop "100% unsupervised."
6. **FV5.**
   - Retitle as "projected ridge base vs Procrustes; fiber inert."
   - Report the chain-level p ≈ 0.05, the query-weighted reversal, and FB below its shuffled-query null.
   - Remove the sign p and the naive bootstrap CI.
   - Replace "indistinguishable" with a TOST result.
7. **FV6.** Attribute the gain to linear frequency whitening. State that the coherence-capital insertion equals naive. Fix "genuine unseen" (23% were train hapax). Clarify that the latency excludes context harvesting and that insertion does not extend the LM.
8. **Gates.** Present the 19 gates as implementation sanity checks, not evidence.
9. **Zero-NN.** Reword to "no autograd framework, no SGD."
10. **Addendum.** Supersede its final verdict string and the "genuinely conservative" claim.

### Suggested calibrated summary

> **FV1:** Robust +0.10 nats over untuned single-D KN-3, mostly from generic continuous smoothing.
> **FV2:** +0.008 nats standalone; negligible inside the LM.
> **FV3:** +0.016 nats over the strongest control, on an outcome-selected near-unigram subset.
> **FV4:** Constructive, analytically determined.
> **FV5:** Projected ridge beats Procrustes. The fiber is inert, the chain-level result is fragile (p ≈ 0.05), and the query-weighted out-of-distribution result is below Identity.
> **FV6:** Linear whitening beats naive context averaging; the physics insertion adds nothing.

---

No files were written. Plan mode is active, and the plan-file and ExitPlanMode tools aren't available in this session, so the audit exists only in this reply.