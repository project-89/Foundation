# Opus 5.5 Independent Adversarial Audit — `d395_nonabelian_rank_control`

- **Model:** `claude-opus-5-5` (1 independent agent, `--tools ""`)
- **Cost (USD):** `$3.9712065999999995`
- **Usage:** `{"input_tokens": 2, "cache_creation_input_tokens": 260642, "cache_read_input_tokens": 34913, "output_tokens": 93954, "output_tokens_details": {"thinking_tokens": 85951}, "server_tool_use": {"web_search_requests": 0, "web_fetch_requests": 0}, "service_tier": "standard", "cache_creation": {"ephemeral_1h_input_tokens": 260642, "ephemeral_5m_input_tokens": 0}, "inference_geo": "global", "iterations": [{"input_tokens": 2, "output_tokens": 93954, "cache_read_input_tokens": 34913, "cache_creation_input_tokens": 260642, "cache_creation": {"ephemeral_5m_input_tokens": 0, "ephemeral_1h_input_tokens": 260642}, "type": "message"}], "speed": "standard", "fallback_credit": null}`
- **ModelUsage:** `{"claude-opus-5-5": {"inputTokens": 2, "outputTokens": 93954, "cacheReadInputTokens": 34913, "cacheCreationInputTokens": 260642, "webSearchRequests": 0, "costUSD": 3.9712065999999995, "contextWindow": 1000000, "maxOutputTokens": 128000, "thinkingTokens": 85951, "cacheCreationEphemeral5mInputTokens": 0, "cacheCreationEphemeral1hInputTokens": 260642, "canonicalModel": "claude-opus-5-5", "provider": "firstParty", "costBasis": "list"}}`

---

# Audit: `d395_nonabelian_rank_control`, rank-matched Lie-group control

## Verdict: PASS-WITH-REPAIRS, with a narrower claim

The preregistered test does its job: maximal-torus rank does not explain the SU(2)/SO(4) difference. I found no code bug that changes a primary number. Every R1–R4 statistic I could recompute from the disclosed `seed_diffs` matches the report.

The report's interpretation goes further than the data, though. The headline verdict, the "pure rank" label, the idea that SU(2) "resists collapse", and the antipodality mechanism story all need repair before promotion. All the blocking repairs are text or generator changes. A rerun is only needed if you want to claim a mechanism.

**What I could not check:** `raw_runs` and the dev `arms` block were omitted, so seed vectors could only be checked from `seed_diffs`, not rebuilt from raw runs. I also couldn't check REPORT.md's hash on disk, Numba determinism, or that seeds 326–340 had never been used.

---

## The three findings that change the interpretation

**1. SU(2) avoids the swapped label, but at rank 4 it does not generalize better.**
- **Element accuracy is tied.** On 12-pair Q8, SU2_ch4 scores 0.144 and SO4_ch2 scores 0.160. The secondary test gives Δ = −0.017, p = 0.76. All six arms are below the 0.5 Latin baseline.
- **One property drives three headline numbers.** Call z the central element (−1 in Q8, r2 in D4); the z-partner of a label y is z·y. From the confusion matrices, SU2_ch4 predicted z·y on **0 of 960** held-out Q8 items. SO4_ch2 did so on 427/960. That single exclusion mechanically produces:
  - R1's comm = 0;
  - the 12-pair sign|coset of 1.000 (69/69);
  - the Q8 half of R3 (1.000).
- **SU2_ch4 has no usable coset knowledge on the 12-pair design.** Its coset accuracy (0.144) is below the 0.25 chance level for the quotient G/Z(G). It matches the 1/7 you'd get from "exclude z·y, then pick among the other 7". Five of 15 seeds have zero coset-correct items.
- **The exclusion is a fixed sign rule, not knowledge of the group.** On D4 12-pair the same arm predicts the *true* label 0/480 times. The rule happens to be right for Q8 and wrong for D4.
- **Rank 8 is different.** SU2_ch8 does have a real 12-pair element-accuracy edge (0.200 vs 0.010, signs 15/0/0), though it is still far below 0.5.

**2. R1, R2 and R4 sit on floors and ceilings and are not independent evidence.**
- SU2_ch4 comm is exactly 0 and SO4_ch4 comm is exactly 1 on all 15 seeds. So:
  - R1's differences are just SO4_ch2's comm vector;
  - R2 = 1 − SU2_ch8 comm;
  - R4 = SU2_ch8 comm, i.e. R4 = 1 − R2 seed by seed (same SD, 0.0658).
