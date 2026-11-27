# Independent adversarial audit: `d408_journal_controls` (J1–J4, fresh seeds 401–415)

**Scope.** As you asked, I invoked no tools. I checked everything below by hand against the pasted artifacts. `results_jcontrols.json` and `dev_sweep_jcontrols.json` were not pasted. Claims about individual raw runs are therefore verified only as far as `audit_extract.json` and the code allow. Those include per-episode residuals, the seed-401 FF stationary state, and the dev stage-1 tables. Some statistics below are ones I computed myself that your pipeline does not produce. They are marked **(auditor recomputation)** and should be confirmed in code before anyone cites them.

## Verdict: **PASS-WITH-REPAIRS**. A narrow Round 2 sign-off is required.

All four primary results stand. The repairs are about interpretation: claim text, plus a few post-hoc computations from data you already have. No new confirmatory cohort is needed.

Round 2 is needed because the mechanism section (§2B) misreads its own involution diagnostic. It also presents unregistered verbal conclusions as findings. Those conclusions are hardcoded strings in `generate_report.py`: they would print whatever the data said.

---

## 1. Group theory, quasigroup construction, and splits (`jcontrols_tasks.py`)

### Verified

- **D₄ and Q₈ tables.** Both encode `b^f a^k` with the correct relations: `a^k b = b a^{-k}`, plus `j² = i²` adding 2 in Q₈. The 2×2 representations are consistent with those relations.
- **Central products.** The coset representatives `{e, a, b, ba}` are correct. The identification `(x, y) ~ (zx, zy)` is correct, the 64-entry pair map is right, and `z = 16` acts by XOR.
- **Element orders, centers and FS indicators.**
  - E₊ has 19 involutions and 12 elements of order 4. E₋ has 11 and 20. These follow from #{x² = 1} = 2·#{q = 0} = 2(8 ± 2).
  - The center and commutator subgroup are both {0, 16}.
  - Σ_g |C(g)| = 32·17 = 544 commuting ordered pairs.
  - FS indicator is +1 for E₊ and −1 for E₋.
- **Irrep spectrum 1¹⁶ + 4¹.** |G/G′| = 16 gives 16 linear characters. There are 17 classes, so the one remaining irrep has dimension 4 (16 + d² = 32).
  - So every representation into U(2) splits into two linear characters, has abelian image, and has z in its kernel.
  - The non-embeddability claim is **correct** for SU(2)⁴ and U(2)⁴: a map into a product is a tuple of such maps.
  - SO(4)⁴ embeds E₊ (det of a Kronecker product of 2×2 orthogonals is 1) but not E₋, which has no real form.
- **Pair-type strata.** A non-commuting pair generates an order-8 subgroup. It is Q₈ exactly when g² = h² = z; otherwise it is D₄. The classification is exact.
- **2T and S₄.**
  - The Hurwitz units, the index-12 central element, and both homomorphism checks are correct.
  - Non-commuting ordered pairs: 408 for 2T (576 − 24·7) and 456 for S₄ (576 − 24·5).
  - The tetrahedral signed-vertex construction of S₄ ⊂ SO(3) is correct, and V₄ is the three double transpositions.
- **Jacobson–Matthews chain.** Both the proper and improper ±1 moves match the standard chain. The loop exits only in a proper state. Normalization yields a two-sided identity at 0.
- **Quadrangle scan.** The logic is correct and covers 23·23·22·22 = 256,036 quadrangles.
  - Intercalates: 118 is plausible (about n²/4 = 144 for a random Latin square).
  - The docstring values for E₊/E₋ (4864/2816) are also correct: #involutions × N²/4 = 19·256 and 11·256.
- **MILP splits.** Row, column and symbol balance; at most one orientation of each non-commuting pair held out; the exact held-out non-commuting counts; and the center×center count are all `_require`d.

### Issues

- **T1. Redundant non-group certificate; attribution.** By Albert's theorem, a loop isotopic to a group is isomorphic to it. The non-associativity witness alone therefore proves non-isotopy; the quadrangle scan is a redundant direct certificate. The quadrangle criterion is usually credited to Brandt (and Frolov), not "Brandt/Albert". Minor.
- **T2. Code hygiene in locked files.**
  - `make_quasigroup24_table` contains a long working-out comment ("Wait:", "No, need…", "Better yet").
  - `make_s4_table` computes `v4_nonid` twice; the first criterion is meaningless and discarded.
  - `is_group_isotopic: False` is hardcoded (though backed by `_require(quad_failed > 0)`).
  - **Do not edit the locked files.** Publish any cleanup as a separate, diffed post-hoc release. Minor.

