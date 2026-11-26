# Opus 5.5 Independent Adversarial Audit — `d400_frobenius_schur_control`

- **Model:** `claude-opus-5-5` (1 independent agent, `--tools ""`)
- **Cost (USD):** `$3.8457586`
- **Usage:** `{"input_tokens": 2, "cache_creation_input_tokens": 237386, "cache_read_input_tokens": 34913, "output_tokens": 96984, "output_tokens_details": {"thinking_tokens": 87774}, "server_tool_use": {"web_search_requests": 0, "web_fetch_requests": 0}, "service_tier": "standard", "cache_creation": {"ephemeral_1h_input_tokens": 237386, "ephemeral_5m_input_tokens": 0}, "inference_geo": "global", "iterations": [{"input_tokens": 2, "output_tokens": 96984, "cache_read_input_tokens": 34913, "cache_creation_input_tokens": 237386, "cache_creation": {"ephemeral_5m_input_tokens": 0, "ephemeral_1h_input_tokens": 237386}, "type": "message"}], "speed": "standard", "fallback_credit": null}`
- **ModelUsage:** `{"claude-opus-5-5": {"inputTokens": 2, "outputTokens": 96984, "cacheReadInputTokens": 34913, "cacheCreationInputTokens": 237386, "webSearchRequests": 0, "costUSD": 3.8457586, "contextWindow": 1000000, "maxOutputTokens": 128000, "thinkingTokens": 87774, "cacheCreationEphemeral5mInputTokens": 0, "cacheCreationEphemeral1hInputTokens": 237386, "canonicalModel": "claude-opus-5-5", "provider": "firstParty", "costBasis": "list"}}`

---

# Adversarial audit: `d400_frobenius_schur_control`

## Verdict: PASS-WITH-REPAIRS

The preregistered result holds. All four primary tests, FS1–FS4, reject under Holm on 15 fresh seeds. The statistics are computed correctly, and the crossover replicates under three different arm pairings.

What does not hold is the interpretation layered on top:
- **The headline is too broad.** "Frobenius–Schur hypothesis confirmed" claims more than two dicyclic-vs-dihedral pairs can support.
- **FS4 does not test Frobenius–Schur type.**
- **The operators did not learn homomorphisms.** The report never says so.
- **C1 is a mathematical identity**, not an empirical result.
- **C4 is mislabeled** on three counts.
- **The report generator hardcodes conclusions** while claiming "zero hardcoded literals".

A narrowed claim can be promoted after text and generator fixes alone. A mechanism claim needs reruns.

**What I could and couldn't check.** I could not recompute SHA-256 hashes, and I did not see `raw_runs`, `d395_replay_lib.py`, the dev grid logs or the C2 cell maps. I re-derived or recomputed the following, and all of it matches:
- The table construction (encoding s^f r^k), the Frobenius–Schur indicators analytically, and the quaternion multiplication used in the embedding check.
- The exact count 274/32768 for `rank8_O12`, by counting partitions.
- The full 28-row BH table and the Holm adjustment.
- The FS1 and FS2 means and the FS1 confidence interval.
- Confusion matrix against the 40-row table, for four rows:
  - Dic3 / SU2_ch4: diagonal 645, one z-partner hit, coset-correct 646.
  - Q16 / SU2_ch4: 876 and 0.
  - Q16 / SO4_ch2: 101 + 120 = 221.
  - D8 / SU2_ch4: 164.

## 1. Part 1: C1, C2, C4

### C1 is an exact identity, so the 1e-16 match carries no evidence

With o ≡ 0 the dynamics split by channel. Take M orthogonal and |u_c| = 1. Starting from zero, the shape a = α·u, b = β·M·u is preserved by the update rule, including the momentum restart. The restart's dot product comes out the same for every channel.

The two scalars evolve identically for every channel and every sample:
- (μ + gα²)α + K1 + K2β = 0
- (μ + gβ²)β + K2α = 0

So b_{o=0}(t) = β(t)·M(R(h))U(g) at every step, not only at convergence. Cosines ignore scale, so `ff_cos ≡ b_o0_cos` holds even for an unconverged relaxation. Matching to 1e-16 is a useful code-consistency check: it cross-validates the new feedforward path against the new clamped relaxation. As evidence it is empty.