- R4 is fragile:
  - 9 of 15 seeds are tied at zero, leaving 6 effective seeds.
  - p = 0.03125 is the smallest p that 6 seeds can produce.
  - The worst leave-one-out p is 0.0625.
  - The effect is 16/360 items.
- R4 is also mislabelled "pure rank". Going from ch4 to ch8 doubles rank, R Lie dimension, D_T2, U DOF and W together, so it is capacity scaling.
- The verdict text "BOTH … MODULATE" comes from a rule in `generate_report.py`, which is not locked. Under that rule, any R4 rejection becomes a co-equal finding. The rule was not preregistered.

**3. The operator diagnostics are negative, so no mechanism has been identified.**
- No arm learned a representation or anti-representation. Relative residuals at the optimal gauge are 0.50–0.96 everywhere.
- SU(2) center traces are about 0 (−0.05 and +0.08 on Q8). If the arm had learned Q8 inside SU(2) through the spin representation, the trace would be −1.
- "Subgroup geometry" (Q8 ⊂ SU(2)) is therefore not visible in the learned operators. The effect is behavioural.
- SO(4), which contains SU(2), behaves like abelian U(1) (U1_ch4 twin-label rate 0.728). The distinguishing factor is SU(2) transport specifically. It is not non-commutativity, and not "Lie geometry" in general.

---

## 1. Experimental and algebraic fairness

**Verified:**
- **`quat_to_mat4` is a genuine SU(2) embedding.** E₁² = E₂² = E₃² = −I and E₁E₂ = E₃, so the map is an algebra homomorphism. Its image is SU(2)_L ⊂ SO(4), with det = +1 and ‖·‖²_F = 4|q|². The adjoint `mat4_grad_to_quat` is correct entry by entry.
- **Gram 4 gives matched update geometry.** It makes an SU(2) update in matrix space equal to lr times the projected Frobenius gradient, which is the same Riemannian metric SO(4) uses. Tangent projections are correct for S³, for SO(4) (½(G − RGᵀR)) and for U(1).
- **Manifold sampling and retraction are correct.**
  - The polar retraction returns the nearest det = +1 matrix.
  - The Haar SO(4) sampler is correct.
  - Min det stays at 1.000000 throughout.
- **Parameter counts are correct** (704/400/192/1408/800/384). The relaxation kernel is shared bit for bit, and |Ma| = |a| in every arm, so energy scales match.
- **No label leakage.** The oracle only returns binary rewards, and the random-table leak detector is at chance (~0.125) in all arms.

**Remaining confounds**, none of which reverses R1 or R2:
- **2× width at matched rank (disclosed).** At matched rank, D_T2, W and U DOF differ by a factor of 2. The bracketing argument only holds through within-family monotonicity: going ch2→ch4 raises the twin-label rate by +0.35 in SO(4) and +0.26 in U(1), so SO4_ch2's smaller width cannot be what raises its rate. The width-matched pair SU2_ch4 vs SO4_ch4 (0.000 vs 1.000) is in this cohort but was never tested. Report it as exploratory and state the monotonicity argument explicitly.
- **Hyperparameters do not explain R1/R2 along the searched path.**
  - Selection used Q8 element accuracy, not comm.
  - Across every dev config, SU(2) comm12 stays ≤ 0.194 and SO(4) stays ≥ 0.667.
- **The grid itself is weak.**
  - Each grid is a 1-D diagonal through (lr_W, lr_op, wd_W).
  - SO4_ch2 won at the minimum edge, and that edge is its *least*-collapsing config (0.667), so extending below it could shrink R1.
  - SO4_ch4 and U1_ch4 won at the maximum edge.
  - Dev seeds used the same two 12-pair masks as the fresh run. "Fresh" therefore means a fresh initialization and codebook, not a fresh held-out design.
- **SO4_ch2 underfits and has not converged.** Q8 training accuracy is 0.914, with a 12-pair minimum of 0.594. Held-out accuracy rises from 0.21 at sweep 300 to 0.32 at sweep 600. SO4_ch4 fits fully and collapses *more*, so the direction is probably robust, but this should be disclosed.
- **U(1)'s mouth nonlinearity differs.** Its output quartic uses 2-dim blocks while the R arms use 4-dim blocks. This only affects U(1) contrasts.

