# Audit Round 1: `d416_continuous_curiosity_probe`

**Verdict: REVISE AND RE-AUDIT.** There are two critical findings:

1. CC3's arithmetic is correct, but the test cannot show what the report says it shows.
2. The Parts A/B engine has a units bug in its covariance estimate.

CC1, CC2 and CC4 hold as numbers, but their framing needs substantial changes. Five of the 12 secondary contrasts are exact (sometimes rescaled) copies of other contrasts.

**Scope.** I worked only from the pasted files. I did not recompute any file hash, open `results_d416.json` beyond the extract, or read git history. Section 3's faithful counts, `Q` values and z-traces are not in the extract, so I could not check them. The same goes for the shuffled-control gate rates and `max_drop`.

## What holds

- **Timeline is in order.** The dev sweep ran for about 811 s and finished at 21:27:39. The disjointness check ran at 21:31:49, the lock at 21:31:50, and the fresh run from 21:31:51 to 21:54:00. That span is 1329 s, matching the reported runtime.
- **Hashes match.** Every SHA-256 in REPORT §8 matches `PREREG_LOCK.json` character for character. The replay hash matches the extract.
- **Seeds and hyperparameters are clean.** Dev and fresh seeds are disjoint. The lock's `selected_hyperparams` equal the dev sweep's `selected`. The dev JSON contains no fresh-seed integers.
- **Hygiene is clean.** The pasted code has no bare asserts and no ML imports.
- **Determinism holds.** `python` and `python -O` reproduce seed 41611 exactly across 1119 fields. The stored 41611 record was made with gradchecks and replay export on, and the rerun had both off. So the match also shows gradchecks and replay don't change results.
- **No oracle leak in Parts A/B.** The organism only sees `(pts, hyps, obs)`. `spec` is used only for scoring.
  - The calibration fold removes the winner's curse from q̂'s numerator: the probe direction comes from the map fold, and the separation along it from the independent fold.
  - `c_probe = 0.35` is the same in both regimes, so d415's C1-style cost confound is gone.
  - The thresholds are right: `q_crit,High = 0.5875` and `q_crit,Low = 0.85`. The gate inequality is the exact expected-value difference.
- **No leak in Part C.** `is_anticomm` is only used in diagnostics; probe choice is the argmax of the learned `Q`. The group tables, Frobenius–Schur indicators, element orders, Lie dimensions (10/28/6) and the obstruction maths are all correct.
- **Statistics reproduce.** The exact Wilcoxon (unit-tested against brute force at lock time), Holm, BH, BY, sign test and leave-one-out values all check out. Every REPORT number I checked against the extract matches: §1, §1B, §2A (recomputed from per-seed values), §2B, the §3 viability/1-hop/polarity-ID/plan columns (recomputed), and §4–§7. Both polish-check totals (38.4M and 1.872M) follow from the loop structure.

## CRITICAL

### C1. CC3 is a Low-Stakes-only number whose sign is fixed by the dish design. The claims "internal-q̂ phase boundary" and "N3 fixed" are unsupported.

1. **CC3 reduces to a Low-Stakes quantity.**
   - The gate probes at rate 1.000 in High and 0.000 in Low, in all 20 seeds. So `V_high(Gate) = V_high(Probe)` and `V_low(Gate) = V_low(Blind)`, which gives `CC3 = ½·min(CC1, V_low(Blind) − V_low(Probe))`.
   - The Low leg is the smaller one in every seed. So CC3 equals exactly ½ × `CC3s_Gate_Minus_AlwaysProbe_LowStakes`: 0.0400 = ½·0.0800, …, 0.0790 = ½·0.1580.
   - The extract confirms it: the two contrasts share the same paired-t p (1.4724e-12) and Pratt p (8.8324e-05).
   - No High-Stakes number and no q̂ value enters CC3. q̂ only decides the 1/0 probe pattern.
2. **The dish forces the Low-Stakes gap.**
   - Both hypotheses have the same noise σ(p), so nearest-mean classification is Bayes-optimal and `q(p) = Φ(|g|/σ)`. This doesn't depend on ψ or `s_asym`, and `b_shift` cancels.
   - Evaluating `eval_true_dish_fields` by hand, I get a maximum of `|g|/σ ≈ 0.76` near `(v1, v2) ≈ (0.3, −0.6)`. That means the best any probe can do is about 0.776.
   - The task file's own comment agrees ("peak interior SNR (~0.72, q ~ 0.76)"), and the organism reaches 0.766.
   - So everywhere in the disk, `V_low(Probe) ≤ 0.776 − 0.35 = 0.43 < 0.50 = V_low(Blind)`. The payoff algebra no longer forces "Low: Probe < Blind", but the locked dish does. N3 has been moved into the physics, not fixed.
   - The High side is fixed the same way: 0.5875 is below even the matched random probe's accuracy (0.704). The optimal gate is just a lookup on the regime.
