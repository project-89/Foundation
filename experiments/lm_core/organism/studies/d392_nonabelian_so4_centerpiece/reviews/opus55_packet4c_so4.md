# Opus 5.5 Independent Adversarial Audit — Packet 4c (`nonabelian_so4_centerpiece/`)

- **Model:** `claude-opus-5-5` (1 independent agent, `--tools ""`)
- **Cost (USD):** `$4.1957466`
- **Usage:** `{"input_tokens": 2, "cache_creation_input_tokens": 264207, "cache_read_input_tokens": 34913, "output_tokens": 103755, "output_tokens_details": {"thinking_tokens": 96415}, "server_tool_use": {"web_search_requests": 0, "web_fetch_requests": 0}, "service_tier": "standard", "cache_creation": {"ephemeral_1h_input_tokens": 264207, "ephemeral_5m_input_tokens": 0}, "inference_geo": "global", "iterations": [{"input_tokens": 2, "output_tokens": 103755, "cache_read_input_tokens": 34913, "cache_creation_input_tokens": 264207, "cache_creation": {"ephemeral_5m_input_tokens": 0, "ephemeral_1h_input_tokens": 264207}, "type": "message"}], "speed": "standard", "fallback_credit": null}`
- **ModelUsage:** `{"claude-opus-5-5": {"inputTokens": 2, "outputTokens": 103755, "cacheReadInputTokens": 34913, "cacheCreationInputTokens": 264207, "webSearchRequests": 0, "costUSD": 4.1957466, "contextWindow": 1000000, "maxOutputTokens": 128000, "thinkingTokens": 96415, "cacheCreationEphemeral5mInputTokens": 0, "cacheCreationEphemeral1hInputTokens": 264207, "canonicalModel": "claude-opus-5-5", "provider": "firstParty", "costBasis": "list"}}`

---

# Adversarial audit: Promotion Packet 4c (`nonabelian_so4_centerpiece/`)

## Verdict: **PASS-WITH-REPAIRS**

**What holds up:**
- **Statistics check out.** I recomputed all 60 per-seed primary differences from the `summary` vectors and they match. So do the means, t-CIs, sign counts, Wilcoxon W, the exact p-value fractions and the Holm adjustments.
- **P2, P3 and P4 are robust.** P1 passes under the locked test, but only just.
- **The gradient-fidelity confound from Track 4b is closed.** The SO(4) arm settles it.

**What needs repair:**
- **The primary table has a wrong column.** All four IQRs in REPORT §4 are wrong.
- **Several diagnostic numbers can't be traced** to locked code or to the data supplied.
- **The mechanism story claims more than the confusion matrices show.** On 12-pair Q8, `SU2__R_lin` gets the coset *below* chance. The SO(4) and R4 cells learn Q8's quotient structure better than SU(2) does; they only get the sign wrong.

No new experiment is required if the claims are scaled back. Keeping the "Lie-group geometry / faithful quaternionic irrep" language would need the rank-matched control in M5.

**Scope:** I used no tools. I couldn't compute SHA-256 of the files. The compacted `dev_sweep.json` is not the file the lock hashed. Numbers that live only in `raw_runs` or in dev `cells` are marked "unverifiable".

---

## 1. Experimental and statistical integrity

### Recomputation: all match

| | Signs (+/−/0) | Mean | t-CI | W | Exact p | Holm p |
|---|---|---|---|---|---|---|
| P1 | 9/4/2 | 0.1354 | [0.010, 0.261] | 17 | 392/8192 = 0.0479 | 0.0479 |
| P2 | 13/0/2 | 0.3104 | [0.192, 0.429] | 0 | 2/8192 = 0.000244 | 0.000732 |
| P3 | 12/1/2 | 0.1458 | [0.036, 0.256] | 8 | 50/8192 = 0.00610 | 0.0122 |
| P4 | 15/0/0 | 0.8542 | [0.725, 0.983] | 0 | 2/32768 = 6.1e-5 | 0.000244 |

The P4 arms (+0.3146 and −0.5396) and all the §4 and §5 exploratory numbers I spot-checked also match.