---

## 2. Engine (`jcontrols_engine.py`)

### Verified

- **Exact nesting.** `quat_to_mat4(q)` equals `c2_to_r4_mat([[q0+iq1, q2+iq3], [−q2+iq3, q0−iq1]])` entry by entry; I checked all 16 entries. So SU(2) ⊂ U(2) ⊂ SO(4) holds as sets of real 4×4 matrices.
- **Pullbacks.** `mat4_grad_to_quat` (all four sign patterns checked), `r4_grad_to_c2` (gradient ∂a + i∂b under the inner product Re tr(AᴴB)), and `G[:3, :3]` for SO3pad1 are all correct.
- **Metric normalization.** `gram_R` = 4 / 2 / 1 / 1 makes every arm's Riemannian step equal to the ambient Frobenius step on ℝ^{4×4}, because ‖dM‖²_F equals 4‖dq‖², 2‖dZ‖², or ‖dR‖². Learning rates are therefore comparable in the ambient metric. This is good design.
- **Tangent projections and retractions.** S³, U(2) (`R·skewH(RᴴG)`), SO(n) (½(G − RGᵀR)), polar retraction with determinant fix, and Haar initializations are all correct.
- **EP gradient.** The energy is concave with μ, g < 0 and symmetric couplings (`ow = o@W`, `bw = b@Wᵀ`), and the relaxation ascends it. With F(θ, β) = maxₓ[Φ − βC], we have ∂C/∂θ = −∂_β ∂_θΦ(x*_β). That gives exactly `gW = −(o₊b₊ᵀ − o₋b₋ᵀ)/2βB`, `gu = −K₁(a₊ − a₋)/2β`, and `gM = −K₂(b₊a₊ᵀ − b₋a₋ᵀ)/2β`. The FD reference uses the 1e-12-tolerance relaxation, which is the right reference.
- **FF gradients.** `gW = errᵀb`, `gu = Mᵀ(Wᵀerr)`, `gM = (Wᵀerr)uᵀ` are correct.
- **Kernel convergence logic.** Frozen samples keep their residual, and the returned residual is below tolerance exactly when all samples converged. "0 cap hits" and "0/225 unconverged" are meaningful; residual maxima just under 5e-7 are expected because relaxation stops at tolerance.
- **Homomorphism gauge.** `R_hat = R₀ᵀR_g` is the right gauge for the anti-homomorphism structure. The anti-homomorphism convention matches the forward map `b = M(h) u(g)`, which must encode gh.
- **Structural zero.** Tr(diag(R, 1))/4 = (2 + 2cos θ)/4 ∈ [0, 1], so the 2T faithful-lift indicator is structurally zero for SO3pad1. ✓

### Issues

- **E1. "Exact width match" (J2/J4) is literal, not effective.**
  - `diag(R, 1)` leaves the 4th coordinate of each channel independent of h: `b_c[3] = u_c(g)[3]`. The h-modulated width is 12 for SO3pad1 versus 16 for SU2.
  - This is unavoidable, because every faithful 4-dimensional real representation of SO(3) is 3 ⊕ 1.
  - It is not a plausible confound, since SO3pad1 dominates S₄. Still, rephrase as "matched state width and parameter count; SO(3) transports 3 of 4 coordinates per channel".
- **E2. FF is an architecture-plus-rule ablation, not a pure learning-rule ablation.** FF also removes the quartic self-interactions, the a/b split and the Wᵀo feedback. J4 shows the crossover lives in the bilinear group-transport architecture. The paper should not credit any J1–J3 effect to EP dynamics.
- **E3. The 47/48 gradcheck failure explanation is plausible but asserted.**
  - The account is: U and R carry no weight decay, so training stationarity forces exactly zero tangent gradients, while W stays balanced against `wd_W`. A central difference of about 1e-10·L then gives cos ≈ 0 and rel_err = 1.
  - Nothing logged demonstrates this. Log |analytic| and |FD| per direction.
  - Use a mixed tolerance: pass if both are below about 1e-9·L, or the relative criteria hold.
  - Add a non-stationary checkpoint for that cell, for example sweep 50, or seed 402.
