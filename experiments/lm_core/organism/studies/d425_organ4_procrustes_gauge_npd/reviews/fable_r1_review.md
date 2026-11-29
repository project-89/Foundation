**Verdict: PASS-WITH-REPAIRS.** "PASS (6/6 CONFIRMED)" cannot be signed as written. Five rungs pass the preregistered test with the caveats below, and OG6 is a nominal pass that the study's own robustness analyses contradict.

This review covers the pasted material only; I ran nothing. Derived numbers are my arithmetic from reported values, and anything marked "predicted" needs the named diagnostic. This session has no file-write or plan-approval tools, so the audit is delivered here and nothing on disk was touched.

| Rung | Preregistered test | What the contrast actually shows | Status |
|---|---|---|---|
| OG1 | passes | An O(32) operator model decodes roles for held-out nouns; the torus-constrained version does not | Confirmed; attribution to non-commutativity not isolated (M3) |
| OG2 | passes | Deleting detected clause spans beats not deleting them | Confirmed; mechanism mislabelled (M2) |
| OG3 | passes | Using both contexts beats using one | Confirmed but uninformative (M1) |
| OG4 | passes | An inserted embedding beats a random vector | Confirmed but uninformative (M1) |
| OG5 | passes | A multi-token bundle beats a bigram-only atlas by 0.063 nats on 20/20 chunks | Confirmed; attribution unablated (M4) |
| OG6 | nominal only | In-pool resampling favours Procrustes; the held-out split does not | Not supported (B1) |

## BLOCKER

**B1. OG6 "CONFIRMED" and one false sentence in §4.6.**
- **Dependent replicates.** The 20 "seeds" re-split one fixed entity pool with one fixed embedding, and test halves overlap about 50%. The exact Wilcoxon `p = 1.9e-06` therefore measures split noise, not generalization.
- **Both prespecified corrections fail.** `p_NB = 0.0888`, with an NB-corrected 95% CI of about [−0.010, +0.134]. The canonical split gives 0.5185 vs 0.5365 (−0.0180), which is below all 20 repeated-split differences (minimum +0.00475).
- **Canonical split by chain is 5 wins, 5 losses.** The worst are `P27->P150` (0.4425 vs 0.67) and `P27->P150->P47` (0.31 vs 0.5725).
- **False sentence.** "Consistently beats `Additive_TransE` across all 10 chains and all 20 splits" contradicts the report's own table (−0.0510 and −0.1096 on the two P27→P150 chains). Order-disambiguation is also only defined on 6 of the 10 chains.
- **Conclusions written before data.** That sentence is a literal in `generate_report.py`, hashed before any fresh result existed.
- **Effect sits in the small chains.** Weighting chains by canonical query counts, the 20-seed delta drops from +0.062 to about +0.024, and the canonical delta becomes about −0.08 (approximate).
- **Dev and fresh share the data.** Dev seeds re-split the same 3,106 entities. So `og6_dim`, `og6_reg_lam = 2.0`, the chain list and the choice of swap accuracy as primary were all selected on the confirmatory pool. Raw AUC favours TransE (0.7142 vs 0.7079).
- **The null control is off-chance.** `Z_NULL_Haar` scores 0.4790 ± 0.0103 across splits and 0.40 on one canonical chain of 400 pairs. If it is independent noise, the same Wilcoxon would call it significantly below chance (predicted), which shows the test is miscalibrated for this design.
- **Weak comparator.** "TransE" is a mean offset on frozen embeddings (64 parameters per relation against 2,016). There is no trained TransE, no identity baseline (`x_u·x_v`) and no permuted-edge control.

Repair: the addendum restates OG6 as "nominal Holm pass; not supported by `p_NB` or the canonical split; inconclusive", retracts the sentence, and changes the headline to 5/6.

## MAJOR