### Findings

**1. The §4 Median/IQR column is wrong for all four tests.** The medians are right. The IQRs match neither `results.json` nor `np.percentile` applied to the seed differences.

| | REPORT | results.json (= my recomputation) |
|---|---|---|
| P1 | [0.000, 0.250] | [−0.0156, 0.2969] |
| P2 | [0.141, 0.453] | [0.1563, 0.4375] |
| P3 | [0.031, 0.219] | [0.0313, 0.2813] |
| P4 | [0.719, 1.016] | [0.6641, 1.0391] |

P1's upper value of 0.250 can't be produced by any numpy quantile method from those 15 differences. A primary-table number that doesn't trace to the data is disqualifying until fixed.

**2. Tie handling.** SciPy's `method="exact"` drops zeros and then uses the no-ties null; the 2¹³ denominators confirm this. The data are heavily tied (multiples of 1/32). I enumerated the tie-corrected exact permutation p by hand:
- P1: 384/8192 = 0.0469
- P3: 46/8192 = 0.0056
- P2 and P4 are unchanged, because every difference has the same sign.

The locked conclusions stand.

**3. P1 is fragile.**
- Sign test (9 vs 4): p = 0.27.
- Pratt zero-handling: p ≈ 0.056 by normal approximation.
- Dropping seed 311 or seed 315 (each +0.5): p ≈ 0.09.
- Paired t-test: p ≈ 0.036.

Its Holm p equals the raw p because it is the largest of the four. Report P1 as "marginal under the locked test".

**4. Multiplicity.** The Holm family of 4 is correct. All 39 secondary tests are labelled exploratory. Some aren't in the lock's prose list (the chance tests, readout tests and Abelian tests), but they are in the hashed `run_centerpiece.py`, so they count as pre-specified. I found no hidden inflation of the primary family.

**5. Dev and fresh data are separate.** Seeds, split RNG streams, model seeds (`seed*100+idx` vs `seed*1000+g_tag*17+idx`) and codebooks are all disjoint. Hyperparameters were selected on Q8 only, so D4 is effectively a transfer test. That makes P4 conservative for SO(4).

**6. Lock.** The hash strings are identical across PREREG_LOCK, `results.prereg_lock` and REPORT §9. The timestamps are consistent (2228 s = 37:08). However:
- The lock has no external anchor: it was written 9 seconds before the run and not committed.
- The split `used` set is per-seed, so split masks can repeat across seeds; this hasn't been checked.

---

## 2. Physics, Lie-group geometry and EP fidelity

### SO(4) is genuinely SO(4)
- **Initialization.** QR with sign fix gives Haar on O(4). Right-multiplying the det = −1 matrices by a fixed reflection maps Haar to Haar on SO(4).
- **Tangent projection.** ½(G − MGᵀM) = M·skew(MᵀG), which is correct for SO(n).
- **Retraction.** Kabsch polar retraction with the smallest singular vector flipped; minimum det = 1.0 is logged.
- **Gram factors.** ΦᵀΦ = 4I for SU(2) and 2I for U(2), so dividing by these gives the same ambient step −lr·Π(G) for every transport. SO(4) uses factor 1, which is correct.
- **R4 control.** R4 starts from the same Haar SO(4) distribution, so SO4 vs R4 differ only by the constraint (plus `wd_op`). That's a good design.
- **No leakage.** `learn_step` only sees binary rewards. Gradchecks restore parameters exactly and use a separate RNG. `predict` doesn't consume the model RNG.

### Handicaps and advantages
- **No parameterization handicap.** SO(4) contains SU(2)_L exactly, so the faithful Q8 solution is reachable from SO(4). Its failure on Q8 is inductive bias, not a representability limit.
- **`SO4__R_lin` was selected at a grid corner on three axes:** `lr_op` 5.2 (the maximum), `lr_W` 0.08 (the minimum), `wd_W` 0.10 (the maximum). R4 got a sensitivity table (SF-2). SO(4) is now the P3/P4 comparator and has none.
- **`H_lin` is not a neutral readout.** Its blocks are the quaternion algebra in the *same embedding* as the SU(2) transport. So the whole `SU2__H_lin` map is quaternion-linear, with Q8's elements as quaternion units. P2 is effectively "a quaternion-native architecture vs R4". `R_lin` is the neutral readout, and that is where P1 is only marginal.