- **E4. The structural-impossibility marking (†) is incomplete, and the thresholds admit a false positive.**
  - E/Z ≅ (Z₂)⁴ is abelian, so a non-abelian quotient homomorphism of E± is impossible. Yet SO4 on E₊ (EP) reports 1/15.
  - That is a threshold false positive (`opt_res < 0.25`, `comm > 0.5`) and shows the diagnostic is loose.
  - Faithful lifts for SU2 and U2 on E±, SO4 on E₋, and SU2 on S₄ are also structurally impossible as exact homomorphisms. Mark them all.
- **E5. SU2's E₋ success is not homomorphic.** SU2's best-channel `opt_res` on E± is 0.85–0.91: no channel is near any homomorphism. Parameter-space homomorphism diagnostics therefore cannot explain the E₋ win; the mechanism has to be read in function space (see X3).

---

## 3. Statistics: independent recomputation

| Item | Check | Result |
|---|---|---|
| J1 exact tie-permutation p | Negative ranks 1 and 11, so W⁻ = 12. Subsets of {1..15} summing to ≤ 12: 70. 2·70/2¹⁵ | 140/32768 ✓ |
| J2–J4 | W⁻ = 0, so 2/32768. Holm: 4·6.1e-5 = 2.44e-4; J1 is the last step (×1) | ✓ |
| J1 worst leave-one-out p | Dropping any seed of rank 12–15 (401, 402, 408, 411) leaves W⁻ = 12 at n = 14: 140/16384 | 0.008545 ✓ |
| J1 sign test / t-test | 242/32768 = 0.00739; t = 3.78, df 14, p ≈ 0.0020; t95 = ±2.145·0.1012 | ✓ |
| Seed differences | J1 seeds 401/410/414, J2 seed 409 and mean, J3 seeds 401/414, J4 seeds 412/414 | ✓ |
| M7 / within-arm / FF ordering | Rebuilt from cell means (0.3457, −0.0370, −0.2109; +0.327/+0.309/+0.355; +0.237/−0.006/−0.265) | ✓ |
| Holm and BH code | Step-down with running max; step-up with running min | ✓ |

Seed-level unit of analysis, paired splits and codebooks across arms, two-sided tests, and no pseudo-replication: ✓.

### Issues

- **S1. The within-group Q8 − D4 nulls are underpowered, and a null is not equivalence.**
  - About 16 Q8_nc cells are held out per E₊ seed (160 × 48/480). The within-E₊ contrast has SD 0.19.
  - What can legitimately be said: within-group effects of at least ~0.14 (E₊, t95 upper bound) or ~0.07 (E₋) are not supported, against a cross-group jump of about 0.33.
- **S2.** `J1s_EP_U2_vs_SO4` has q = 0.079 (not significant). Its t-CI includes 0 while its percentile bootstrap CI excludes 0. With n = 15 the percentile bootstrap is anti-conservative; say so.
- **S3.** J4's 2T leg (FF, SU2 − SO3pad1) is +0.148, 11/4, q = 0.059. J2's legs are both significant.
- **S4.** The EP − FF contrasts have CIs about ±0.16 to ±0.22. They show no detectable difference; they do not show equivalence.
- **S5.** Secondaries are algebraically dependent (some with mixed signs). BH is not guaranteed under arbitrary dependence, so add a Benjamini–Yekutieli sensitivity check. Minor.
- **S6.** None of the M7 verbal conclusions (H_loc refuted, no involution collapse, monotonic ordering) has a pre-registered decision rule. Label §2B as exploratory.

---

## 4. Mechanism and claim hygiene (main problems)

### 4.1 Nesting makes J1 an inductive-bias result, not a capacity result

Because SU(2) ⊂ U(2) ⊂ SO(4) as matrices, and U and W are shared, the SU2 arm's function class is a subset of the U2 arm's, which is a subset of SO4's. This holds for FF and for EP, since the energy depends on M only.

The core finding is therefore that a subgroup beats its own supergroup on E₋. That can only be an optimization or implicit-bias effect of restricting U(2) to the H-commutant subgroup. It is a stronger and cleaner statement than "matched non-embeddability", and the paper should say it explicitly.

**Simple effects** (EP, held-out accuracy; auditor recomputation):