What C1 does show:
- The learned forward transport of SU2_ch4 on Q8 12-pair is antipodal on twin pairs (−0.756), while the SO4 and U1 arms are aligned.
- Readout feedback at inference time is a small perturbation (cos(b_o0, b_free) between 0.89 and 0.99).

It does not show "NOT readout feedback" in any causal sense. U and R were learned under the full dynamics with W coupled in. The supportable wording is: "present in the forward transport at inference."

The executive summary also compares against SO4_ch4 (+0.900) rather than the rank-matched SO4_ch2 (+0.676).

### C2: the numbers are consistent, but the mechanism narrative overreaches

The arithmetic checks out: 145/160 is 90.6%, and the ranks are internally consistent.

**Q8 has a clean derivation the report lacks.** Suppose the transport carries the central sign, so v_{zy} = −v_y. Then the least-squares linear readout onto orthogonal codewords is W·v_y = (c_y − c_{zy})/2. That puts c_{zy} at maximum energy for every cell labelled y, whether or not the cell has a twin. So the Q8 "excluded-codeword anti-alignment" is the expected readout geometry of a representation that encodes the sign. This is testable: measure cos(o, c_y − c_{zy}) on training cells.

**D4 is unexplained.** rank_true = 6.97 alongside rank_z = 3.26 rules out both simple stories. A sign flip and a twin-copy both predict o ≈ c_{zy} − c_y, which would put zy on top (rank_z ≈ 0). "The SU(2) sign obstruction inverts this anti-alignment onto the true label" describes the data; it doesn't explain it.

Two more points:
- On Q8, the readout W·b_o0 is more accurate than the free equilibrium (58 vs 36 correct; 145 vs 130). Feedback at inference hurts SU2_ch4 there, and the report should say so.
- Each 160-cell pool is 5 d395 seeds × 2 splits × 16 cells. Label it exploratory.

### C4: mislabeled three ways

1. **It is not a 2×2.** It is four cells of a 3 (β) × 2 (tol) grid. The tol = 1e-12 cells also change dt (0.10 → 0.08) and the step cap (2500 → 12000).
2. **"Zero tolerance error" overstates it.** Tightening tol moves R_tan error from 0.0432 to 0.0442. That is negligible, and slightly in the wrong direction.
3. **"O(β²)" contradicts the data.**
   - Going from β = 0.01 to 0.003 cuts error 33× for R_tan, 18× for W and 27× for U_tan. Pure β² scaling predicts 11×.
   - Fitting aβ² + bβ⁴ to the two tol = 1e-6 points gives a β⁴ contribution of about 0.031 against about 0.012 from β² at production β. So production β = 0.01 is outside the asymptotic regime, consistent with a soft mode.
   - The β = 0.001 point is probably at the floor set by finite differences and tolerance.
   - The generator's rule (`<0.15` thresholds) never tests any scaling.

**Cap-hit batches:**
- One of the three probed batches is severe. D4 s326 sw152, a nudge cap hit, has R_tan cos 0.687 with relative error 2.67, and U_tan relative error 2.88. The gradient error is larger than the gradient itself.
- The batch with the worst residual (D4 s335, 5.6e-3) is benign (cos 0.9999).
- On Q8 s333 even the ideal regime has 4–6% error (cos 0.998). That points to a near-degenerate equilibrium, or the finite-difference relaxations landing in a different basin. Disclose it.
- How the three batches were chosen is undocumented.

### The replay library is not a duplicate

"`d395_replay_lib.py` omitted as duplicate of audited d395 engine" is false. Part 1 calls `learn_step(..., capture_cap_hit=)`, which returns a (reward, snapshot) pair, plus `compute_c1_diagnostics`, `run_ep_gradcheck_custom` and the energy and prediction grids. All of that is new code.

The 240/240 bit-for-bit replay validates only the training path and the b_free cosine path. The feedforward, b_o0 and W·b_o0 quantities, the C2 grids and the C4 gradchecks are unaudited.

## 2. Algebra and split validity

### What is correct