## 2. EP gradient fidelity

- **The physics checks out.**
  - E = Σ[0.175|x|² + 0.25|x|⁴] − K₁u·a − K₂bᵀMa − oᵀWb, and the kernel forces equal −∇E.
  - The nudge costs match `_loss_scalar`.
  - The symmetric-EP estimators for W, U and M have the right signs and the 1/(2βB) normalization.
  - The complex U(1) gradients are consistent.
  - Per-sample freezing is exact because samples don't interact.
  - The gradcheck restores parameters exactly and does not touch `model.rng`.
- **The 0.0432 error is not a bug.** At the same checkpoint and batch in the ideal regime (β = 1e-3, tol = 1e-12), cos = 0.99999993 and rel_err ≤ 3.9e-4.
- **It matches finite-β bias at a stiff checkpoint.**
  - The production/ideal error ratio is 112–118 across blocks. That sits inside the 60–170 range seen in every arm and is consistent with O(β²) bias (10× β).
  - What is unusual about SO4_ch2 at sweep 600 is that its *ideal* error is 10–40× the other arms'. That points to a soft mode: ideal-regime relaxation took 1128/807/907 steps versus about 300 elsewhere, and production plus/minus phases took 145 vs 435 steps.
  - Tolerance error (residual/λ_min/2β) is not ruled out.
  - The real risk is λ_min < β, which would destabilize the −β phase and cause a basin jump. That did not happen on the checked batch.
- **Coverage is thin.** The checks used one seed (326), one batch per checkpoint, and 12 directions. Batches where relaxation hit the step cap were never checked. SO4_ch2 has 80 free and 145 nudge cap hits, with residuals up to 6.2e-3. That implies roughly 30% gradient error per affected sample, on about 0.13% of steps. This is unlikely to move any result, but the "ALL arms ≤ 0.0432" wording has to be qualified.

## 3. Preregistration and statistics

**Verified:**
- REPORT §10 hashes match PREREG_LOCK, which matches `results.prereg_lock`. The lock time (23:31:39) is before the run start (23:34:18) and end (23:54:38). `frozen_arms` equals the dev `selected_hyperparams`.
- R1–R4 mean, SD and t95 (t₀.₉₇₅,₁₄ = 2.1448) are correct.
- W and the exact p-values (2/2¹⁵, 4/2¹⁵, 2/2⁶) are correct.
- Tie-corrected permutation p-values are correct.
- Holm step-down (2.44e-4 for R1–R3, 0.03125 for R4) is correct.
- R3 = 0.3531 − (−0.3021) is correct.
- BH q-values with m = 34 are correct (e.g. 6.1e-5 × 34/13 = 1.596e-4).
- Spot checks of tables 3B, 6B, 7 and 8 against the summary JSON all matched.

**Issues:**
- **Post hoc pieces and a self-certified lock.**
  - The verdict rule, the BH family and the sensitivity suite are not locked.
  - The lock is local and self-attested. There is no external anchor, and the "independent" recompute is the same author's code on the same libraries, so it is reconciliation rather than independent verification.
- **R3's metric has a selection problem.**
  - sign|coset conditions on coset-correct subsets that differ by arm.
  - SU2_ch4's D4 denominators get as small as about 3 of 32.
  - SU(2)'s Q8 half is a ceiling produced by the exclusion rule.
  - Report R3 alongside two robust companions: the element-accuracy crossover (+0.650, 15/0/0) and the rank-8 replication (+0.84, 15/0/0).
- **Statistical caveats that do not affect the primaries.**
  - `scipy.wilcoxon(method="exact")` uses the untied null distribution even when there are ties. The tie-corrected permutation p is the right one (e.g. 0.4263 vs 0.4171 on one secondary). The primaries are unaffected.
  - Rates in steps of 1/24 are not exact floats (0.708…333 vs 0.708…334), so `rankdata` splits genuine ties. This doesn't matter for the one-signed primaries.
- **Generator housekeeping.**
  - Latent bug: leave-one-out labels seeds with `fresh_seeds[:len(d)]` after NaN rows are dropped, so a dropped middle seed would be mislabelled. It is not triggered here.
  - The BH family mixes 6 leak-detector null tests in with substantive contrasts.

## 4. Antipodality and center flips

**The computation is clean.** Indexing is correct, evaluation relaxes from zero, and the cosine is invariant to per-channel orthogonal gauge.