| Contrast | Mean | Signs | Exact two-sided p |
|---|---:|---|---:|
| (SU2 − U2) on E₋ | +0.224 | 14/1 (seed 414 is rank 5) | 20/32768 ≈ 6.1e-4 |
| (SU2 − U2) on E₊ | −0.159 | 3/12 (W⁺ = 19) | 592/32768 ≈ 0.018 |

Both legs are individually significant, so J1 is a genuine crossover. Report these as post-hoc.

**Exact decomposition.** On E±, held-out accuracy = coset accuracy − z-partner rate (`ho = coset − zpr`), so J1 = J1_coset − J1_zpr.

- Seed-mean z-partner rates: SU2/E₋ 0.002, U2/E₋ 0.184, SU2/E₊ 0.105, U2/E₊ 0.096.
- The sign component is ≈ +0.19 and the coset component ≈ +0.19.
- On E₋, SU2's held-out sign-given-coset equals 1.000 in 14/15 EP seeds and 15/15 FF seeds. This is the most Dyson-relevant signature in the whole study, and the report does not interpret it.
- E₊/Z ≅ E₋/Z ≅ (Z₂)⁴, so even the coset half depends on the extension.

### 4.2 The involution-collapse diagnostic is misread

The report says SU2 "does NOT collapse non-central involutions… comparable to order-4 elements". Its own per-seed data say otherwise.

| SU2_ch4, EP | Mean dist (involutions) | Mean dist (order-4) | Seeds with inv < ord4 | Paired signed-rank (auditor) |
|---|---:|---:|---|---|
| E₊ | 0.842 | 0.938 | 13/15 | W⁺ = 20, p ≈ 0.022 |
| E₋ | 0.870 | 1.091 | 14/15 | W⁺ = 8, p ≈ 0.0015 |

**Haar reference (auditor derivation).** For R = L_q with q₀ = cos θ, min±‖R ∓ I‖_F/2 = 2·min(sin θ/2, cos θ/2). Under Haar measure, E = (8/π)∫₀^{π/2} sin(θ/2)·sin²θ dθ ≈ **1.036**. The maximum is √2 ≈ 1.414, reached on the pure-quaternion sphere.

What the numbers show:

- Involutions sit about 0.17–0.19 below the Haar level, i.e. pulled toward ±I, in **both** groups.
- Order-4 elements are pushed toward the pure-quaternion sphere in E₋ (1.091 > 1.036) and toward ±I in E₊ (0.938).
- This is what an SU(2) map that respects power maps would do: q² = +1 only at ±1, while q² = −1 holds on the whole pure-quaternion 2-sphere.

So the diagnostic supports partial collapse that is consistent with power maps. It does not refute it.

To confirm:

- Use sweep-0 snapshots as the baseline.
- Compute arm-specific baselines for U2 and SO4, since their Haar laws differ.
- Show per-channel distributions; the current mean over 4 channels hides channel-specific collapse.

### 4.3 What H_type is and is not separated from

The rivals are faithful embeddability (H_emb), capacity (H_cap), pair-local Q8 structure (H_loc), and the "power-map / involution-scarcity" account I name H_pow.

| Rival | Separated? | Why |
|---|---|---|
| **H_emb** (faithful embeddability) | **Yes for the SU2 leg; no for the SO4 leg** | Neither SU(2) nor U(2) has a non-abelian homomorphism from E±. The R end of the chain (SO4 prefers E₊) is predicted by E₊ ↪ SO(4) alone. |
| **H_cap** (dimension 12/16/24, rank 4/8/8) | **Yes for SU2 > U2 on E₋** (nested classes); no for U2 > SU2 on E₊ | See 4.1. |
| **H_loc** (pair-local Q₈) | **Largely disfavored, not "cleanly refuted"** | Jumps are equal on D4_nc (+0.327, 14/1), comm (+0.355) and Q8_nc (+0.309), and D₄ does not embed in SU(2). But the E₊ Q8 stratum is small, the within-group nulls are not equivalence tests, and global "abundance of Q₈ subgroups" variants are untouched. |
| **H_pow** (global power map / involution scarcity) | **No, and it cannot be within E±** | E₊ and E₋ are isoclinic and share a character table. FS = ±1 ⇔ #{x² = 1} = 16 ± 4 ⇔ 19 vs 11 involutions ⇔ 12 vs 20 square roots of z ⇔ 4864 vs 2816 intercalates. These are one invariant. 4.2 supports power-map-compatible maps. |
| Hyperparameter × group | **Not addressed** | Arms use different configs. Symmetric mean selection can still pick a config that tilts toward one group. |