3. **q̂ isn't needed.** Two q̂-free gates would make the same decisions and get the same CC3 in all 20 seeds:
   - any hard-coded q̂ in (0.5875, 0.85);
   - the rule "probe iff L > 0".

   "Succeeding on CC3 requires estimating internal q̂" is false. Beyond CC1, CC3 only shows that q̂ landed in a window 0.26 wide.
4. **CC3 rewards worse probes.**
   - CC3 ≈ ½(0.85 − Low-Stakes accuracy) plus blind noise, so it falls as the probe gets better. A Bayes-perfect organism would score about 0.037.
   - The label-shuffled body on seed 41616 scored +0.0875, higher than every adapted seed (best 0.0790).
   - Shuffled seed 41619 scored +0.0542, above the adapted mean of 0.0426.

**Required fixes:**
- Report CC3 narrowed to: "q̂ fell inside the decision window in 20/20 seeds."
- State the identity and the ceiling. Compute the ceiling numerically on a dense grid (one seed is enough).
- Retract "N3 fixed", "requires internal q̂" and "Unconfounded" in the title.
- Add constant-q̂ and stakes-only gate rows as labelled exploratory analyses.
- Put a real phase-boundary test in a new study. Its thresholds should bracket the organism's actual accuracy (e.g. several regimes with `q_crit` ∈ {0.65, 0.70, 0.75, 0.80}). Score it by regret against a gate that knows the true q, with a constant-q̂ gate as the comparator.

### C2. The sandwich covariance has an extra factor of the weights (w³ instead of w²).

- **The bug.** In `_fit_single_hypothesis` (`d416_continuous_engine.py`), `meat = (Phi_w * (s2*w)[:,None]).T @ Phi_w`, which is `Σ w³·s2·φφᵀ`. For `Ŵ = A⁻¹ Σ w·φ·y`, the correct meat is `Σ w²·s2·φφᵀ`, i.e. `(Phi_w * s2[:,None]).T @ Phi_w`.
- **Where it lands.** The resulting C has no units, but it is added to `s1+s2` (squared observation units) in the `J_SNR` denominator and in q̂'s `sig_eff`. It over-weights the quiet centre (about 2.9×) and under-weights the noisy ridge (about 100× less). The gradchecks can't catch this, because they differentiate the `J` as implemented.
- **Likely impact is small.** The epistemic term is a few percent of the noise term at the probe point. My estimate is a q̂ shift of about 10⁻³, against decision margins of at least 0.023. The outcomes are unlikely to change.
- **Fix.** Correct the formula and rerun Parts A/B on the same 20 seeds as a labelled post-lock sensitivity analysis. Report the changes in q̂, `J` and CC1–CC3.
- **A smaller approximation in the same code.** q̂ adds `0.5·φᵀ(C1+C2)φ`, but the midpoint-error variance is about `0.25·φᵀ(C1+C2)φ`.

## MAJOR

**M1. Five of the 12 secondaries are exact copies.**

| Secondary contrast | What it actually equals |
|---|---|
| `CC3s_Gate_Minus_AlwaysBlind_HighStakes` | CC1 (identical per-seed values) |
| `CC3s_Gate_Minus_AlwaysProbe_LowStakes` | 2 × CC3 |
| `CC3s_InternalQhatGate_Minus_NaiveQ1Gate_LowStakes` | the row above (in Low, the naive q=1 gate always probes, since 0.5 > 0.35) |
| `CC2s_ContSNR_Minus_BareDelta_IDAcc` | CC2 / 4 |
| `CC2s_ContSNR_Minus_Random_IDAcc` | `CC2s_..._Random_HighStakes` / 4 |

- **Why the /4 rows exist.** When the probe rate is 1, viability = 4·accuracy − 3.35. The paired-t p values are identical (8.6677e-16 and 8.0013e-12).
- **Effect.** The 16 tests contain 11 distinct contrasts, and none of the three Part B secondaries adds information. BH/BY stay valid (just conservative), but the table overstates how broad the evidence is.

