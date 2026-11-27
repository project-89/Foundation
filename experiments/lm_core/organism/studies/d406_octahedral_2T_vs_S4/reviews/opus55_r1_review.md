# Independent adversarial audit: `d406_octahedral_2T_vs_S4`

I checked everything below by hand against the pasted artifacts and ran no code. Where I say "recomputed", I re-derived the value myself from `audit_extract.json` or from the source.

## Bottom line

**Verdict: PASS-WITH-REPAIRS. A narrow Round 2 sign-off is needed.**

- **What holds:** the primary result is real and the arithmetic is correct. I found no code defect that changes OC1–OC4, no leakage path, and no error in the statistics.
- **What must change:** the report's claims go further than the design supports. One headline phrase contradicts the report's own qualifications. One diagnostic count that is guaranteed by construction is presented as an empirical finding. A mechanistic explanation is untested and partly contradicted by the per-seed data.
- **Scope of the repairs:** all of them are text edits in `generate_report.py`. Nothing needs to be re-run.

---

## 1. Group theory and algebra (`oct24_group_tasks.py`)

**Verified:**
- **Quaternion maps.** `_qmul` is the Hamilton product. `_quat_to_so3` is the standard double cover, with kernel ±1. `_quat_left_mat4` is exactly left multiplication `L(q)`; I checked it row by row.
- **2T table.** The 24 Hurwitz units are ±1, ±i, ±j, ±k and (±1±i±j±k)/2. Representatives 0–11 have their first nonzero coordinate positive, and index 12 is −1. That gives `z·y = (y+12) mod 24` and `coset = y mod 12`, which is correct.
- **S₄ representation.** The map `R(p): v_i ↦ sgn(p)·v_{p(i)}` is a homomorphism: `R(p)R(q)v_i = sgn(q)sgn(p)v_{pq(i)} = R(pq)v_i`. It is well defined because `Σv_i = 0` is preserved. Swapping two body diagonals is a reflection (for v₀↔v₁ it is the plane ⊥ (0,1,1), which fixes v₂ and v₃), so det = sgn³ = sgn and det R = +1. This is the faithful rotation representation O ≅ S₄.
- **Invariants.** Ordered non-commuting pairs equal 576 − |G|·k(G): 576 − 24·7 = 408 for 2T and 576 − 24·5 = 456 for S₄. Element orders and class counts match.
- **Intercalates.** A 2×2 subsquare forces `a⁻¹b = x` with `x² = e`. Counting ordered (a, x, c) and dividing by 4 gives #involutions·(n/2)². That is 144 for 2T and 1296 for S₄, matching the asserted formula.
- **z-anticommuting pairs (24 ordered).** If `gh = −hg` then h is conjugate to −h, so Re(h) = 0. Only ±i, ±j, ±k qualify, giving 6·4 = 24.
- **No faithful 2T → SO(3).** If φ(z) ≠ I, the image lies in the finite part of C(φ(z)) ≅ O(2), which has derived length ≤ 2. Since z ∈ 2T″ = {±1}, φ(z) = I. The docstring proof is valid, if terse. Also, {±1} is the unique minimal normal subgroup of SL(2,3).
- **No non-abelian S₄ → SU(2).** Both the V₄ argument and the simpler one (transpositions are involutions, so they map to ±I and generate an abelian image) are correct. A₄ → SU(2) is abelian too, so the "SU(2) cannot use A₄" remark is algebraically right.
- **Splits.** k=9 gives 216/360 and k=12 gives 288/288. NC cells held out in one orientation: 136 + 80 commuting (2T) and 152 + 64 (S₄) in the witnessed split; 204 + 84 and 228 + 60 in the 1-orient split. The held-out NC fraction is 2/3 for both groups, a nice match. The MILP never holds out both orientations of an NC pair. The 1-orient split uses `pair_lo = 1`, so exactly one orientation of every NC pair is held out, and no NC pair is witnessed in both orientations in training.

**Findings:**
- [Minor] **Hard-coded algebra outputs.** `irrep_degrees` and the `faithful_embeddings` flags are literal strings and dicts. Both are correct, but they are not programmatically verified. The SU(2)/SO(4) embeddings are verified by construction. The "no" entries rest on the proofs above and should be labelled "by theorem".
- [Minor] **The Latin baseline is weak.** It uses naked singles only, no hidden singles and no completion count. It is a weak lower bound on what Latin-constraint reasoning alone can achieve, not a chance level (see §5).
- [Minor] **Masks are not uniform samples.** A random-objective MILP with `mip_rel_gap = 0.80` returns solver-extreme feasible points, not uniform draws from the balanced design. That does not matter for paired comparisons, but it should be noted.