**M1. OG3 and OG4 primary contrasts cannot fail.**
- OG4's control is a random unit vector (8-way chance 0.125, observed 0.1125) against an intact arm at 1.0000 ± 0.0000. The contrast's variance is just noise in the random control.
- OG3's control ignores the right context, so it sits at 1/8 by construction, again against 1.0000 ± 0.0000.
- Nothing isolates the relaxation. Its first gradient step is already the one-shot sum `h_L + k_mid·h_R·R_mid^T`, which likely solves OG3 alone (predicted).
- OG4 has no spawn-only arm and no neighbour-vote arm. Its "2-hop" query is one fixed matrix `R1·R2` plus a fixed permutation.
- Zero drift and zero forgetting hold by construction: the anchor array is read-only and nothing is updated.

**M2. The NPD claims do not match the code.**
- `fold_sequence` computes `R_super`, logs its orthogonality error, then discards it. Folding is span deletion; no super-node operator is ever applied.
- No holonomy is computed anywhere, so "holonomy-closed" is unsupported.
- Span lengths `(3, 4)` are hard-coded and equal the generator's clause templates.
- Opener detection works because `REL` never appears at depth 0, so its row and column in `C0` are exactly zero.
- In OG5, an "NPD fold" is a cosine-gated lag-2 term. The "65,358 folds" count gate firings, not folds.
- The intact arm scores 0.657 on a task where "first noun not after a preposition" would score 1.0.

**M3. OG1 does not isolate non-commutativity.**
- The Abelian arm is at chance on embedded roles (0.0379 and 0.0356 against 1/32) and on disambiguation (0.2435 against 0.25). It also reaches only 0.71 at depth 0, against 0.9985.
- Order-blindness alone does not predict that. For any commuting family X's contribution is identical in SRC and ORC, but Y's is not: one extra verb operator follows Y in ORC.
- Chance-level results plus a depth-0 deficit point to routing capacity (16 vs 496 parameters per operator, confined to fixed 2-planes) or to under-fitting.
- "Optimal basis" is a heuristic accept-if-better update; no training objective was saved to show it converged.
- The gauge fit is supervised by role-labelled target vectors. Held-out nouns generalize by linearity, since 20 calibration nouns span the 8-D noun space.
- Cluster purity is 0.9762 ± 0.0000, i.e. 41/42 in every seed, which is an unexplained systematic misassignment.

**M4. OG5's gain is real but not attributable to the named mechanisms.**
- The effect itself is solid: 20/20 disjoint chunks, minimum +0.0164, and I found no train/test leakage.
- The control sees only the previous token; the intact arm sees more context. One extra token is worth 0.136 nats to Kneser-Ney, and the intact arm gains 0.063.
- There are no single-factor ablations: identity operators with the same mixing weights, no lag-2 term, no relaxation.
- The temperatures are fixed constants (6 vs 8) with no calibration code, so "val-calibrated" is unverifiable. S6 covers the intact arm at 6, but not the static arm at its own optimum.
- The gain closes about 13% of the gap to the KN bigram (0.063 of 0.500 nats).
- The model holds about 0.26M embedding coordinates plus about 0.5M operator parameters, so the "compact `d = 64`" explanation and the "~290k–1M counts" literal are unsupported.

**M5. "Zero backpropagation" and "zero ML" are overstated.**
- Confirmed by reading: no ML library, no autograd, no pickle import, no bare assert.
- `fit_gauss_seidel_gauge_transport` builds `M_k` from forward prefix states and a backward recursion `b ← b·R^T`. That is the reverse-mode gradient of a linear recurrent model, followed by a polar step.
- The atlas embeddings are trained by gradient ascent.
- Accurate wording is "no autograd, no SGD, no nonlinear layers".

**M6. S8 (order-disambiguation) lacks a query-independent control.**
- The swap is within one query, so a chain-specific constant bias does not cancel, unlike the 2-entity swap.
- The two target populations differ by type (tails of P47 vs tails of P150), so a constant bias could score above 0.5.
- TransE's 0.5000 is an algebraic identity, not a competing result.
- The canonical commutator of the two operators is 0.0955, against about 11 for generic O(64) pairs: the fitted operators nearly commute.

## MINOR

