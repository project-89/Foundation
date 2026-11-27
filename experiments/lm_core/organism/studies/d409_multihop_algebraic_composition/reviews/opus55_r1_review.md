# Referee report: Wave 6 Track 6A (`d409_multihop_algebraic_composition`)

## Verdict: PASS-WITH-REPAIRS

I recomputed all four primary exact p-values by hand, along with the Holm step-down, the means, SDs, t95 intervals, medians and IQRs, and the m = 39 BH/BY ladder. Every value matches the report to the printed precision. I read the multi-hop, mid-chain scramble and planning-rollout indexing line by line and found no defect. I also found no leak of held-out data.

The problems are in how the results are described, plus one missing convergence check on a primary endpoint. The report says "4/4 hypotheses reject". That is true, but the accurate summary is narrower:

- **M2** is a genuine crossover: the two simple effects have opposite signs.
- **M1 and M4** are ordinal interactions. Their predicted simple effect on 2T goes the wrong way on raw accuracy.
- **M3** is a negative control that cannot fail by construction, and it was run on a single loop instance.

---

## (1) Group theory, splits, identity recovery

**Checks that pass**
- **2T:** z = −1 is index 12, and T[12,y] = y+12 mod 24. Generators 16 = −½(1,1,1,1) and 17 = −½(1,1,1,−1) both have real part −½, so both have order 3. By hand I get ab = j, so (ab)² = −1 = z.
- **S₄ → SO(3):** R = ¼ Σ sgn(p) V_{p(i)} V_iᵀ, and VᵀV = 4I, so R V_j = sgn(p) V_{p(j)}. The kernel is trivial because −V_j is not a vertex of this tetrahedron. Generator 3 is the 3-cycle (1 2 3) and generator 9 is the 4-cycle (0 1 2 3). V₄ = {7, 16, 23} is correct.
- **E±:**
  - Involution counts 19 and 11 match 2⁴ ± 2² − 1.
  - There are 17 conjugacy classes.
  - The Frobenius–Schur indicators are ±1, with a matching symmetric or skew invariant form.
  - det(A⊗B) = 1 for 2×2 factors, so E₊ ⊂ SO(4).
- **The † non-embeddings are correct.** One consequence matters for interpretation and the report does not state it:
  - S₄'s quotients are S₄, S₃, Z₂ and 1. SU(2) has a single involution, so it cannot contain S₃; only Z₂ embeds.
  - The best homomorphic image of 2T in SO(3)+1 is A₄.
  - So SU2 collapsing on S₄, and SO3pad1 being blind to the central sign on 2T, are theorems, not findings.
- **quasigroup_24:** it is a normalized loop, Albert's theorem is applied correctly, and the quadrangle-criterion code is correct.
- **MILP splits:** row, column, product-class, reverse-witness and centre×centre constraints are all enforced by `_require`, and the masks are archived, so the splits can be reproduced.

**Issues**
- **Q24 is a generic random loop, not a near-group.**
  - (1·1)·1 = 5 but 1·(1·1) = 17, so it is not even power-associative.
  - 4.85% of non-identity triples are associative, which is about 1/24, the random level.
- **The Q24 split lacks the reverse-witness constraint** that the group splits have. This is a design mismatch inside M3.
- **Identity recovery carries no information.** It cannot fail on any split: by the Latin property T[g,h] ≠ g whenever h ≠ e, and every column has N−k > 0 held-in pairs. "100% of splits" is therefore not evidence of anything. Also, e is handed to the chaining protocol by a symbolic analysis of the training labels; the dynamics never find it.

## (2) Physics and engine

**Checks that pass**
- **Gauge argument:** the 1-hop energy is invariant under the stated map, with P and Q restricted to each arm's normalizer. If M(g) = Pρ(g)ᵀQᵀ and U(g) = Qρ(g)ᵀu₀, then M(e)ᵀM(h)U(g) = U(gh) exactly.
- **Pullbacks match the forward maps:**
  - `mat4_grad_to_quat` matches the engine's `quat_to_mat4`, which equals S·L(q)·S with S = diag(1,1,−1,1). That conjugation makes SU2 commute with J⊕J.
  - `r8_grad_to_c4` is correct.
  - Gram factors 4/1/1/2 amount to Riemannian gradient descent in the Frobenius metric of the realized matrices.