**It is not an independent mechanism measure:**
- **It largely restates the prediction.** f_b contains Wᵀo, so the hidden state b already carries the predicted label. b-cos and o-cos agree to within 0.07 in all 24 rows.
- **Two columns are redundant.** On 12-pair splits, `rev_nc` is identical to `all_nc` by construction.
- **Antipodality is not necessary for the effect.** On 8-pair Q8, SU2_ch4's b-cos is only −0.157, yet its z-partner exclusion is perfect.
- **The operators don't support it** (center trace ≈ 0, see finding 3).
- **The commuting-pair control cosine is trivially high**, because the same label gives the same output state.

**Center flips are the corroboration that is not tautological.**
- In the 12-pair design the whole center block is held out. Those four cells have no trained twin, and they form their own 2×2 Latin sub-problem with two possible completions.
- Flips by arm:

  | Arm | Center flips |
  |---|---|
  | SO4_ch4 | 115/120 |
  | U1_ch8 | 118/120 |
  | U1_ch4 | 92/120 |
  | SO4_ch2 | 74/120 |
  | SU2_ch4 | 0/120 |
  | SU2_ch8 | 6/120 |

- So SO(4) and U(1) are choosing a coherent, globally z-twisted Latin completion. That completion has no identity row, so it is not a group table. They are not simply copying each twin's label.
- In this design the training set never contains an NC pair in both orientations, so the data never directly shows non-commutativity.

**Exploratory result worth promoting:** on D4 12-pair, SO4_ch4 scores 0.756 [0.621, 0.891]. This is the only result in the study above the Latin baseline. SO(4) picks the group completion on D4 and the twisted one on Q8.

---

## MUST-FIX

### Text or generator only (blocking)

- **T1 — Rewrite the headline.** Replace it with: "Rank does not explain the SU(2)/SO(4) difference; transport-group identity does (mechanism open)." Disclose that the verdict rule was not preregistered.
- **T2 — Rename capacity contrasts.** R4 and the SO(4)/U(1) secondaries become "capacity scaling (all dims ×2)". In the summary, add R4's leave-one-out fragility, its 9/15 ties, and its 16/360 effect size.
- **T3 — Put element accuracy next to R1** in the executive summary. State: element-accuracy parity (p = 0.76); below-chance coset accuracy (0.144 vs 0.25); and that 12-pair sign|coset = 1.000 is mechanically implied by z-partner exclusion and rests on only 10/15 seeds.
- **T4 — Add the z-partner exclusion table** for every arm, computed from the existing `confusion_matrices`.
- **T5 — Disclose the dependencies:** R1 = the SO4_ch2 vector, R2 = 1 − R4 seed by seed, and the floor/ceiling structure.
- **T6 — Reframe antipodality** as a readout-coupled correlate. Give the 8-pair counterexample, interpret the negative homomorphism and center-trace diagnostics, and remove "confirms the antipodality hypothesis".
- **T7 — Move design facts into the executive summary:**
  - there is only one 12-pair design (two transposed masks);
  - dev tuning used the same design;
  - there are no two-orientation NC witnesses in training;
  - center flips show a coherent global z-twist.
- **T8 — Qualify the gradcheck claim.** Scope it to "seed 326, one batch per checkpoint", explain the 4.3% via the ideal-regime comparison, and disclose cap-hit counts.
- **T9 — Report the width-matched pair.** Add SU2_ch4 vs SO4_ch4 as exploratory and state the monotonicity argument behind the bracketing claim.
- **T10 — Report R3 properly.** Show it with per-seed denominators, the element-accuracy crossover and the rank-8 replication.
- **T11 — Fix the generator:**
  - LOO seed labelling after NaN drops;
  - rational rounding before ranking;
  - split the leak-detector tests out of the BH family;
  - call the provenance step "reconciliation", not independent re-derivation.
- **T12 — Anchor the lock externally.** Commit the lock, code, `results.json` and `REPORT.md` hashes to git now. State plainly that the original lock was local only and that the order of events cannot be proven after the fact.

### Code or rerun (blocking only for mechanism claims; otherwise next study)