**M2. CC1 doesn't isolate curiosity, and CC2 is a designed trap.**
- **CC1.** The matched random probe also beats blind: Random − Blind = +0.478. Any probe with accuracy above 0.5875 passes CC1. The test that is actually about curiosity is the secondary SNR − Random (+0.245, 20/0). Show it next to CC1, along with CC1's ceiling (≈0.75 against 0.723 observed).
- **CC2.** Its size is set by the dish constants: `a1 = 6.2` puts σ ≈ 13 on the ridge where |Δ| peaks. Frame it as "the organism avoids the designed trap".
- **Missing metric.** Report `mean_true_q_bayes`; it is already stored.

**M3. The probe is effectively one point per seed.**
- Starts are fixed in p-space, and the λ = 0.04 cost is negligible, so the probe point barely depends on the starting position.
- Evidence: mean q̂ is 0.7374 in both regimes. The replay's q̂ is 0.71665 against that seed's mean of 0.71645. The gate is exactly 1/0.
- "Menu-free" is true, but the task reduces to one fixed 2-D argmax per seed. Say so.

**M4. q̂ calibration is reported only as a mean.**
- **Spread.** Per seed, q̂ − realized accuracy has mean −0.028, SD ≈ 0.045, and ranges from −0.126 (41616) to +0.056 (41630).
- **Weak tracking.** By my calculation, q̂ correlates only about 0.4 with realized accuracy across seeds. Its spread is about 2.5× that of the accuracy it estimates.
- **Thin margins.** 41616 sits 0.028 above the High threshold; 41630 sits 0.023 below the Low one.
- **Wording.** "Unbiased q̂" should become "no selection bias in the numerator; mean bias −0.028."

**M5. Neither negative control is a no-information null, and neither isolates q̂.**
- **How the shuffled control works.** Nearest-mean decisions only use the direction of the estimated separation. Label-shuffled fits still recover that direction; only its sign is a coin flip.
- **Evidence.** Shuffled CC1 ranges from −1.378 up to +0.678. On seed 41629 the shuffled body reaches accuracy ≈ 0.76, close to that seed's adapted 0.797. The mean ≈ −0.35 is just the symmetry of the coin flip.
- **The untrained control.** It only checks plumbing: a zero separation forces ties, which fall back to blind, and q̂ is identically 0.5. Its p-values carry no information.
- **Missing controls.**
  - Adapted maps with a constant or shuffled q̂, to test what the gate input contributes.
  - A null that also destroys the direction, e.g. observations permuted across positions.

**M6. "Obstruction bypass" overclaims CC4.**
- **E−.** SO8 has the capacity but finds a faithful representation in only 2/20 seeds. Its viability is −0.393, positive in only 3/20 seeds, against +0.583 for Sp2. The min picks the E− leg in 16/20 seeds, so CC4 mostly says "SO8 fails less badly than SO4". The real finding is that capacity is not learnability: Sp(2)'s built-in quaternionic structure makes E− learnable (20/20).
- **E+.** SO8 vs Sp2 is confounded by 28 vs 10 Lie dimensions per channel.
- **The clean evidence is in the secondaries.** It is a parameter-matched double dissociation (20 vs 24 Lie dimensions) and should lead the report:
  - E−: Sp2 − SO4 = +1.614 (20/0);
  - E+: SO4 − Sp2 = +0.690 (18/2).
- **Undisclosed failure rates.**
  - SO4 has negative E+ viability in 5/20 seeds, consistent with its 15/20 faithful count.
  - SO4's E− 1-hop accuracy is bimodal: 9/20 seeds fall at 0.69–0.79.

**M7. Tuning differed between arms.**
- **SO8.** Its cfg 2 and cfg 3 scored higher (0.958 and 0.960 against 0.951) but failed the gradcheck eligibility rule. SO8 therefore runs at about 0.45× the learning rate of Sp2 and SO4.
- **Sp2 and SO4.** Both sit at the untested top edge of the grid.
- **Mislabel.** "interior_plateau" describes a curve that rises steadily and was cut off by eligibility.
- **Consequence.** SO8's E− shortfall is exactly where its dev score was still rising with learning rate, so a learning-rate explanation isn't ruled out.
- **Unrecorded detail.** The dev JSON keeps only a pass/fail flag, not which check failed or by how much.
- **Too few dev seeds.** Three seeds missed the SO4 E− bimodality: dev 0.980 against fresh 0.876.

**M8. The faithfulness diagnostic contradicts behaviour.**
- **The contradiction.** On E+, SO8 is listed as 0/20 faithful, yet its polarity accuracy is 1.000, its 1-hop accuracy 0.999 and `Q_anti` 2.048.
- **The mismatch.** For these groups, "faithful" means z acts nontrivially (z-trace < 1). The diagnostic instead requires z-trace < −0.5 and a whole-block residual below 0.25.
- **Why the data fit the looser definition.** An 8-D channel holding one copy of E+'s 4-D faithful representation has z-trace ≈ 0 and `Q` ≈ 2, which matches the data.
- **Fixes.** Rename the column. Report the z-odd fraction on span(U) and `eps_1hop_mean`, which is computed but not reported.