- **Projections, retractions and initialization:** the Sp(2) projector is (I+φ)/2 for an isometric involution φ, and it commutes with Rᴴ and with taking the skew part. Polar retractions are correct, and all initializations are Haar.
- **EP gradient and gradchecks:**
  - The EP gradient's sign and batch normalization are correct.
  - The directional checks correctly use the tangent gradient before Gram scaling.
  - 38 = 8 init + 18 (order 24) + 12 (order 32).
  - Running the gradcheck mid-training restores parameters by copy and does not consume the system's random generator, so seed 501's trajectory is unaffected.
- **Indexing:**
  - After the silent loop the state encodes g₁⋯g_{L−1}.
  - The mid-chain state is saved and resumed correctly for L = 4, 6, 8.
  - In planning, bit (k−1) is the k-th letter, which matches the least-significant-bit-first order in the tasks file.
  - Ground truth is x·w, and the queries satisfy d(x, x·r) = d(e, r).
  - The chance formulas are correct.

**Issues**
- **P1 – The silent hop is exactly linear algebra.**
  - With o ≡ 0, setting f_b = 0 gives b ∝ Ma, and setting f_a = 0 then gives a ∝ u. So the normalized b is exactly M·u; the engine's self-test already checks this to 1e-5.
  - Silent chaining is therefore normalize(∏ₖ M(e)ᵀM(gₖ) u). Physical relaxation contributes nothing until the final readout hop.
- **P2 – Nothing here oscillates.**
  - μ = −0.35 and g = −1 give V = 0.175|x|² + 0.25|x|⁴, a convex single well. There is no frequency term and no limit cycle.
  - The heavy-ball dt/momentum relaxation is a numerical integrator, not physical dynamics.
  - If "oscillator" means rotating-frame quadratures below threshold, then only SU2 and Sp2 have complex-linear (phase-covariant) couplings. SO4 and SO3pad1 need phase-sensitive couplings, so the arms differ in how they could be built physically.
- **P3 – Convergence of M4 is never checked (blocking).**
  - `max_plan_res` is computed but never added to `eval_res_max` and never checked in `verify_provenance`.
  - The raw-no-gauge, o-live and discrete diagnostics are not tracked either.
  - So the claims "max eval residual 5.00e-07" and "0 caps" do not cover the M4 primary.
- **P4 – Both mid-chain controls are degenerate.**
  - The scramble floor is about 1/N by construction, because the carried state is the only path from prefix to answer. "Drop" therefore just restates "intact > chance".
  - A zeroed state stays exactly zero, so o = 0. All codes have equal norm, so argmin returns a constant symbol. The 0.042 and 0.031 values are just the frequency of that symbol among targets.
- **P5 – SO3pad1 has a pass-through coordinate.** diag(R,1) and M(e)ᵀ = diag(R_eᵀ,1) carry u[c,3] = U(g₁)[c,3] unchanged through the whole chain. The final hop therefore sees first-letter information that is out of date, unless that coordinate learned to be constant. This should be checked or disclosed.
- **P6 – Plans are chosen outside the physical system.** Selection is an argmin, done by the harness, over 62 exhaustively enumerated rollouts. The physical system only serves as the forward model.

## (3) Hand recomputation