**Restate H_type** as "Frobenius–Schur / power-map type compatibility between the task group and the transport group". Commutant geometry is one candidate mechanism, not yet isolated from involution scarcity in SU(2). The E± pair is an excellent minimal pair for manipulating FS type, and that is worth claiming as a design strength; but it is also exactly why H_type and H_pow cannot be told apart here.

### 4.4 Other overclaims

- **"Strict monotonic Dyson ordering"** (EP, and "replicates under FF"):
  - It rests on three points along a chain that also increases in dimension, rank and number of involutions.
  - The SO4 leg is H_emb.
  - U2 vs SO4 has q = 0.079, and the FF ordering was never tested; only SU2 vs U2 and SU2 vs SO4 were.
  - Replace with: "SU2 differs from both U2 and SO4; U2 vs SO4 is unresolved".
- **J2.** J2 confirms embeddability theory at matched width (2T ⊂ SU(2), S₄ ⊂ SO(3), neither in the other). It is not evidence for H_type. The crossover is asymmetric: the S₄ leg is +0.595 and the 2T leg +0.169. SU2's 2T advantage is entirely in the sign; coset accuracy favors SO3pad1 (−0.033).
- **J3.**
  - The control is a single, fixed, unstructured random Latin square. J3 tests "structure vs no structure", not associativity.
  - It inherits hyperparameters tuned on 2T/S₄.
  - "Chance-level" is inaccurate. SO4 under EP is significantly **below** 1/24 (q = 0.038). SO4 under FF has t95 [0.048, 0.060], **above** 1/24. 1/24 is not even the right null: a model that memorizes row and column symbols scores 0 on held-out cells, because of Latin exclusion.
  - The naked-singles solver reaches 0.331, so the models exploit no Latin constraints at all. That is informative and should be stated.
  - Report the group Latin baselines too; they are already computed in `latin_baselines`.
  - Reframe J3 as "group tasks vs an unstructured random loop".
- **J4.**
  - The interaction is replicated (15/0), but the 2T leg is not significant at FDR, so a crossover under FF (as opposed to an ordinal interaction) is not demonstrated.
  - EP − FF on J1 is +0.139 [−0.08, 0.36], and the FF replication of J1 is weaker (11/4, q = 0.017). EP may amplify J1; this is unresolved.
  - The SU2 arm in J4 was selected at the all-three-maximum grid edge. Under-tuning SU2 would inflate the dominant S₄ leg. EP J2, with interior configs, replicates, so this is probably not decisive, but disclose it.

---

## 5. Provenance and engineering

### Verified

- Lock hashes and the full lock-dict equality.
- Timestamp order: lock at 04:03:47, start at 04:03:50, finish at 05:23:19, total 4769 s.
- No bare `assert` in any of the four modules.
- Portable paths.
- `-O` byte-identity of report generation.

### Issues

- **P1. Hardcoded verdict prose.** `generate_report.py` prints "neutral", "does NOT collapse", "cleanly refute H_loc", and "strict monotonic ordering replicates" regardless of the data. That is how the 4.2 error reached the report.
  - The "zero hardcoded numeric literals" claim is also false: for example "`0/15†`", "`D=16, W=384, 960`", and "`m = 4`".
- **P2. `--refresh-ff` in the locked dev script.** It shows the FF dev sweep was iterated. That is legitimate on dev seeds, but disclose how many iterations and the earlier grids.
  - The grids are non-factorial paths, so "interior" only means marginally interior.
  - Stage 1 selects on a single seed.
  - Dev-to-fresh shrinkage for U2 reaches −0.158, −0.135 and −0.108.
- **P3. Self-attested lock.** The lock was created 3 s before the run, by the same pipeline. Anchor future locks externally (signed commit or OSF) and disclose any aborted fresh runs.
- **P4. Determinism.** The determinism check covers only the report generator. Re-run at least one fresh seed across all 30 cells and diff the output bitwise.
- **P5. Version dependence.**
  - NumPy `Generator` streams and HiGHS solutions are version-dependent, and the MILP has a time limit.
  - Ship the split masks and the Q24 table as data.
  - Have the generator cross-check the regenerated Q24 SHA against the stored one.
  - Replace `shasum` with `hashlib` for portability.