## 2. Manifolds, Lie-algebra matching and EP physics (`ep_oct24_engine.py`)

**Verified:**
- **Engine quaternion embedding.** `quat_to_mat4` in the engine is not `_quat_left_mat4`. It equals `S·L(q)·S` with `S = diag(1,1,−1,1)`. That is still a faithful SU(2) → SO(4) homomorphism, so nothing breaks, but add a comment or test.
- **Gradient chain rules.** `mat4_grad_to_quat` and `mat2_grad_to_u1` both match the chain rule entry by entry.
- **Energy.** I reconstructed it as `E = Σ V(x) − K₁u·a − K₂ bᵀMa − oᵀWb`, with `V(x) = 0.175|x|² + 0.25|x|⁴` per block. That is convex and confining, so E is bounded below. The kernel forces are −∇E with symmetric couplings. The `±β(o−c)` nudge is correct for symmetric EP.
- **EP gradients.** `gW = −(opᵀbp − omᵀbm)/(2βB)`, `gU = −K₁(a₊ − a₋)/2β` and `gM = −K₂(b aᵀ)₊₋/2β` all have the right sign and the right 1/B scaling against `_loss_scalar = ½·mean‖o − c‖²`.
- **Tangent projections.** `0.5(G − R Gᵀ R) = R·skew(Rᵀ G)` is the exact orthogonal projection onto T_R SO(d), and the sphere projection is correct.
- **Metric normalization.** `gram_R` = 4 (SU2) and 2 (U1) are exactly ‖dM‖²_F / ‖dq‖² for the materialized matrices, so all arms step in the Frobenius metric.
- **Finite-difference orientation.** `retract(X, −εD)` moves along +D, so `(lp − lm)/2ε` is the directional derivative along D.
- **Parameter counts.** 960, 768, 1248 and 768 all recompute.
- **Gradcheck table.** 23/24 rows pass. The failing row is U1 `adapted_2T_wit_s381` `finite_beta_prod`: U_tan cos 0.999822 and rel 0.01892 exceed both thresholds, while W and R stay inside the 0.015 relative bound. The paired ideal row passes (worst block rel 0.00038). The 18 non-abelian rows have minimum cos 0.999995 and maximum rel 0.00331.

**Findings:**
- [Minor] **"0/300 unconverged eval" says nothing on its own.** The kernel stops at the first step with residual below tolerance. With 0 cap hits, every residual is below 5e-7 by construction, which is why every maximum sits at 4.9999e-7. The informative number is cap hits = 0; say so.
- [Minor] **The U1 gradcheck explanation is a guess.** "Confirming exact EP gradients with modest curvature" is too strong. A more specific candidate mechanism: relaxation tolerance gives a state error of about tol/λ_min, which the 1/(2β) = 125 factor amplifies. That is large when the frustrated control has soft modes. It is testable by re-running that one checkpoint with a tighter `prod_tol`.
- [Minor] **No preregistered rule for gradcheck failures.** The lock does not say what a fresh-run gradcheck failure means. Disclose the handling as post hoc.
- [Minor] **Limited gradcheck coverage.** The adapted check covers one seed (381), witnessed only, with no 1-orient and no random_24 checkpoints. That matches the lock, but state it.

## 3. Homomorphism and lift diagnostics

**What is sound:**
- **2T.** Z is the unique minimal normal subgroup, so φ(z) ≠ I if and only if φ is faithful. At an exact homomorphism, the only faithful 4-dim real representations send z to −I. (A z ↦ diag(−1,−1,1,1) image would need a 2-dim real faithful piece, which the O(2) argument excludes.) So the z_trace threshold of ±0.5 separates exact solutions cleanly. The A₄ criterion (z_trace > 0.5 and comm > 0.5) is sound because the only non-abelian quotient of A₄ is A₄ itself.
- **S₄.** V₄ is the unique minimal normal subgroup, and its non-identity elements are conjugate, so at exact homomorphisms min vs max over V₄ is immaterial.
- **Gauge fit.** The least-squares gauge G is unconstrained, but exact solutions force `G = R(e)⁻¹`, so this is a relaxation without a loophole.