| | Signs | W⁻ | Count/2¹⁵ | p | Holm | Mean | SD | t95 | Median [IQR] |
|---|---|---|---|---|---|---|---|---|---|
| M1 | 14/1/0 | 1 (seed 502 is |d|-rank 1) | 4 | 1.2207e-4 | 2.4414e-4 | 0.55913 | 0.27467 | [0.4070, 0.7112] | 0.5445 [0.37625, 0.803] |
| M2 | 15/0/0 | 0 | 2 | 6.1035e-5 | 2.4414e-4 | 1.09760 | 0.19334 | [0.9905, 1.2047] | 1.0185 [0.9435, 1.2115] |
| M3 | 15/0/0 | 0 | 2 | 6.1035e-5 | 2.4414e-4 | 0.80528 | 0.12049 | [0.7386, 0.8720] | 0.843 [0.68813, 0.91125] |
| M4 | 15/0/0 | 0 | 2 | 6.1035e-5 | 2.4414e-4 | 0.62521 | 0.31654 | [0.4499, 0.8005] | 0.6974 [0.44921, 0.82270] |

- **Primary tests:**
  - All |d| values are distinct, so there are no ties and the tie-permutation p equals SciPy's exact Wilcoxon.
  - Holm order is M2, M3, M4 (tied), then M1. Multiplying by 4, 3, 2, 1 and taking the running maximum gives 2.4414e-4 for all four.
  - Leave-one-out for M1: dropping a positive seed gives 4/16384 = 2.44e-4.
  - Sign test for M1: 32/32768 = 9.77e-4.
  - t statistics are 7.88, 21.99, 25.89 and 7.65, consistent with the printed paired-t p-values.
- **Cell means reproduce the primaries:**
  - M1 = (0.41273 − 0.52347) − (0.06967 − 0.73953).
  - M2 = (0.97810 − 0.49607) − (0.10450 − 0.72007).
  - M3 = ½(0.85817 + 0.85500) − 0.05130.
  - M4 follows from the §4 table.
- **Secondary BH/BY (m = 39):**
  - 26 tests sit at p = 6.10e-5, giving q_BH = 6.10e-5 · 39/26 = 9.155e-5.
  - Ranks 32 through 36 give 1.4877e-4, 2.164e-4, 3.851e-3, 0.06862 and 0.10249, all matching.
  - q_BY = q_BH · H₃₉, with H₃₉ ≈ 4.2535.
- **p-values sit at the floor.** All primary p are at the exact test's floor (2/2¹⁵; Holm floor 2.44e-4), so they only say "the signs agree". The effect sizes and CIs are the real evidence.
- **M1 and M4 are not independent.** They use the same trained systems. My hand Pearson r between the per-seed M1 and M4 contrasts is about 0.8; seed 502 is weak in both (−0.059 and +0.027). Holm stays valid, but M4 does not independently corroborate M1.
- **Not recomputed:** bootstrap CIs (they need resampling) and per-seed secondaries (the vectors were not pasted).

## (4) Claim hygiene

**4a. M1 and M4 are not crossovers.**

| SU2 − SO3pad1 | 2T | S₄ | Interaction |
|---|---|---|---|
| Multi-hop silent (M1) | **−0.111** (signs 5/10; t95 [−0.209, −0.012]; p = 0.062) | −0.670 | ordinal |
| Depth-agnostic plan (M4) | **−0.103** (4/11; p = 0.095) | −0.728 | ordinal |
| Fixed-depth plan | 0.540 − 0.907 = **−0.367** | 0.228 − 0.864 = −0.636 | ordinal |
| *(Sp2 − SO4), M2* | *E₋: +0.482* | *E₊: −0.616* | **disordinal ✓** |

- SO3pad1 is at least as accurate as SU2 on both groups. The positive interaction comes entirely from the S₄ side, and that side is forced by the theorem in (1).
- **The covering signature appears only in central-sign resolution.** sgc is +0.411 (SU2 0.976 vs SO3pad1 0.565) and z-partner rate is −0.400. SU2 pays for it with coset accuracy 0.418 vs 0.929.
- **The reversal only happens with continuous chaining:**
  - At L = 2 (1-hop), SU2 is better: 0.871 vs 0.747.
  - With discrete decode-and-re-encode chaining, SU2 is also better: 0.810 vs 0.685.
  - With continuous chaining, it flips already at L = 3: 0.569 vs 0.641.
  - A plausible mechanism: SU2 keeps 0.93 of 4 channels homomorphic, versus 2.00 of 4 for SO3pad1, and the non-homomorphic channels carry noise forward through the chain.