- **Tables:** elements are encoded as s^f r^k, and the multiplication recurrence is derived correctly.
- **SU(2) embedding of Dic_n:** θ = π/n, verified numerically as a faithful homomorphism. The Hamilton product is correct.
- **Centers:** {0,3} for order 12 and {0,4} for order 16.
- **Involutions:** 1 vs 7 at order 12; 1 vs 9 at order 16.
- **Non-commuting ordered pairs:** 72 and 144, which match the conjugacy-class counts (12·6 and 16·7 commuting pairs).
- **z-anti pairs:** zero at order 12, because z = r³ is not in ⟨r²⟩. At order 16 the count is 48; I checked D8 by hand as 16 + 16 + 16.
- **FS indicators:** ±1, derived analytically.
- **Coset formula:** correct.
- **`quat_to_mat4`:** an orthogonal representation (M(i)M(j) = M(k), M(i)² = −I). `mat4_grad_to_quat` is its adjoint, and dividing the SU(2) gradient by 4 matches the Gram factor JᵀJ = 4I.

**A sharper statement the report should make.** D6 and D8 have no non-abelian SU(2) image at all. Every homomorphism from D6 or D8 into SU(2) has image of order at most 2, because the quotients D3, D4 and Z2×Z2 all contain more than one involution. So above-chance SU(2) accuracy on the dihedral groups (SU2_ch8 reaches 0.767 on D6) is necessarily non-homomorphic.

### Issues

- **Hall–Paige is cited wrongly.** Hall–Paige covers k = 1 (transversals). The odd-k infeasibility is the odd-plex generalization of the parity obstruction; Wanless's 2002 transversal-generalization paper is where I'd look. No MILP log for k = 3 or 5 is shown.
- **`verify_quotient_homomorphism` is defined but never called.** The coset formula is correct anyway.
- **The Latin-square asymmetry is built into the groups.** A 2×2 Latin subsquare (intercalate) is always {a, ax} × {c, xc} for some involution x, so their number is I·(N/2)², where I is the involution count. That gives Dic3 36 vs D6 252, and Q16 64 vs D8 576.
  - On the witnessed splits, the fraction of held-out cells forced by Latin constraints is 1.000 for both dicyclic groups but 0.914 for D6 and 0.983 for D8. This uses naked singles only, so it is a lower bound.
  - The asymmetry can't explain SU2_ch4's D6 score of 0.297 against a Latin baseline of 0.914, and it runs against the SO4 side of the effect.
  - It is still a structural difference that varies with Frobenius–Schur type. Disclose it.
- **Witnessed splits are nearly Latin-determined for every group.** Evidence of generalization beyond Latin completion comes only from 1-orient. SU2_ch4 on Q16 scores 0.632 against a uniform-candidate baseline of 0.381, and SO4_ch4 on D6 scores 0.575 against 0.391. SU2_ch4 on Dic3 scores 0.445 against 0.380, which is marginal.
- **No leak found.** Rewards come only from the oracle. Splits are precomputed once and shared by all arms. Dev and fresh seeds are disjoint. The mid-training predict call consumes no random numbers.
- **The random tables are not Latin squares.** They test pipeline hygiene, not group structure versus Latin structure.

## 3. Capacity, width, dev tuning and EP

### The capacity paragraph is wrong in three places

1. **The bottleneck exists at order 12 too.** D_T2 = 8 is also below 12, and there SO4_ch2 still trains to 0.824 on D6.
2. **Eight dimensions are not a hard limit.** An 8-dim subspace can host 16 argmax regions.
3. **Width is not the cause on Q16.** SO4_ch4 still underfits Q16 at D_T2 = 16 (train 0.711 vs 0.919 on D8).

"Cleanly eliminate width confounds" should read "bracket". The width-matched pair still differs in Lie degrees of freedom (12 vs 24), torus rank (4 vs 8) and parameter count (800 vs 944). The rank-8 pair differs in width (32 vs 16) and parameters (1600 vs 944).

Credit where due: the crossover's sign survives all three pairings. In none of them does SU2 have fewer hidden dimensions, while in one SO4 has more parameters.

### Where the effect comes from

