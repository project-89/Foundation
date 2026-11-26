# Independent adversarial audit: `d404_extraspecial32_fs` (ES1–ES4, fresh seeds 361–375)

**Verdict: PASS-WITH-REPAIRS.** Round 2 is needed, but it is short: it checks the repaired text and a regenerated extract, and needs no rerun.

**What I audited.** This audit covers only the bundle you pasted. This session has no file tools, so I did not open `results_es32.json` or `dev_sweep_es32.json`, re-run any code, or re-hash any files. Nothing was modified.

**Bottom line.** The preregistration flow, the algebra, the Lie-group engine and the statistics all hold up. Every number I could recompute matches the report. The problem is the interpretation. The report frames the result as a Frobenius–Schur (FS) dissociation driven by faithful embeddability, and its own data contradicts that:
- The arm preregistered as the negative control, `SU2_ch4`, which can embed neither group, shows the largest E−−E+ effect of any arm.
- ES1 and ES3 are interactions, not crossovers. Only ES2 is a true crossover.

## 1. Preregistration, locking and provenance: passes, with disclosures

**Lock mechanics are sound.**
- `--create-lock` asserts the dev seeds are [101, 102] and hashes the four scripts plus the dev JSON.
- `--run-fresh` re-verifies the lock at both start and end.
- Timestamps are in order: locked 17:10:25Z ≤ started 17:10:26Z ≤ finished 19:09:43Z.
- 270,000 sweeps = 6 arms × 5 tables × 15 seeds × 600 ✓. 450 evaluation episodes ✓.

**Disclosures that must stay in the promoted text.**
- **Self-attested lock.** The lock is local, made 1 s before the run, with no external timestamp. It cannot rule out earlier fresh runs.
- **Some analyses are post-hoc.** `generate_report.py` is not locked, so anything defined only there is post-hoc: the quotient-homomorphism column (z > +0.5), the gap share, the LOO/sensitivity suite and the dev edge flags. The faithful-lift criterion *is* locked (`fhl_w` in the runner).
- **Grid edges.** 5 of 6 arms were selected on a grid edge, including both ES1 arms. The edge detector ignores `wd_W`, so cfg 5 (SO5, SU4, U1) actually sits at max `lr_op` *and* max `wd_W`.
- **The contrasts were informed by dev results.** The dev results already showed the predicted direction (Sp2 E− 1.000; SO4 E+ 0.997 vs E− 0.612) before ES1–ES4 and the 2× tier were fixed. That is legitimate, but it must be said. `ARM_SPECS` also defines 1× and 4× tiers, and a comment reads "updated after dev width check". The report should state whether any other tier was run on any seed.
- **Dev-to-fresh drop for Sp2 on E+.** Dev gave 0.978; fresh gave 0.728 [0.646, 0.810]. Winner's curse is plausible: selecting on (E+ + E−)/2 with E− pinned at 1.000 amounts to selecting on E+. That has to be shown, not assumed (Round 2 item).
- **Threshold text is inconsistent.** The dev `selection_rule` string and the docstrings say `max_rel ≤ 0.01`; the code uses 0.015. This is immaterial (observed maximum 0.0050 on dev, 0.0019 on fresh), but needs an erratum.

## 2. Algebra and EP engine: correct

**Algebra (checked by hand).**
- **Constructions.** D4 encodes x = b^f a^k and Q8 encodes x = j^f i^k. The central product's 64-pair map is complete, and z = 16 acts as y ↦ y⊕16.
- **Element orders.**
  - E+: 40 pairs with equal squares / 2 − 1 = 19 involutions.
  - E−: 24 / 2 − 1 = 11 involutions.