- **sgc compares different subsets.** It conditions on about 42% of words for SU2 versus 93% for SO3pad1. Report it as part of the decomposition acc = coset × sgc.

**4b. The gauge-return disclosure** (scope note 1 plus the raw-no-gauge control) is present and good. It is missing four things:
- the silent hop is exactly linear (P1);
- e is supplied symbolically;
- the per-hop normalization and M(e)ᵀ are inserted by the protocol;
- raw-no-gauge shows the learned gauge is nontrivial (P ≠ Q). It does not "test the gauge-invariance theorem", as the engine docstring claims.

**4c. The M3 / quasigroup_24 caveats are absent from REPORT.md.**
- **One instance:** a single loop (seed 20261127) is reused for all 15 seeds. The n = 15 inference generalizes over splits and initializations, not over non-group loops.
- **Guaranteed by construction:** a chain of matrix products is associative, so it can never represent left-associated products in a non-associative loop.
- **Confounded by 1-hop failure:** Q24 held-out accuracy is 0.042–0.053, which is chance, and even training fit is incomplete (0.74–0.90). M3 therefore measures whether a table can be represented by orthogonal transport at 1 hop, not whether associativity breaks composition.
- **Better controls exist:** a Moufang (Chein) loop M(A₄,2) or M(D₆,2) of order 24, which is diassociative so failures only show with three or more generators; or a group table with a few intercalates swapped, so that 1-hop stays learnable.

**4d. M4 framing.**
- "Internal counterfactual planning" is actually exhaustive enumeration with selection done by the harness (P6).
- It re-scores the same forward model as M1, and it uses one generator pair per group.
- The fixed-depth variant, which was not chosen as primary, reverses even more strongly on 2T.

**4e. Framing vocabulary.**
- REPORT.md contains no "AI" or "neural network" wording.
- It does still use ML vocabulary: zero-shot, planning, counterfactual, held-in/held-out, codebook, hyperparameter. The §3 header "Causal Mediation" overclaims (P4), and the "oscillator" label is questionable (P2).
- The internal tag "THOUGHT-3" appears in comments in `d409_engine.py` and `generate_report.py`.
- The report should say up front that the sign on each forced side is a theorem. The real empirical content is that local relaxation finds the faithful representation when one exists:
  - Sp2/E₋: held-out minus multi-hop is exactly 0 on 14/15 seeds, consistent with perfect accuracy at every L.
  - SU2/2T: a faithful lift appears on 14/15 seeds, with sgc 0.976.

## (5) Provenance

**Checks that pass**
- All 7 digests are identical across PREREG_LOCK, REPORT §10, the provenance log and audit_extract.
- Timestamps are ordered: lock 10:46:28Z, start 10:46:29Z, finish 11:58:02Z. The 4293 s runtime equals both the wall-clock difference and `total_elapsed_sec`.
- Dev and fresh seeds are disjoint. The frozen hyperparameters in the lock match §7.
- None of the five .py files contains a bare `assert`; the word appears only in docstrings. Thread-limiting environment variables are set before numpy is imported in every entry point.

**Gaps**
- **The `-O` determinism claim is unsupported.** The `generate_report.py` docstring claims a byte-identical `python3` vs `python3 -O` check ("MATCH=YES"). No code implements it, and the provenance log (written with optimize = 1) has no MATCH line. The fresh run itself only ran at optimize = 0.
- **The lock has no external timestamp.** It was written 1 s before the fresh run. The git status at session start showed this study directory as untracked (`?? ./`), so nothing independent shows the lock predates a first look at the fresh seeds.
- **Forking paths.** The locked `dev_sweep_d409.json` already contains multi-hop and planning diagnostics (depth-agnostic and fixed-depth) for the winning configs. The wording, predicted signs, and the choice of depth-agnostic planning as the primary endpoint were finalized after those were visible.
- **`generate_report.py` is unhashed and unlocked**, even though it computes the leave-one-out, sign-test and Pratt sensitivity analyses.
- **Gradcheck coverage deviation.** The prereg says init gradchecks run "across all arms", but SO4_ch4 has no init gradcheck at N = 32.
- **Hyperparameter selection confound.** Each arm's config was picked by 1-hop held-out accuracy averaged over a group pair that includes a group the arm cannot represent (SU2 with S₄, Sp2 with E₊). That may push toward memorizing settings, and could help explain the 2T reversal.