**Loopholes and mischaracterizations:**
- [**Blocking**] **SO3 "0/15 faithful on 2T" is guaranteed by construction.** In SO(3), tr R ≥ −1, so `z_trace = tr/3 ≥ −1/3 > −0.5`. The faithful-lift indicator for SO3_ch4 on 2T is identically 0 no matter what the arm learns. The theorem guarantees it, but the promotable claim presents it next to empirical counts as evidence of a "geometric mechanism". The SO3 term of `faithful_hom_lift_OC1_SU2_vs_SO3_wit_crossover` is likewise structural. This must be disclosed.
- [Minor] **"Exact geometric mechanism" overstates the fits.** A relative residual of 0.25 is a loose approximate homomorphism. SU2's best-channel mean on 2T is 0.189, against 0.078 for SO3's quotient fits. Say "approximate". The threshold has not been calibrated against a null, such as Haar-random operators or trained-on-random_24 operators.
- [Minor] **Best-channel summaries can be dominated by near-trivial channels.** A constant-R channel fits an anti-homomorphism with zero residual and z_trace +1. For SO3 on 2T, seeds 386, 389 and 391 have best-channel `comm_norm` of 0.12, 0.11 and 0.10, while the any-channel non-abelian flag is still true. So §6B's "A₄ quotient hom (opt_res = 0.078, z_trace = +0.998)" mixes best-channel statistics, some of which come from near-abelian channels, with any-channel flags. Report the statistics of the qualifying channel itself.

## 4. Statistics and preregistration

**Independent recomputations (all match):**

| Item | My computation | Reported |
|---|---|---|
| OC1 mean | Σ seed diffs 11.15278 / 15 = 0.74352; CI half-width 2.14479 × 0.18816 / √15 = 0.1042 | +0.7435 [0.6393, 0.8477] |
| OC1 seeds 381 / 383 | 0.20370 + 0.50463 = 0.70833; 0.5 + 0.50926 = 1.00926 | ✓ |
| OC2 mean | 1 − mean(SO3 sgc) = 1 − 12.12248/15 = 0.19184 | +0.1918 |
| OC3 mean | 0.95185 − 0.38241 | +0.5694 |
| OC4, seed 381 | 0.92130 − 0.48611 = 0.43519 | ✓ |
| Primary p and Holm | all-positive signs give 2/2¹⁵; Holm 4p with running max = 2.441e-4 | ✓ |
| `arm_2T_wit` (12/3) | negative ranks {1, 2, 6}, W⁻ = 9; 33 subsets sum to ≤ 9, so p = 66/32768 = 0.0020142 | ✓ |
| BH, 25 tests | 14 tests tied at 6.1e-5 give q = 1.08991e-4; then 2.0345e-4, 2.6927e-4 (×2), 6.78e-4, 7.23e-4, 1.068e-3, 2.398e-3, 4.16e-3, 9.49e-3, 0.5225, 1 | all ✓ |
| SO3 2T witnessed, pooled | 2320 / 2909 correct; z-partner errors 589 = 2909 − 2320 | ✓ |
| Timestamps | 21:00:52 ≤ 21:00:56 ≤ 21:35:53; elapsed 2097 s | ✓ |
| Dev winners | rebuilt from the stage-1 tables, including the SU2 cfg 1 / cfg 5 tie broken on `mean_tr` and the SO4 cfg 2 / cfg 6 tie broken on `−cfg_idx`; 0/4 edges (only cfg 0 and cfg 7 are edges) | ✓ |

**The inference is robust.** With all 15 signs positive, the sign test, the exact Wilcoxon and the tie-corrected permutation test give the same p. All four primaries would survive Bonferroni at 10⁻³, and the worst leave-one-out p is 1.2e-4.