- **FS2 is mostly one arm.** 89% of the contrast is the Q16 arm difference (+0.807). The D8 arm difference is −0.099 with p = 0.06. The SO4_ch2 comparator is close to non-functional at N = 16: training accuracy is 0.39 on Q16 and 0.46 on D8, and dev held-out was already 0.194 when the lock was written. The width-matched pair should have been primary.
- **Rank-8 at order 12 is the weakest replication.** It is +0.43 with signs 11/4 and p = 0.008. The D6 arm difference is not significant, and the Dic3 arm difference is 7/2/6, with 6 ties near ceiling. The generator prints "strongly confirm" for it unconditionally.
- **The crossover appears in training accuracy, not just held-out accuracy:**

| Arm | Dic3 | D6 | Q16 | D8 |
|---|---:|---:|---:|---:|
| SU2_ch4 train accuracy | 0.974 | 0.773 | 0.962 | 0.495 |
| SO4_ch2 train accuracy | 0.653 | 0.824 | 0.390 | 0.459 |

  So this is an effect on what each arm can fit and complete, not on generalization alone. Report training-accuracy and generalization-gap crossovers; the data already exists.
- **SO4 contributes as much as SU2.** SO4 prefers the dihedral group in every pairing: SO4_ch4 scores 0.731 on Dic3 vs 0.947 on D6, and 0.503 on Q16 vs 0.875 on D8. The hypothesis as stated only predicts the SU2 side. Here is a candidate account for the SO4 side:
  - Q16's abelianization is Z2×Z2, so z lies in the commutator subgroup.
  - Every irrep of Q16 in which z acts as −1 is quaternionic.
  - So any faithful SO(4) channel for Q16 must be conjugate into SU(2)_L or SU(2)_R, which is a thin target.
  - Dic3 has an alternative faithful real 4-dim representation (its Z4 character plus the 2-dim D3 irrep), and the dihedral groups have many.
  - This predicts SO4 does worst on Q16, then Dic3, which is what the data shows (0.503 < 0.731).
  - It can be tested with an isoclinic (left/right) decomposition of the learned SO(4) operators.

### Dev sweep

- **The selection rule is symmetric**, which is good.
- **Four of five order-16 arms were selected at a grid edge.** SU2_ch4 and SO4_ch2 took config 5, the extreme corner. SU2_ch8 and SO4_ch4 took config 4, at maximum lr_W. U1 took config 0, at minimum lr_op.
- **The gradient-fidelity gate ran only on the FS = −1 model.**
- **The top two configs were picked on just 2 seeds.**
- **How sweeps and neg_scale were chosen is undocumented.**
- **Dev already showed the full crossover.** SU2_ch4 scored 0.933 vs 0.279, and SO4_ch2 scored 0.475 vs 0.721. The fresh run is therefore a confirmatory replication of an effect visible in dev, not a blind prediction.

### EP gradients