- **Intercalates.** The count equals (number of involutions) × 256. Each intercalate is fixed by a unique involution t with r₂ = r₁t and c₂ = tc₁. This gives 4864 and 2816 ✓.
- **Representation theory.** The FS signs, the unique invariant-form type, and every YES/no embedding entry are correct.
- **SU(2) non-embedding.** The D4-witness argument is valid. Under any map into SU(2), b goes to ±I (the only involutions), so a ↦ a⁻¹ and z = a² ↦ I.
- **Identical commutation structure.** The non-commuting (NC) masks are bit-identical across E± (same commutation form under the shared coset indexing), so transpose shortcuts on commuting pairs are balanced between groups.
- **Strongest design feature (not stated in the report).** E+ and E− have identical character tables. The FS type is their only distinguishing invariant, and it is the same invariant as the involution count and the intercalate count. Those counts are therefore not separate confounds, but the claims should say "FS/squaring-map type".

**Engine (checked analytically).**
- **Sp(2) tangent projection.** σ(A) = −J₄ Ā J₄ is a multiplicative, isometric involution that commutes with conjugate-transpose. Projecting to quaternionic matrices then taking the skew-Hermitian part of R^H g is therefore the exact orthogonal projection onto R·sp(2).
- **Sp(2) retraction.** The polar factor of a quaternionic matrix is quaternionic, so the retraction lands in Sp(2).
- **SU(4) and SO projections.** The SU(4) traceless projection and the SO skew projection are both correct.
- **SU(2) embedding.** The engine's `quat_to_mat4` uses a non-standard basis, but it is a faithful homomorphism (A₁² = −I and A₁A₂ = A₃ hold). `mat4_grad_to_quat` is its exact adjoint.
- **Gradients and normalisation.** EP gradient signs and the per-symbol aggregation are correct. The metric factors are 4 (SU2), 2 (U1, Sp2, SU4) and 1 (SO).

**The same-channel homomorphism diagnostic is genuinely same-channel.** Both `fhl_w` and the extractor test `opt_res < 0.25 and z_trace < −0.5` within a single channel. This closes the d400 R7 gap.
- **Valid faithfulness proxy.** Every nontrivial normal subgroup of E± contains z, so z ↦ −I on an approximate homomorphism implies faithfulness.
- **Built-in check passes.** The diagnostic reports zero faithful lifts in all 14 algebraically forbidden cells (0/210 seeds): Sp2/E+, SO4/E−, SO5/E−, SU2 and U1.
- **One caveat.** For SO5 the faithful target is −0.6, only 0.1 inside the −0.5 threshold.

**The "(== b_o0)" column header is correct, but the report does not say why.**
- Rotate coordinates by a' = M·a. The equilibrium then depends only on ff = M·u and on W.
- With o clamped, b = γ·ff, where γ is the same for every cell. So the cosines are identical, and the separate "b_o0 antipodality" secondary is redundant.
- The same rotation shows that o is an odd function of ff. Section 3 uses this.

## 3. Sp2 on E+ and SU2 on E−: the report gives no explanation