**M9. Part C viability mixes identification with planning.**
- **The asymmetry.** A missed goal costs −c, while hitting the toxin costs −L−c, so a failing planner loses less.
- **Visible in the data.** On E−, blind viability (−0.944 / −0.887 / −0.869) improves as plan accuracy (0.983 / 0.790 / 0.614) falls.
- **Fix.** Report accuracy-only and plan-conditional viability.

**M10. The Parts A/B provenance wording is wrong.**
- **No oscillators.** Parts A/B are weighted ridge regression, IRLS, a sandwich covariance and projected gradient ascent. The replay's "oscillator nodes" are just basis-function values, and `ep_invariant_ok: True` is hard-coded.
- **Not harmonic.** The basis is the full monomial basis; x² and x³ are not harmonic functions.
- **What to keep.** Using a digital controller is fine; the "pure coupled-oscillator" and "harmonic" wording has to go.

## MINOR

- **m1** "All 8 scripts" is actually 7 scripts plus 1 dev JSON.
- **m2** The CC4 leave-one-out cell says "19 seeds (e.g. 41611..41630)". That range appears to include 41619, which is the one seed that is excluded.
- **m3** "null = −0.35" (CC1) and "null ≤ 0" (CC3) describe what an uninformed agent would score. The tested hypothesis is a two-sided median of 0.
- **m4** In §2A, the rows with probe rate 0 still show accuracy, ‖u‖, Δ, σ and cos values for a probe that was never run. Mark them N/A.
- **m5** `generate_report.py` hard-codes several statements regardless of the data:
  - "2/2 PASS";
  - "0 overlaps / 0 bare asserts / 0 forbidden imports" (only `clean` is actually read);
  - "n = 20";
  - interpretive prose such as "decisively beats", written before any results existed.

  Also, `run_d416.py` never requires the disjointness check to be clean.
- **m6** Locked docstrings disagree with the code:
  - the dish coefficients are 1.60/0.18/0.78 in the docstring but 1.75/0.16/0.84 in code, which suggests the dish was retuned before the lock;
  - the docstring says "2-step IRLS", but 4 iterations run;
  - the random-probe docstring contains "Wait:" and describes a quadratic solve that isn't implemented;
  - "EXACT matched norm" doesn't hold (‖u‖ 0.616 vs 0.619).
- **m7** The lock is self-attested, which is disclosed. At session start the git status showed the d416 directory (`?? ./`) as untracked, so the pre-lock history can't be checked. The d414 adapter is imported at runtime but isn't locked.
- **m8** `faithful_embeddings` is hard-coded by group name rather than computed. The maths is correct, though.
- **m9** Part C still uses a discrete, curated 6-probe menu; "menu-free" applies to Parts A/B only.
- **m10** The parameter counts leave out the U parameters. Per symbol, the totals are Sp2 34, SO8 70, SO4 36.
- **m11** `max_eval_res = 9.998e-08 < 1e-7` is close to automatic, since relaxation stops at that tolerance. It only shows there were no cap hits.
- **m12** The MILP split uses a 15 s time limit and an 0.8 gap, so the split it returns depends on the HiGHS version. Cross-machine reproducibility isn't shown.
- **m13** Precision is excessive in places, e.g. a t-test p of 1.2e-301 on an SD of 5.7e-17.
- **m14** Replay issues:
  - the Low frames show `u_final` while the position stays at x0;
  - `plan_success_rate` is constant;
  - the replay's classifier has no tie rule;
  - its probe point isn't checked against the batch probe point;
  - q̂ is rounded twice.
- **m15** Several RNG stream tags fall inside the fresh-seed number range; 41620 is itself a fresh seed. The streams don't collide, but it's confusing.
- **m16** The prereg says "plus_sign_test" without stating whether the sign test must also reject.

## Path to PASS

1. Fix C2 and run the Parts A/B sensitivity rerun.
2. Write an addendum from a new, unlocked script. Editing `generate_report.py` would change its row to "MODIFIED post-lock". The addendum should:
   - narrow CC3 and state the identity and the numerically computed ceiling;
   - add the constant-q̂ and stakes-only gate rows;
   - mark the duplicate contrasts;
   - add the disclosures for M2–M10.
3. Commit the study directory.
4. Make any new confirmatory claim — the phase boundary, or SO8 learnability under matched tuning — in a new study (d416b) on fresh seeds.