**Findings:**
- [Minor] **`is_full_crossover` uses an unadjusted p.** It gates on the raw p of `arm_2T_wit`, a secondary test. Use the BH q, which is 0.0024 and passes anyway.
- [Minor] **The Pratt column mixes methods.** It is exact for OC1, which has no ties, and normal-approximate for OC2–OC4, which have tied seed diffs (for example, 0.19907 appears twice in OC2). Label the column accordingly.
- [Minor] **t-CIs exceed the [0, 1] bound.** Example: SO4 2T fresh [0.989, 1.003]. Use a bounded interval or flag it.
- [Minor] **Mixed pooled and seed-mean sgc.** §5 reports SO3 sgc 0.798 pooled; the claim uses the 0.808 seed mean. In §6B, SU2's 0.993 is pooled (the seed mean is 0.988) while SO4's 0.810 is a seed mean. Pick one estimator per sentence.
- [Minor] **The secondary family is not independent.** The sign-error tests are linked exactly: `ho = coset − zpr`, so the arm_2T difference = −0.0077 + 0.1818 = 0.1741, and `sgc = 1 − zpr/coset`. Several secondaries therefore restate one finding. The gengap identities are already disclosed; extend that disclosure to these.
- [Minor] **Winner's curse.** All 8 fresh-minus-dev deltas are negative (−0.004 to −0.074). That is expected after selection on 2 seeds, the shrinkage is non-differential, and it should be mentioned.
- [Minor] **Provenance mechanics:**
  - `generate_report` compares only code hashes between the lock embedded in the results and the lock on disk. It should compare the full lock dict, including `locked_at_utc`.
  - Locked modules use bare `assert`: the algebra checks, the MILP split checks, and the runner's lock-start = lock-end and `exitcode` checks. All of these are stripped under `-O`.
  - The "algebra_reverify PASS" line is an unconditional string.
  - Record `sys.flags.optimize` in the results.
  - The `-O` determinism check covers only the report generator, not the experiment. A bit-for-bit replay of one cell from `mask_hex` would cover that.
- [Minor] **The lock cannot be externally verified.** It is self-attested and created 4 s before the run, and a commit-time anchor post-dates the results, so it cannot prove the lock came first. This is disclosed. For future runs, push the lock hash before running fresh seeds.

## 5. Claim hygiene and physics boundaries

- [**Blocking**] **"Differing ONLY by π₁(SO(3)) = Z₂"** (executive paragraph). This contradicts the report's own matching sentence and Qualification 1. As implemented, the arms also differ in representation (4-dim quaternionic vs 3-dim vector), state width (16 vs 12), U degrees of freedom (12 vs 8 per symbol) and parameters (960 vs 768).
  - "Topological double dissociation" should become something like "double dissociation aligned with the SU(2) → SO(3) covering obstructions". The operative facts are algebraic: the kernel ±1 and SU(2)'s unique involution.
  - "Ruling out a readout-capacity explanation" is valid only for the S₄ half. On 2T, SU2 has the capacity advantage. The interaction design and the sign-specific error pattern mitigate this, but they do not remove it.
- [**Blocking**] **The headline "true full double-dissociation crossover on element accuracy"** rests on a secondary test (`arm_2T_wit`, 12/15 seeds, BH q = 0.0024), cited with its raw p. Restate it as primary-backed (OC1 + OC3 + OC2), with the 2T element-accuracy half labelled secondary. Also state what is actually the strongest evidence: the 2T advantage is entirely sign errors. The coset accuracy difference is −0.008, CI [−0.095, 0.080]. SO3 learns A₄ as well as SU2 does and loses only the central sign, which is exactly the LT-116 prediction.
- [**Blocking**] **§6B "R(h) ∈ SO(3) cannot distinguish h from z·h; U(g) encodes the left factor's sign".**
  - R is a free per-symbol parameter; only channels that are exact homomorphisms are forced to give h and zh the same operator.
  - The sign of `g₁g₂` depends on both factors through the cocycle, so encoding the left sign alone cannot determine it.
  - The data contradict a general mechanism: witnessed seeds 383 and 391 have coset accuracy 1.0 but sgc 0.454 and 0.435, below 0.5, with train accuracy 0.74 and 0.55.
  - Mark this as speculative, or remove it.
- [**Blocking**] **Structural zeros presented as findings.** Covered in §3. The promotable claim's "0/15 faithful on 2T" and "confirm exact geometric mechanism" need an "impossible by construction (Tr/3 ≥ −1/3)" note and the word "approximate".
- [**Blocking**] **The 1-orient SU2 vs SO4 note** ("SU2 cannot cheat… maintains 14/15… sgc = 0.993!") is an untested post-hoc contrast. My recomputation:
  - Element accuracy SU2 − SO4 on 1-orient 2T: +0.047, signs 8/7, signed-rank W⁻ = 45, p ≈ 0.4. No effect.
  - sgc: 10 positive / 1 negative / 4 zero, exact p ≈ 0.007. Uncorrected and post hoc, but probably real.
  - The undisclosed, material caveat: the SO4 positive control's 1-orient z-partner rate (0.174) equals SO3's (0.179). Seed 386 has sgc 0.361 over 288 items, about 4.7σ below 0.5, which is systematic sign anti-generalization. So faithful embeddability does not guarantee sign generalization; whether the A₄-quotient solution is available appears to matter.
  - Label the note exploratory, drop "cheat", and add this caveat.