- **P6. Wording.**
  - "round(12) rational tie-rounding" is actually decimal rounding to 12 places. An exact rational version is trivial, since the denominators are 384 and 216.
  - "Four independent controls" should be "four distinct controls": they share seeds and splits. Holm is valid under dependence regardless.

---

## 6. Repairs

### Blocking (text plus post-hoc computations from existing artifacts)

1. **B1.** Rewrite §2B:
   - Delete "does NOT collapse" and "cleanly refute H_loc in favor of … H_type".
   - Add paired involution-vs-order-4 tests for every arm × group × mode, against sweep-0 baselines.
   - Label all M7 interpretation as exploratory.
2. **B2.** Restate H_type as FS/power-map compatibility. State explicitly that within E± the FS sign, involution count, square-root counts and intercalate count are a single invariant (isoclinic pair, identical character tables).
3. **B3.** Frame J1 as an inductive-bias result under nested function classes:
   - Add the two simple effects and the exact coset/sign decomposition (post-hoc).
   - Note that the SO4 leg is predicted by H_emb.
4. **B4.** Retract "strict monotonic ordering".
5. **B5.** J3:
   - Reframe as structure vs no structure.
   - Correct the chance language.
   - Add the group Latin baselines.
   - Add the single-instance and tuning-asymmetry caveats.
6. **B6.** J4:
   - Distinguish interaction from crossover.
   - Describe FF as an architecture-plus-rule ablation.
   - State that EP − FF is not shown equivalent.
   - Disclose the grid edge on the J4 arm.
7. **B7.** Make the generator's interpretive strings data-conditional, or move them to a clearly labeled, human-written discussion. Fix the literals claim. Apply † to every structurally impossible cell and flag the 1/15 non-abelian-quotient false positive.

### Minor polish

- Gradcheck absolute magnitudes, mixed tolerance, and a non-stationary checkpoint (E3).
- SO3pad1 width wording (E1).
- Disclosures and anchoring in P2–P6.
- Benjamini–Yekutieli sensitivity check (S5).
- Per-channel distance distributions.
- Brandt/Albert attribution and cleanup of locked-file code in a diffed release (T1, T2).

### Optional experiments (would strengthen the paper; not required this round)

- **X1. J1 hyperparameter robustness.**
  - (a) Check the J1 sign across all SU2 × U2 config pairs in the existing dev stage-1 tables.
  - (b) Re-run with one shared config. This is meaningful because the metrics are Frobenius-matched.
- **X2. U(1)-phase dose-response.** Scale the learning rate on U2's central direction by λ ∈ {0, ¼, ½, 1}. λ = 0 with an SU(2) init recovers SU2_ch4. A monotone response in λ would make the inductive-bias claim causal.
- **X3. Group-Fourier decomposition of the learned logits.**
  - Split logits into z-even (linear-character) and z-odd (ρ₄-isotypic) components.
  - The z-odd component alone governs the sign.
  - The quaternionic ρ₄ coefficients of E₋ are sums of quaternion products, which is exactly what an SU(2) channel computes.
  - This is the most direct test of "commutant geometry", and it would separate H_type from H_pow.
- **X4. Stronger J3 controls.** A structured non-associative loop of order 24 (a Chein/Moufang loop M(G, 2) with |G| = 12), and a fresh random quasigroup per seed.
- **X5.** Extended FF grids for the SU2 (oct24) and SO4 (es32) arms.

---

## 7. Bottom line

The engineering is excellent:

- Exact nesting and Frobenius-matched metrics.
- Gradients that are correct by derivation.
- Zero EP cap hits.
- Seed-level exact tests that reproduce by hand.

J1–J4 survive Holm, and all four reject.

The real finding is stronger than the report says, and different from it. A subgroup, SU(2), beats its own supergroup, U(2), on the FS = −1 group. About half of that advantage comes from perfectly generalized resolution of the central sign.

The report's mechanism story overclaims in three places:

- It calls H_loc "cleanly refuted".
- It reverses the reading of its own involution diagnostic.
- It asserts a monotonic chain the tests do not support.

It also cannot distinguish Dyson commutant geometry from power-map / involution scarcity, because E± differ only in that one invariant. After B1–B7 are fixed, a narrow Round 2 on §2B, the required qualifications, and the new post-hoc tables should suffice.