- **C1 — Feedforward diagnostic.** Regenerate the checkpoints deterministically from the locked code and seeds. Then compute cos(M(R(h))U(g), M(R(g))U(h)) per channel, plus b with the output clamped to o = 0. Without this, no antipodality mechanism can be claimed.
- **C2 — Log predictions per cell, not just per label.** This tests whether SU(2)'s sign exclusion follows a fixed rule and explains its inversion on D4.
- **C3 — Extend the hyperparameter grids.** Push SO4_ch2 below cfg 0 and add points off the diagonal. Push SO4_ch4 and U1_ch4 past their maximum edge. If any SO(4) config's twin-label rate approaches SU(2)'s, R1 weakens.
- **C4 — Attribute the gradcheck error.** On the SO4_ch2 sweep-600 batch, run β = 0.01 with tol = 1e-12, and β = 0.003 with tol = 1e-6. Also gradcheck at least one batch where relaxation hit the step cap.
- **C5 — Test generality.** Use new ambiguous designs and new groups. A falsifiable replacement for "Lie geometry" is the Frobenius–Schur hypothesis: Q8's faithful irrep is quaternionic type (−1), D4's is real type (+1). It predicts SU(2) wins on Q16 and Dic_n and loses on D_n, with SO(4) the reverse. Treat it as a hypothesis, since no arm learned a representation.
- **C6 — Training-length sensitivity** for SO4_ch2: run 1200 sweeps on dev seeds.

---

## Promotable claim (`project-89/Foundation`, d395)

> **d395 — rank-matched transport control (prereg Holm m=4, n=15 fresh seeds 326–340).** In a binary-reward EP transport learner on 8×8 group-completion tasks, the SU(2)-vs-SO(4) difference in held-out swapped-order behaviour (d392) is **not explained by maximal-torus rank**. On the 12-pair Q8 held-out design, SO(4) transport predicts the trained twin's label on 64.7% (rank 4) and 100% (rank 8) of held-out non-commuting cells, versus 0.0% and 4.4% for SU(2) at the same rank and right-transport Lie dimension (R1, R2: 15/15 seeds, Holm p = 2.4×10⁻⁴). Abelian U(1) at rank 4 behaves like SO(4) (72.8%). The distinguishing factor is therefore SU(2) transport specifically, not rank and not non-commutativity. On 8-pair splits at rank 4, SU(2) vs SO(4) shows a Q8/D4 crossover in sign-given-coset accuracy (R3: +0.66, 14/15, Holm p = 2.4×10⁻⁴) and in element accuracy (+0.65, 15/15, exploratory; rank-8 replication +0.84). The direction matches Q8 ⊂ SU(2) and D4 having no faithful image in SU(2).

**Qualifications, required whenever this claim is cited:**
1. **This is a difference in how arms fail, not in how well they generalize.**
   - On 12-pair Q8 at rank 4, element accuracy is indistinguishable (0.144 vs 0.160, p = 0.76), and all arms are below the 0.5 Latin baseline.
   - SU2_ch4 never predicts the z-partner of the true label (0/960 held-out Q8 items). This alone produces its comm = 0 and its sign|coset = 1.
   - Its 12-pair coset accuracy is below quotient chance.
   - On D4 12-pair it never predicts the correct label (0/480).
2. **R1, R2 and R4 rest on one combinatorial design.** That design has only two transposed masks, contains no non-commuting pair in both orientations in training, and holds out the whole center block. Dev tuning used the same design.
3. **The capacity effect is real in SO(4) and U(1), negligible in SU(2).**
   - Doubling all dimensions within a family raises the twin-label rate in SO(4) (+0.35) and U(1) (+0.26).
   - In SU(2) the effect is +0.044 (R4: nominal Holm p = 0.031, but zero-inflated and leave-one-out p = 0.0625).
   - This is capacity, not rank in isolation.
4. **The mechanism is unidentified.**
   - No arm learned a representation or anti-representation (relative residuals 0.50–0.96, center traces ≈ 0 rather than −1).
   - Hidden-state antipodality is coupled to the readout and is absent on 8-pair splits, where SU(2)'s exclusion is still perfect.
5. **Width, readout and U DOF differ 2× at matched rank.** This is bracketed by the width-matched SU2_ch4 vs SO4_ch4 contrast (0.000 vs 1.000, exploratory) together with within-family monotonicity.
6. **EP gradients were checked on seed 326 only.** Production bias was ≤ 4.3% (SO4_ch2; 0.04% in the ideal regime), and batches where relaxation hit the step cap were not checked.
7. **The preregistration lock was local and has no external anchor.**