- **m1. Tautological gates.** The Lyapunov, Gauss-Seidel and capital-monotone violation counters are unreachable, because each increment sits inside the accept branch. The OG5 "778,428 substeps" is 129,738 × 6 regardless of what moved. `og4_median_insert_lt_1ms` is wall-clock, yet listed as deterministic and stripped by the parity check.
- **m2. Report literals not computed from results.** These are 231,466; 75.48%; 3,106; 1,761; "20/20"; and "`Constant_Prior` matches or exceeds TransE raw AUC" (the prior's AUC is never computed).
- **m3. Mislabels.** "min ‖[R_a,R_b]‖ = 7.93" is the minimum over seeds of the maximum over pairs. The "10^6×" scale test is ×10^-3 and ×10^3 against baseline, and invariance follows from input normalization. Sign and permutation p-values print as `1.9100e-06` beside `1.9073e-06`.
- **m4. OG5 protocol.** It scores 56% of test positions with lowercase regex tokens, so perplexities are not comparable to published WikiText-2. The KN baseline is simplified, so the true gap is likely larger.
- **m5. OG6 "inductive".** Only the query head is held out; candidate tails and second-hop edges are in-sample. Whether Wikidata claims entered the `Z_L3` construction is not shown.

## NOTE

- **Statistics machinery is correct.** The Wilcoxon DP, Holm (m=6), BH (m=9) and both NB values check out by hand. All 15 contrasts sit at the n=20 floor, so each p-value encodes only "20/20 same sign".
- **NB ratio.** The locked `test_frac = 0.5` is the right analogue for the resampled pool; switching to a calibration-size ratio would be post hoc.
- **Provenance is self-attested.** There is one local commit, and the fresh-file check covers four filenames in one directory of one worktree. The 3.5-minute lock-to-parity window is plausible.
- **Report vs extract.** Every table number I checked reconciles with `audit_extract.json`; the only discrepancies are the prose items above.
- **Lean references** appear only in comments; nothing supplied links the code to the proofs.

## Diagnostics for REPORT_ADDENDUM.md

Put scripts in a sibling directory, not the locked package, because the package's `rglob("*.py")` audits would otherwise change. Import the locked modules read-only.

| ID | Check | Resolves |
|---|---|---|
| D1 | From `results_d425.json`: per-seed OG6 diffs, per-chain W/T/L, query-weighted chain mean, per-split query counts | B1 |
| D2 | Exact Wilcoxon on per-seed (Haar − 0.5); document how `Z_NULL_haar_random` was built | B1 calibration |
| D3 | Canonical split: bootstrap over query entities and 200 pair seeds, giving a CI on Procrustes − TransE | B1 |
| D4 | OG6 extra arms in the same space: identity, permuted-edge Procrustes, ridge map, shared-basis torus, `Constant_Prior` raw AUC | B1, m2 |
| D5 | Dev-seed OG6 contrasts from `results_dev.json`; document `Z_L3` inputs | B1, m5 |
| D6 | Holm with `p_NB` substituted for OG6; NB at the actual test/calibration ratio, labelled post hoc | B1 |
| D7 | Order-disambiguation with the query replaced by the mean query vector, and with queries shuffled across pairs | M6 |
| D8 | OG3 one-shot bidirectional arm; accuracy after one relaxation step | M1 |
| D9 | OG4 spawn-only, neighbour-vote and nearest-centroid arms | M1 |
| D10 | OG2: static check that `R_super` is unused; gold-span deletion oracle; fold-completeness rate and accuracy given a complete fold; SRC/ORC breakdown | M2 |
| D11 | OG1: `op_assign` confusion table; Abelian training objective and training accuracy; multi-restart; per-type accuracy | M3 |
| D12 | OG5 on validation chunks, labelled exploratory: identity operators, no lag-2 term, no relaxation, per-arm temperature sweep | M4 |
| D13 | `git log --format='%H %ai %ci' -1 20705df`, `git branch -r --contains 20705df`, re-hash the 10 locked files | Provenance |

The addendum's headline should read: 5/6 confirmed under the preregistered rule; OG6 inconclusive; OG3 and OG4 confirmed against controls that could not win; mechanism wording for NPD, "zero backpropagation" and OG1/OG5 attribution corrected.