### Gradient fidelity
- **The confound is closed as an explanation for the direction of P1–P4.** SO(4) has cos ≈ 1.00000, converges in about 140 steps, reaches train accuracy 1.000, and collapses as hard as R4 or harder.
- **Caveats:**
  - There is one gradcheck per cell×checkpoint (seed 311, split 2), with 12 random directions.
  - `R4__R_lin` at sweep 200 has cos 0.993 but rel_err 0.16 (W block 0.10), i.e. a 10–16% magnitude error.
  - Only the per-episode p95 residual is summarized. The maximum residual and the fraction of capped training steps aren't reported, and R4's median nudge steps run about 250–420 against a 2500 cap.
- **Misattribution (nit):** Gram normalization doesn't improve the gradcheck cosines, which are computed on raw gradients. Fidelity comes from the tolerance, β and step settings.

### `R4__H_lin` eval-cap hits and `R4__R_lin` train accuracy
- **Cap hits are not material.** The residual reached 3.0e-5, against 13/0 seed signs in P2, with `R4__H_lin` at ≤ 0.125 per seed. They are cheap to close by re-evaluating with a larger cap. Checkpoints weren't saved, so that means a deterministic retrain.
- **`R4__R_lin` is under-fit:**
  - Train accuracy is 0.79–0.83.
  - It is 0.60 on the random table, despite having the most parameters (1152).
  - The dev rule ranked configs by held-out accuracy and ignored fit.
  
  So P1's comparator is not converged. P3 (SO(4), train 1.000, same collapse) shows the effect's direction isn't an underfitting artifact. That makes P1 redundant with P3, and the weaker of the two.

---

## 3. What the confusion matrices actually show

### Coset vs. sign decomposition (my computation from `confusion_matrices`, 480 items pooled per cell)

12-pair Q8:

| Cell | Element accuracy | Coset accuracy | Sign correct, given coset correct |
|---|---|---|---|
| SU2__H_lin | 0.348 | 0.373 | 0.93 (167/179) |
| **SU2__R_lin** | 0.181 | **0.181** (< 0.25 chance) | 1.00 (87/87) |
| U2__H_lin | 0.267 | 0.744 | 0.36 |
| U2__R_lin | 0.167 | 0.631 | 0.26 |
| SO4__H_lin | 0.000 | **1.000** | 0.00 |
| SO4__R_lin | 0.035 | **1.000** | 0.035 |
| R4__H_lin | 0.038 | 0.927 | 0.04 |
| R4__R_lin | 0.046 | 0.771 | 0.06 |
| U1_ch8 | 0.004 | 0.973 | 0.004 |

For `SU2__R_lin`, the per-seed `ho_axis` vector is identical to the per-seed `ho` vector.

**What this means:**
- P1 and P3 measure "SU(2) never adopts the sign-flipped completion". They do not measure "SU(2) learns more of Q8".
- By coset accuracy, SO(4) learned *more* of Q8's quotient structure than `SU2__R_lin` did.
- SU(2)'s 0% swapped-order rate is close to structural: its comm-pred rate is exactly 0.

### The 8-pair stratum is the clean dissociation (sign correct, given coset correct)

| | Q8 | D4 |
|---|---|---|
| SU2__R_lin | 0.995 | 0.82 |
| SO4__R_lin | **0.51** (coin flip) | **0.98** |

Also, on 12-pair D4 `SO4__R_lin` scores 0.54 (near a coin flip) and `SO4__H_lin` 0.70. So "#1 D4 learner" on 12-pair rests mostly on getting the coset right.

### Further interpretive problems

**a. The 12-pair design builds in a symmetric shortcut.** It holds out one ordering of *every* non-commuting pair, plus the whole center block, so the training data are consistent with a symmetric function. The twin always shares the coset, which makes "swapped-order" identical to "right coset, wrong sign". The comm-pred rate does confirm the twin-copy reading for SO(4).