- [**Blocking**] **"Below the 0.174 Latin-uniform baseline!"**
  - The gap is −0.005 and was never tested.
  - The naked-singles Latin reference is not a chance floor. Chance is 1/24 = 0.042, and SU2 on S₄ remains above the abelian control (+0.090, q = 0.004).
  - "Collapses completely" should become "drops to roughly the Latin-propagation reference".
- [**Blocking, trivial fix**] **"Every table and statistic is generated programmatically" is literally false.** `generate_report.py` hard-codes, among others: "18/18", "0.999995", "0.00331", "0.00038", "288 vs 384", "0/15" (twice, in the promotable claim), "0.890", "0.169", "0.174", "sgc = 0.993", "ho = 0.996", "1 vs 9 / 144 vs 1296 / 204 vs 228", "disjoint from 326–375", and the Qualification-6 title. I checked every one of these I could and they are currently correct, but none is reconciled, and they would silently go stale. Compute them, or soften the claim.
- [Minor] **sgc is not a pure "spinor capability" metric.** It is conditional on coset correctness and subject to selection: U1, which cannot represent z ↦ −1 at all, scores sgc 0.958. OC2 is interpretable only because SU2 and SO3 have matched coset accuracy. Say so, and lead with the z-partner rate (0 / 18.2% / 0 / 2.3%) as the unconditional signature.
- [Minor] **OC4 is not capacity-matched.** SO4 has 1248 parameters and Lie dimension 24; U1 has 768 and 8. Present OC4 as a pipeline sanity check of positive vs negative control, not as a matched contrast.
- [Minor] **Wording:**
  - "Statistically indistinguishable (p = 1)": report the CI or run TOST.
  - "Testing LT-116": the result is a behavioral signature predicted by LT-116, not a test of the theorem.
  - "Commutation collapse" describes a 4.9% rate.
  - "Bosonic" and "3-diamond" are jargon.
  - LT-45 and LT-116 are cited without a definition.
  - "7 locked artifacts": only 5 are locked.
- [Minor] **random_24 only detects label leakage.** It cannot detect shortcuts that exploit Latin-square structure. The crossover largely cancels such shortcuts, but "group-structure learning" claims need a non-group Latin-square (quasigroup) control.

## 6. Verdict

**PASS-WITH-REPAIRS.**

**Blocking repairs** (all text, in `generate_report.py`; no re-run, no new seeds):
1. Remove "differing ONLY by π₁". Replace "topological" with obstruction-aligned wording, and scope the capacity argument to the S₄ half.
2. Restate the headline on primary-backed terms. Label the 2T element-accuracy half as a secondary test (BH q), and add the sign-only decomposition with coset difference −0.008, CI [−0.095, 0.080].
3. Correct or remove the §6B SO3 mechanism note, citing the seeds with sgc < 0.5.
4. Disclose that the SO3-on-2T faithful indicator is structurally zero, and change "exact" to "approximate (residual < 0.25)".
5. Label the 1-orient SU2 vs SO4 note as post-hoc exploratory and add the caveat that SO4 makes z-partner errors at SO3's rate.
6. Remove the "below Latin baseline" and "collapses completely" framing.
7. Compute and reconcile the hard-coded literals, or drop the "100% programmatic" claim.

**Minor polishes:** bounded CIs; one sgc estimator per sentence; label the Pratt column; BH q in `is_full_crossover`; explain what the cap-hit and residual metrics do and do not show; stop treating the U1 gradcheck as confirmation and disclose its handling as post hoc; full-dict lock comparison; record `-O` and replace bare asserts with explicit raises; "theorem" labels on the embedding flags; the dependence note; the winner's-curse note; terminology.

**Recommended follow-ups** (not required for this promotion):
- A width-matched SO(3) arm, `diag(R, 1)` with d_ch = 4, giving D = 16 and W = 384. It removes the 2T capacity confound exactly.
- A non-group Latin-square control of order 24.
- A plateau check using the `ho_acc_mid` values already in `results_oct24.json`.
- A tighter-`prod_tol` re-check of the U1 checkpoint.
- A null calibration of the 0.25 residual threshold.
- An external timestamp for the lock before future fresh runs.

**Round 2: required, but narrow.** Review the diff of the regenerated `REPORT.md` plus a fresh `provenance_check.log` against the seven blocking items. None of the blocking items touches the OC1–OC4 numbers, which I recomputed and confirm.