---

## Blocking repairs

- **B1.** Rename M1 and M4 to "ordinal covering interaction". Put the 2T simple effects into the executive summary (multi-hop −0.111, depth-agnostic plan −0.103, fixed-depth plan −0.367). State that the covering advantage appears only in sgc and z-partner rate, at a cost in coset accuracy, and only under continuous chaining. Name M2 as the only crossover.
- **B2.** Add the M3 caveats: one loop instance, cannot fail by construction, 1-hop accuracy at chance, generic random loop. Recast M3 as a negative control.
- **B3.** Read `max_plan_res` from `results_d409.json` for all 90 planning episodes and add it to `verify_provenance`. Until then, scope the convergence claims so they exclude M4 and the diagnostics.
- **B4.** Disclose four things:
  - the silent hop is exactly M(e)ᵀM(g)u;
  - e is supplied symbolically;
  - plans are selected by the harness, not the system;
  - M4 is not independent of M1 (r ≈ 0.8).

## Non-blocking repairs

- **N1.** Fix the terminology: use quartic-well amplitude units, or justify "oscillator" and add the note on complex-linearity across arms. Use physics wording for zero-shot, planning and codebook, and strip the "THOUGHT-3" tags.
- **N2.** Relabel the scramble and zero controls as state-specificity sanity checks. Add stronger ones: an oracle re-encode of U(prefix) at mid-chain, a coset-preserving scramble (which isolates the sign information), and noise-dose response.
- **N3.** Disclose the forking paths from the dev diagnostics, the 1 s lock with no external record, and the untracked directory. Commit the lock, results and logs now, with an attestation that no other fresh run of seeds 501–515 exists.
- **N4.** Back the `-O` MATCH claim with an actual comparison, or delete it. Hash `generate_report.py`. Note the missing SO4_ch4 init gradcheck at N = 32.
- **N5.** Report, for each group, the dev 1-hop held-out accuracy of each config. Disclose the hyperparameter-selection confound.
- **N6.** Stratify multi-hop accuracy by whether the constituent hops were held-in or held-out. Report sgc together with coset accuracy.
- **N7.** Check whether SO3pad1's 4th coordinate of U is constant (P5). Disclose the single planning generator pair per group.
- **N8.** Say that the p-values are at the floor and lead with effect sizes.
- **N9.** Minor fixes:
  - the "optimal" gauge in the homomorphism diagnostic is an averaged estimator, not the Procrustes optimum;
  - the 0.25 homomorphism threshold was not preregistered;
  - the "mid-rollout" planning scramble is really applied just before the final hop;
  - the AND logic in `is_group_isotopic` is redundant;
  - the Q24 split lacks the reverse-witness constraint.

**Suggested replacement summary:** "All four preregistered contrasts reject under Holm (p = 2.44e-4). M2 is a disordinal Frobenius–Schur crossover. M1 and M4 are ordinal: SO(3)+1 is at least as accurate as SU(2) on both groups. The positive interaction comes from SU(2) failing on S₄, which representation theory requires, while SU(2)'s advantage on 2T is limited to resolving the central sign. M3 is a negative control that cannot fail, run on one non-group loop."

**What I could not check without tools:** the SHA-256 values themselves, the bootstrap CIs, the per-seed secondaries, and the contents of `results_d409.json` (including `max_plan_res`) and `dev_sweep_d409.json`. The untracked `MultiHopCompositionObstruction.lean` was not pasted; if the paper cites it, it needs its own audit.