**b. Every collapse-prone cell flips the center×center block (25% of 12-pair items).**
- `SO4__H_lin` predicts 1·1 = −1 on 120/120 center items. Counts for the others: `SO4__R_lin` 112, `U1` 115, `R4__H_lin` 102, `R4__R_lin` 85. SU(2) flips at most 3.
- A symmetric completion doesn't produce this.
- No group can produce it either: in any group, 1·x = x for some x forces 1 = e, so 1·1 = 1.
- So "abelianized quotient homomorphism" misdescribes the collapse. It is non-group interpolation.

**c. 0.125 is not the no-structure null.**
- On Latin-square held-out cells, the correct label never appears in the same training row or column. So a row/column memorizer scores exactly 0. `SU2__R_lin` at 0/480 on 12-pair D4 is that fingerprint.
- A Latin-square completion solver, which uses no group structure at all, can beat 0.125.
- The center block is always an intercalate, so Latin constraints alone can't fix its sign.
- For learners that already get the coset right, chance on the 12-pair sign is 0.5.

**d. The stated mechanism is wrong.** "Finite abelian subgroups of SU(2) are cyclic" isn't the operative fact, because the learned R(g) don't form a group. The operative fact is rank:
- Commuting non-central elements of SU(2) share one maximal torus (rank 1).
- SO(4) and U(2) both have rank 2 (T² = U(1)_L × U(1)_R).
- Total commuting phases: SU2×4 = 4; U2×4 = SO4×4 = 8, which equals `U1_ch8`.

Rank-capacity competes with "Lie-group geometry / Frobenius–Schur" as the explanation. It is incomplete too: it predicts U2 ≈ SO4, but the swapped rates are 45% vs 97%. Neither account is established.

**e. The D4 arm of P4 is predetermined by algebra.** s and sr are involutions, and −I is SU(2)'s only involution, so both map into {±I}. Since r = s·sr, every homomorphism D4 → SU(2) lands in {±I}. So SU(2)ⁿ can only express D4's sign characters and can never carry the central sign. The D4 arm is a positive control; the Q8 arm is the informative one.

**f. U(2) undercuts the "uniquely SU(2)" reading.** U(2) is a compact Lie group that contains SU(2). It matches SU(2) on 12-pair Q8 at `R_lin` (p = 0.79) and has the best overall Q8 score at `H_lin` (0.582).

**g. P3's name is wrong.** SU(2) and SO(4) are both compact Lie groups, so P3 contrasts subgroup restriction, not "Lie group vs compactness".

**h. Diagnostic metrics.**
- `U1`'s "opt_anti" is an identity-gauge mean-absolute residual, a different formula from the factorial cells, so the two aren't comparable.
- R4 center traces outside [−1, 1] (−1.623 in §6A; −9.7 to 24.6 in `summary`) are pinv artifacts.
- The minCh values are a best-of-4-channels selection and are unverifiable here.
- R̂(−1) ≈ −I is largely pinned by the trained (±1, x) cells, so it isn't evidence of non-commutative structure.

**i. "Compactness helps D4" holds only at `H_lin`.** At `R_lin`, p = 0.055 and the CI includes 0.

---

## 4. Honesty of §8

§8.1 is accurate as far as it goes: `SU2__R_lin` is at chance, and P1/P3 are driven by the other cells collapsing below chance.

It omits:
- the coset-level reversal,
- the center-block flip,
- the problem with 0.125 as a baseline,
- P1's fragility,
- that the D4 arm is algebraically predetermined,
- the rank-capacity alternative,
- the `H_lin`/SU(2) alignment.

These claims contradict §8.1 and the confusion matrices, and should go:
- Executive summary #2: "true compact-Lie-group double dissociation".
- Executive summary #5: "Confirm MF-3" (the data are consistent with it, not a confirmation).
- §6A: "only transport that learns an oriented, faithful quaternionic irrep".

---

## 5. MUST-FIX before Foundation promotion