- **The engine is internally consistent.** All forces derive from one energy, the nudge terms match `_loss_scalar`, and the W, U and M gradients are correct.
- **"50/50" means 50 rows exist; no pass threshold is coded.** The actual values are all cos ≥ 0.9992, with production-regime relative error ≤ 0.040. State a threshold explicitly.
- **Coverage is narrow.** Every check is at the end of training, on converged full-batch states, for seed 341 only.
- **Unconverged relaxations aren't broken down.**
  - Cap hits run 71–175 per arm, out of about 116k learning steps each (roughly 0.06–0.15%). They are not broken down by group.
  - Evaluation relaxations also failed to converge in places (SO4_ch2's maximum evaluation residual is 8e-5, above the 1e-6 tolerance), and that count is not reported.

## 4. Statistics, preregistration and claim scope

### Statistics and provenance

**The statistics are correct:**
- 2/32768 is the p-value floor at n = 15.
- The Holm-adjusted value is 2.44e-4, and leave-one-out gives 1.22e-4.
- The BH adjustment is exact.

BH's validity under these logically dependent contrasts is unproven, but the q-values are tiny enough that it doesn't matter.

**The lock is self-attested:**
- Hashes agree across `PREREG_LOCK.json`, `results_fs.json` and the report.
- Timestamps are in order, but the lock was written 8 seconds before the run, so lock and run were scripted together.
- There is no external anchor; it lives in a scratch directory.
- `generate_report.py`, which holds the verdict logic and all the narrative, is not locked.

Either cite a git commit of the lock that predates `results_fs.json`, or label it self-attested.

**"Zero hardcoded observed literals" is false.** These strings are static: "6.85/7.0", "6.97/7.0", "0/160", "identically across all 24 rows", "including all center x center cells", "15/15 unique masks", "k=3, 5 are provably infeasible", "strongly confirm … at BOTH", and the Section 1 group table. They would print unchanged if the data changed.

### FS4 does not test Frobenius–Schur type

FS4 is a contrast between arms within Q16, with no D8 control.
- SO4_ch2's z-anti commutation rate is 0.161 on Q16 and 0.169 on D8, so nothing about it is specific to Q16.
- The effect comes entirely from SU2_ch4 (0.019 on Q16 vs 0.086 on D8), which is just SU2's accuracy on Q16. A model that gets non-commuting pairs right necessarily has a commutation rate of zero on them.
- The implied Q16-vs-D8 crossover from pooled means is about (0.161 − 0.019) − (0.169 − 0.086) ≈ +0.06.

That crossover should be computed seed by seed from `raw_runs` and labelled post hoc. The evidence that is actually about Frobenius–Schur type is FS1–FS3. Order 12 rests on FS1 alone, plus secondary tests.

### Scope

- **What 15 seeds support.** Fifteen seeds support statements about these four groups.
- **What they don't.** A claim about group families rests on n = 2 pairs from a single family.
- **Frobenius–Schur sign is perfectly confounded** with:
  - embeddability in SU(2);
  - involution count;
  - intercalate count;
  - Sylow 2-subgroup type;
  - the Wedderburn type of the faithful block of the real group algebra (H vs M₂(ℝ)).

### Representation diagnostics: the report undersells its own data

Because K = R(h) ⊗ R(g)ᵀ is orthogonal, the normal equations are N²·I and the optimal twist has a closed form: G* = mean over (g,h) of R(h)ᵀ R(gh) R(g)ᵀ. The relative residual is then √(1 − ‖G*‖²/4). Random operators give about √(1 − 1/N²) ≈ 0.997, which is approximate and should be confirmed by simulation. An exact twisted anti-homomorphism gives 0.

**Observed residuals:**
- **Near the random null:** SU2 on the dihedral groups sits at 0.957–0.983. That is close to the null, exactly as "no non-abelian SU(2) image" predicts.
- **Best cells:** SO4_ch4 on D8 witnessed (0.370), SO4_ch2 on D6 (0.448) and SU2_ch4 on Q16 (0.460).

So the ordering supports a representational account, but no cell comes near an exact homomorphism.

**The mean center trace can't be interpreted as reported.**
- SU2_ch4 on Q16 gives −0.253, which is consistent with one faithful channel out of four, or with some mixture of channels.
- SU2_ch8 on Q16 gives +0.217 at 0.992 accuracy.

Report the per-channel values; `center_trace_min` and `opt_gauge_rel_anti_res_min` are already in `raw_runs`.

## 5. MUST-FIX list and promotable claim

Keep the preregistered verdict rule as written: the 4/4 criterion was met. Narrow the interpretation instead of the rule.

### A. Text and generator only (no rerun)

1. Retitle the verdict: "Preregistered criterion met (4/4 Holm). Dic_n-vs-D_2n crossover at orders 12 and 16." Drop "Frobenius–Schur hypothesis confirmed."
2. Relabel FS4 as not testing Frobenius–Schur type. Add, labelled post hoc, the seed-level FS4 crossover against D8 and SO4's commutation rates on Q16 and D8.
3. Compute the generator's static narrative from data or remove it, and drop the "zero hardcoded" claim.
4. Reframe C1 as an identity, with the derivation, scoped to inference time.
5. Relabel C4: four cells rather than a 2×2, beyond-asymptotic rather than O(β²), negligible rather than zero tolerance error. Disclose the ideal-regime error on the s333 batch and how the three batches were chosen.
6. Correct the capacity paragraph (8 < 12 at order 12 too; SO4_ch4 still underfits Q16; "bracket", not "eliminate").
7. Report the training-accuracy and generalization-gap crossovers, and show that both arms contribute to the crossover.
8. Add the homomorphism null and per-channel statistics, and state plainly that the operators are not exact homomorphisms.
9. Report cap hits and unconverged evaluation relaxations by arm × group × stratum.
10. Disclose that dev already showed the crossover, the grid-edge selections, how sweeps and neg_scale were chosen, and that the gradient gate ran only on the FS = −1 model.
11. Fix the Hall–Paige citation to the odd-plex result, and either log the MILP infeasibility runs or drop that claim.
12. Disclose the Latin-square and intercalate asymmetry.
13. State that the group-family claim rests on n = 2 pairs.
14. State the gradient-check threshold.
15. Replace "No AI, No Neural Networks" with an accurate description: an energy-based coupled-oscillator learner trained by equilibrium propagation from binary reward.

### B. Artifacts and provenance

1. Provide `d395_replay_lib.py`, or a diff against the d395 engine.
2. Include the full `results_fs.json`, with `raw_runs`, in the promoted bundle.
3. Anchor the lock with a git commit, or label it self-attested.

### C. Code and reruns: not needed for the narrowed claim, required for any mechanism claim

1. Save checkpoints and run per-cell readout projections of o onto c_y and c_{zy}.
2. Decompose the learned SO(4) operators into left and right isoclinic factors.
3. Use splits that never fully hold out an intercalate, or match Latin-forced fractions across groups.
4. Extend the SO4 hyperparameter grid at N = 16.
5. Add a random Latin-square control (non-group).
6. Test sensitivity to a skip-or-retry policy on cap hits.
7. Run a discriminating pair: the two extraspecial groups 2^{1+4}_+ and 2^{1+4}_− (order 32). They share the center Z2 and quotient Z2⁴, but their Frobenius–Schur signs differ (+1 vs −1). Their faithful Wedderburn blocks are M₄(ℝ) vs M₂(H), they have 19 vs 11 involutions, and neither embeds in SU(2). This separates Frobenius–Schur type from SU(2)-embeddability.
8. Add a third Dic/D pair, for example Dic5 vs D10 at order 20, for breadth within the family.

### Promotable claim

> In an energy-based coupled-oscillator learner trained by equilibrium propagation from binary reward on group Cayley tables, the transport family interacts with group type. On the dicyclic groups Dic₃ and Q₁₆, whose faithful 2-dim irrep is quaternionic (FS = −1) and which embed in SU(2), SU(2)-transport arms beat SO(4)-transport arms by more than on their dihedral partners D₆ and D₈ (FS = +1, no non-abelian SU(2) image), matched on order and central quotient. On 15 fresh seeds (preregistered), the witnessed-split accuracy crossover is +0.90 at order 12 and +0.91 at order 16, and the sign-given-coset crossover is +0.59 at order 16. Each is 15/15 seeds, exact p = 6.1e−5 (Holm 2.4e−4). The crossover replicates with width-matched arm pairs (+0.82 at order 12, +1.11 at order 16) and torus-rank-8 pairs (+0.43, +0.94). Random-table controls are at chance.

**Qualifications that must travel with the claim:**
1. The evidence is two pairs from one family. Frobenius–Schur sign is confounded with SU(2)-embeddability, involution and intercalate count, and Sylow 2-subgroup type.
2. The crossover shows up in fitting as well as completion, and both sides contribute. SO4 underfits Q16 even at width 16.
3. The operators are not exact homomorphisms. Residuals are 0.37–0.98 against a random null of about 0.997.
4. FS4 does not test Frobenius–Schur type.
5. Settings were frozen after dev had already shown the effect, and the rank-4 comparator underfits at N = 16.
6. Gradient fidelity was verified only at converged end-of-training states. About 0.1% of steps hit the cap, and those gradients can be badly wrong.
7. Witnessed splits are almost fully determined by Latin-square constraints. Generalization beyond that comes only from 1-orient.
8. Part 1 (C1, C2, C4) is exploratory and runs on d395's own seeds.