The report contains no account of either cell, so there was nothing to verify. The absence matters because the narrative implies faithful embedding is the operative cause. The table below sorts arms by the commutant field of each transport representation (Dyson's real/complex/quaternionic classification).

| Arm | Commutant | E+ held-out (witnessed) | E− held-out (witnessed) | E− − E+ (witnessed / 1-orient) |
|---|---|---:|---:|---:|
| Sp2_ch2 | ℍ | 0.728 | 1.000 | +0.272 (ceiling) / +0.406 |
| SU2_ch4 | ℍ | 0.422 | 0.817 | **+0.395 / +0.398** |
| SU4_ch2 | ℂ | 0.908 | 0.944 | +0.036 / −0.024 |
| U1_ch8 | ℂ (abelian) | 0.421 | 0.415 | −0.006 / +0.014 |
| SO5_ch2 | ℝ | 0.716 | 0.459 | −0.257 / −0.130 |
| SO4_ch4 | ℝ | 0.936 | 0.592 | −0.344 / −0.302 |

**Faithful embeddability is neither necessary nor sufficient for this pattern.**
- Not necessary: SU2 cannot embed E−, yet scores 0.817 on it.
- Not sufficient: SO5 can embed E+, but learned the embedding in only 1/15 seeds, and its 0.716 equals Sp2's 0.728 on that group.

**The most geometry-matched pair in the study was not preregistered.** `SU2_ch4` and `SO4_ch4` have identical state geometry (4 × ℝ⁴, W = 512, SU(2) ⊂ SO(4)). Computed from the means, their crossover is +0.739 (witnessed) and +0.700 (1-orient). That is larger than ES2's +0.616. The locked secondaries compare SU2 only where SU2 is weak, so all of this is post-hoc.

**The two failure modes are asymmetric.**
- **Real-type arms on E−** fail exactly as representation theory predicts. Every map from E− into SO(4) or SO(5) sends z ↦ +I. Observed:
  - quotient homomorphisms in 6–9/15 seeds;
  - z-partner confusions on 34–42% of held-out cells;
  - sign-given-coset 0.56–0.61.
- **Sp2 on E+** does *not* take the analogous quotient route. Observed:
  - 0/15 quotient homomorphisms;
  - z-partner errors 1.2%;
  - sign-given-coset 0.983; its errors are coset errors.

**My conjecture for Sp2 on E+ (testable, not verified).**
- **Construction.** Take any order-4 element t of E+, and use J = ρ(t) as the complex structure on ℝ⁴. Let ε_t(g) = 1 when g anticommutes with t. Then σ(g) = i^{ε_t(g)} ρ(g) lies in Sp(2) and satisfies σ(g)σ(h) = (−1)^{ε_t(g)ε_t(h)} σ(gh), with σ(z) = −I. This map is sign-wrong on exactly f = 1/4 of the cells.
- **Predicted homomorphism residual.** The optimal-gauge residual is 2√(f(1−f)) = √3/2 ≈ 0.866. Observed best-channel minimum: 0.866 (mean 0.884).
- **Predicted error pattern.** Because o is odd in ff, the flipped quarter of cells decodes to an essentially arbitrary code. That predicts:

| Quantity | Predicted | Observed |
|---|---:|---:|
| Held-out ≈ coset accuracy | 0.75 | 0.728 / 0.741 |
| z-partner errors | ≈ 0.8% (0.25 / 31) | 1.2% |
| Sign-given-coset | ≈ 1 | 0.983 |
| Best-channel z-trace | −1 | −0.68 |

- **Evidence against it.**
  - The dev score of 0.978 exceeds the 0.75 ceiling.
  - `ff_cos` is −0.15, much weaker than predicted.
  - By symmetry, the real-type arms could use the same trick on E− (real structure κ = ρ(t)∘j), but they take the quotient route instead. I cannot explain that asymmetry.

**SU2 on E−** has no account. Its best-channel residual (0.83) shows no homomorphism.

## 4. Statistical reconciliation

**ES1 and ES2 rebuilt per seed.** Each seed's held-out crossover equals its train crossover minus its gen-gap crossover. Reading from seed 361 to 375:
- ES1: +.112 +.430 +.862 +.896 +.487 +.708 **−.029** +.758 +.500 +.195 +.656 +.052 +.766 +.919 +.625
- ES2: +.471 +.388 +.508 +.729 +.523 +.781 **+.159** +.930 +.440 +.570 +.458 +.539 +.948 +1.109 +.680

**Every reported statistic for ES1 and ES2 matches** (mean, SD, t95, median, IQR, signs):
- ES1 exact p = 4/32768: rank 1 is the only negative.
- ES2 exact p = 2/32768.
- Paired t: t = 6.48 and 9.61.
- Sign test, LOO and Holm (all 2.44e-4) also match.
- The train W of 20.5 matches the tied ranks.
- Seed 367 is the weakest seed on both contrasts; inspect its per-arm values.

**Checked at the level of means.** All Section 5 cell means reproduce:
- ES1, ES2 and ES4, plus all three 1-orient replicates;
- all 12 arm contrasts and both za_comm crossovers;
- both faithful-lift crossovers (1 + 9/15 = 1.600 and 1 + 1/15 = 1.067);
- the residual contrast hom_opt_res (0.884 − 0.052);
- the C1 crossover (1.098) and both gap shares.

ES3's pooled ratio (0.354) is consistent with its seed-mean ratio (0.357).

**I could not verify:**
- per-seed ES3 and ES4 values;
- `random_32`;
- the dev table;
- per-seed Section 6 values.

The bundle says `audit_extract.json` contains "all per-seed arrays". It does not: only the train and gen-gap crossover arrays are there.

**No hardcoded observed values.** The verdict string is templated. The split-size strings are literal text, but the MILP constraints guarantee them.

**Minor points.**
- The unconverged-evaluation threshold is 1e-6 but `EVAL_TOL` is 5e-7. The maximum observed is 4.99993e-7, so the count is 0/450 either way.
- Relaxation residuals from the C1 diagnostics are not reported.
- Manifold error is reported only at the gradcheck checkpoints.
- The BH family includes arithmetic identities (gen-gap = train − held-out) and floor-level indicator tests. These are not independent evidence.

## §5A Required repairs

All repairs touch the generator or the text only. Locked files stay untouched; an erratum note covers them.

1. **Verdict title (4/4 branch of `build_report`).** Replace with:
   > "Preregistered criterion met (4/4 Holm). Transport-group × Frobenius–Schur-type interaction on the order-32 extraspecial pair. A full crossover occurs only in the width-matched contrast ES2; ES1 and ES3 are interactions driven by E−, with no E+ advantage for the real-type arm (ES1 on E+: +0.012, p = 0.85)."
   
   Change the display label "crossover" to "interaction" for ES1 and ES3. Keep the locked keys.
2. **Matching sentence.** Add:
   > "ES1 matches the Lie algebra (sp(2) ≅ so(5); Sp(2) = Spin(5)) but not the representation: Sp2_ch2 acts on ℝ¹⁶ (W 512, 1600 params), SO5_ch2 on ℝ¹⁰ (W 320, 1216). ES2 matches width (D_T2 = 16) but not Lie dimension (20 vs 24) or rank (4 vs 8)."
3. **New §4C, post-hoc and outside BH.** Include the commutant table above. Compute the SU2 within-arm effect and the SU2 vs SO4 crossover with `paired_stats_full`. Add:
   > "The preregistered negative-embedding control SU2_ch4 shows the largest within-arm E−−E+ difference. Faithful embeddability is neither necessary (SU2/E−) nor sufficient (SO5/E+: available, learned 1/15, no advantage over Sp2). Exploratory; requires its own preregistration."
   
   Append "(but see §4C)" to the executive summary's "separating FS from SU(2)-embeddability" sentence.
4. **New §6B, unexplained cells.** Explain that Sp2/E+ (0.728/0.593) and SU2/E− (0.817/0.773) have no identified mechanism, and state the failure-mode asymmetry from Section 3. If you include the twisted-lift conjecture, label it as the auditor's conjecture.
5. **Dev disclosure.** Add a per-arm dev-vs-fresh table. State that ES1–ES4 and the 2× tier were fixed after a dev sweep that already showed the direction. State the history of the other tiers. Add `wd_W` to the edge flags.
6. **Embeddings wording.** Replace "programmatically verified" with:
   > "Positive embeddings constructed and checked numerically; non-embeddings follow from the computed invariant-form type plus standard arguments (unique faithful 4-dim irrep; 8-dim realification for E−; D4 witness for SU(2))."
   
   Also add the note on identical character tables and on FS ≡ involutions ≡ intercalates/256.
7. **Post-hoc labels.** Mark the quotient-hom column, gap share, LOO and sensitivity suite as post-hoc descriptive. Show `b_o0` explicitly or state the rotation argument.
8. **Thresholds and residuals.** Add the 0.01→0.015 erratum. Count unconverged evaluations against `EVAL_TOL`. Report the maximum C1 relaxation residual and the maximum manifold error over all 450 runs.
9. **1-orient wording.** Use:
   > "secondary stratum of the same 15-seed cohort (k = 14: 448 held-out / 576 train); not an independent replication; stratum differences confound orientation-witnessing with training-set size."
10. **Extract contents.** Add ES1–ES4 `seed_diffs`, per-seed train/held-out/coset/sign-given-coset for all 24 cells, per-seed `random_32`, and the dev stage-1 per-configuration tables. Correct the bundle description.
11. **Promotion wording.** The promoted text must say "supervised target-nudged EP". `BinaryRewardOracle` is unused dead code in the locked files.
12. **Replication.** The MILP's 5 s `time_limit` makes split generation machine-dependent. Replicators should replay the recorded `mask_hex` values rather than re-solve.

**Round 2 (yes, short, no rerun).** It needs:
- the repaired REPORT diff;
- the regenerated extract, so I can hand-check ES3, ES4 and the §4C rows;
- dev stage-1 Sp2/E+ results per configuration, with their stored `opt_res_min` and `best_ch_z_trace`;
- per-seed Sp2/E+ held-out accuracy paired with the best-channel residual. Seeds above 0.75 would test the conjecture.

Only a mismatch between those per-seed arrays and the report could change the verdict.

## Promotable claim

```
d404_extraspecial32_fs — PASS-WITH-REPAIRS (preregistered; lock local, self-attested)

A classical coupled-oscillator network with compact Lie-group transports, trained by
supervised two-phase symmetric Equilibrium Propagation (600 full-batch sweeps), was
tested on held-out Cayley-table cells of E+ = 2^{1+4}_+ and E− = 2^{1+4}_−. The two
groups share a character table and commutation structure and differ only in the
Frobenius–Schur type of their faithful 4-dim irrep (ν2 = +1 vs −1). Across n = 15 fresh
seeds, all four preregistered Holm contrasts rejected in the predicted direction
(Holm p = 2.44e-4 each):
 • ES2, width-matched Sp2_ch2 vs SO4_ch4: interaction +0.616 [0.478, 0.753], 15/15
   seeds; a full crossover (SO4 better on E+ by 0.208, 0/15; Sp2 better on E− by 0.408, 15/15).
 • ES1, Lie-algebra-matched Sp2_ch2 vs SO5_ch2: +0.529 [0.354, 0.704], 14/15; driven by
   E− (+0.541); no difference on E+ (+0.012, p = 0.85).
 • ES3, sign-given-coset Sp2 vs SO4: +0.357 [0.257, 0.458], 14/15; driven by E−.
 • ES4, control SU4_ch2 vs U1_ch8: +0.508 [0.440, 0.576], 15/15.
Same directions hold on the 1-orient stratum of the same cohort (BH q ≤ 8.1e-4).
Sp2_ch2 reached 1.000 held-out on E− and learned an approximately faithful homomorphism
on one channel in 15/15 seeds (same-channel residual 0.052, z-trace −0.999). The
real-type arms on E−, which admit no faithful homomorphism, used quotient homomorphisms
(z → +I) and lost the central sign (sign-given-coset 0.56–0.61; z-partner confusions
34–42% of held-out cells), as representation theory predicts.
```

**Required qualifications:**
- **No faithful-embedding claim.** SU2_ch4 embeds neither group yet shows the largest E−−E+ effect. SO5_ch2 has the E+ embedding available but learned it in only 1/15 seeds. The ordering by real/complex/quaternionic type is post-hoc.
- **Two cells are unexplained.** Sp2/E+ (0.728) and SU2/E− (0.817) have no identified mechanism.
- **No contrast matches everything.** None matches Lie algebra, representation dimension and width at once.
- **FS is not separable here.** The FS type is equivalent to the involution and intercalate counts, so the result is about FS or squaring-map type as a whole.
- **Dev-informed design.** The contrasts were chosen after dev, Sp2/E+ dropped from 0.978 on dev to 0.728 fresh, and 5 of 6 arms sit on a grid edge.
- **Self-attested provenance.**
- **Narrow scope.** One architecture, one EP protocol, order 32, 600 sweeps.

**Suggested follow-up (non-blocking, needs a new preregistration).**
- Make SU2_ch4 vs SO4_ch4 the primary contrast, as the cleanest test of the real/complex/quaternionic ordering.
- Add a per-channel cocycle-fit diagnostic. Fit sign⟨R_h G R_g, R_gh⟩ against (−1)^{ε_t(g)ε_t(h)} over the six order-4 cosets t.
- Widen the grid beyond `lr_op` 14, `wd_W` 0.018 and `lr_W` 0.30.