**Numbers and provenance**
- **M1.** Regenerate every REPORT table from `results.json` with a hashed report script. Fix the §4 IQRs. Add an assertion that reconciles REPORT against `results.json`.
- **M2.** Ship and hash the aggregation code behind opt_hom, opt_comm, minCh and the 3/60 cap count, and label those numbers post-hoc. Publish hashes of the full, uncompacted `results.json` and `dev_sweep.json`, and verify the lock with `shasum -a 256` on all five files.

**Claim repairs (text only)**
- **M3.** Reframe P1 and P3 and the §1 and §6A narrative. Add seed-level coset and sign-given-coset columns for every cell and stratum. Delete the "faithful quaternionic irrep" claim, or restrict it to `SU2__H_lin` with seed-level evidence.
- **M4.** Label P1 marginal and include the sensitivity numbers from §1.
- **M5.** Replace the "cyclic abelian subgroups" mechanism with the rank-1 maximal-torus fact, and name rank-capacity as an untested alternative. Rename P3. If the "geometry" claim is kept, run a pre-registered rank-matched control: U1 with 4 channels, SU2 with 8 channels, or SO4 with 2 channels.
- **M6.** State that the D4 arm is algebraically expected, and present P4 as a robust SU(2)×SO(4) crossover whose informative arm is Q8.
- **M7.** Replace the 0.125 framing in §1.6, §7 and §8.1 with per-split deterministic baselines (row/column memorizer, Latin completion), or state the limitation explicitly.
- **M9.** Restrict "compactness helps D4" to `H_lin`, and disclose that `H_lin` is quaternion-aligned with the SU(2) transport.

**Reporting from data you already have**
- **M8.** Add an SO(4) hyperparameter sensitivity table from the existing dev `cells`: 12-pair Q8 accuracy and swapped rate for all 6 configs, noting that `SO4__R_lin` was selected at a grid corner.

## 6. NICE-TO-HAVE
- Pre-register the 8-pair sign-given-coset crossover as the next primary test, plus a second group pair (Dic₃/D₆ or Q₁₆/D₈).
- Save checkpoints. Re-evaluate the capped `R4__H_lin` splits with a larger step cap.
- Report the maximum residual and the fraction of capped training steps for each cell.
- Run gradchecks on more seeds and splits, and show rel_err prominently.
- Measure the cosine between b(g,h) and b(h,g) to test the antipodality explanation for SU(2)'s 0% swapped rate.
- Explain the center-block flip.
- Apply Benjamini–Hochberg FDR across the 39 exploratory tests.
- Commit locks to git before each run.
- Check that split masks are unique across seeds.
- Use more random-table splits. `SU2__R_lin` scores 0.154 and its CI excludes 0.125 (8 of 9 non-tied seeds positive, p ≈ 0.04 unadjusted). That is consistent with multiplicity across 9 cells, but the leak detector has low power, and the code shows no leak path.
- Add a train-fit-matched `R4__R_lin` sensitivity run.
- Nits:
  - `dev_sweep.py`'s comment says the R4 `lr_op` range ends at 2.50; the grid maximum is 2.40.
  - Some t-CIs exceed 1.
  - "train_acc = 1.000" for `SO4__H_lin` is actually 0.997.
  - The compaction note says REPORT keeps full precision; it doesn't.

## 7. Suggested promotable claim

"With matched, clean EP gradients (all cells cos ≥ 0.993) and n = 15 fresh seeds under Holm correction: on 12-pair Q8, where the training data admit a symmetric completion, SO(4), M₄(ℝ) and U(1)⁸ transports adopt a coset-correct, sign-flipped, non-group completion. SU(2)-constrained transport never does (0–2.5% swapped). At `R_lin` it also fails to recover the coset (18%), and only `SU2__H_lin` and `U2__H_lin` exceed 0.125. P2–P4 are robust; P1 is marginal. P4 shows an SU(2)-vs-SO(4) crossover between Q8 and D4 on 15/15 seeds. Its D4 arm is predicted by representation theory, and its clearest expression is the 8-pair central-sign dissociation."