# Stage 1A (`d412_harness_free_projective_planning`): adversarial audit

**Scope.** I recomputed everything below by hand from the REPORT, `audit_extract.json`, `PREREG_LOCK.json`, `provenance_check.log` and the three scripts you pasted. Nothing was executed: this session is in plan mode and has no shell. Four inputs were not supplied, so their contents are unaudited: `d412_tasks.py`, `dev_sweep_d412.py`, `results_d412.json` and the locked copy of `generate_report.py` (`b79824ac…`). That leaves the following unverified: split construction, the unseen-hop classifier, `non_identity_elements_only`, how `quasigroup_24` is built, the planning query set, and every SHA-256.

---

## Verdict: **PASS-WITH-REPAIRS**

The primary inferential chain holds. All four contrasts are unanimous across 15 seeds and every one sits at the exact floor of 2/2¹⁵. The Holm, BH and BY adjustments, the t and bootstrap intervals, and the per-seed values all reproduce from the extract. The cell tables in §2 and §3 are internally consistent. The four rejections stand.

The problems are elsewhere:
- Several mechanism claims are mathematically false, or are structural identities presented as findings.
- Two controls are described inaccurately.
- Two sentences in the "Required Qualifications" section are fixed text in the script. They print whatever the results are, and one of them is contradicted by the report's own pre-registered secondary.
- The pre-registered report generator's fail-closed gradcheck guard failed and was patched after the run, and no diff was published.

None of the blocking repairs needs a re-run of the fresh cohort.

**When to escalate to BLOCK:** if the B1 diff shows edits outside the gradcheck section, such as to `classify_crossover`, `struct_map` or the executive prose; or if the locked `b79824ac…` copy cannot be produced.

**Direct answers to your four questions**

1. **Mechanism 1.**
   - The raw chain is free of `M(e)^T`, `e`, `W` and `vec_normalize`: the primary loop is `u_cur = b_eq` with nothing in between, and `id_sym_diag` reaches only the diagnostics.
   - The untied arm did learn the task: 1-hop fit 1.000; unseen pairs 1.000 / 0.996 / 0.996; with the gauge return 0.902 / 0.960 / 0.923.
   - HF1 is fair in training (same energy, same τ, per-arm tuning). At evaluation its outcome is fixed by design, so it works as a manipulation check, not a discovery (N1).
   - The `vec_normalize` removal is a no-op by symmetry (B4). The claim that `M(e)=+I` gets locked is overgeneralised and gets the causal direction backwards (B5).
2. **Mechanism 2.**
   - At `R=1` there is no enumeration of words and no selection among candidates. The loops are integrator loops, and the readout is one argmax over K actions per step, which is disclosed.
   - `R1_bwdOFF` is a real test of the information path, but it is not E_plan with one term removed (N2).
   - `R4_rand_energy` is scored neither by energy nor at matched search effort (B7).
   - Two pieces of scaffold go undisclosed: the planner is a separate hand-designed energy, and its schedule was tuned with planning evaluated on dev seed 101 (B2, N4).
3. **Statistics.** Everything recomputes; see the table below. Both simple effects are significant with opposite signs for HF2 and for HF3, so "disordinal" is earned. The inferential content is unanimity and nothing more (N9).
4. **Provenance and gradchecks.**
   - The 4 failures are correctly listed as `U_tan` blocks only, and the hand-typed ranges match the data.
   - The "28/28 core" set is a partition defined after seeing which checks failed.
   - The explanation of the failures as a tolerance floor is asserted, not shown.
   - The patch disclosure is incomplete (B1).
   - The `quasigroup_24` interpretation contradicts its own q_BY (B6).

---

## Blocking repairs

**B1 — A pre-registered acceptance guard failed and was patched afterwards; the patch scope is unverifiable, and the patched file breaks its own guarantees.**
- The locked generator's docstring promises it "verifies … all 37 EP gradchecks". 33/37 pass the pre-registered criterion (cos ≥ 0.9999 and rel ≤ 0.015), so the locked pipeline should have refused to certify. Run as locked, provenance would have failed.
- The patch has three effects:
  - It relaxes the guard.
  - It creates a "core" set that excludes exactly the class where all failures fell: adapted `finite_beta_prod`, 5/9 pass.
  - It adds hand-typed result numbers to §7: `fd_norm ~ 5.2e-5–1.9e-4`, `abs_err ~ 1.0e-6–2.9e-6`, `cos = 0.999616–0.999888`, `10/10`, `9/9`, `9/9`.
- That makes two statements false: the header's "Every numeric value … is computed programmatically", and the patched docstring's "ZERO hard-coded result numbers". The literals happen to be correct (checks below), but they were written by hand after the results were seen.
- The report says the patch touched "solely … its gradcheck reporting guard". Without a diff that cannot be checked, and this same script produces every interpretive label in the report.

**B2 — The dev-provenance claim is contradicted by the report's own disclosure.**
- The header says there was "**zero** multi-hop or planning evaluation during dev calibration".
- Qualification 4 says unlocked prototypes (`proto_dev_d412.py`, `proto_anneal_d412.py`) were run on dev seed 101 to "select the fixed planner annealing schedule". That requires evaluating planning.
- The locked engine's `__main__` benchmark also runs `eval_multihop_suite` and `eval_resonance_planning` on seed 101.
- None of these scripts or their logs is hashed or archived. We are not told which cells and arms were tuned on. If tuning was done on E_-/Sp2, the shared schedule could favour one arm of the HF3 crossover.

**B3 — The physics is wrong: "strictly convex single well" and "globally attracting fixed point".**
- Per channel the free energy is E = 0.175(|a|²+|b|²) + ¼(|a|⁴+|b|⁴) − ⟨u,a⟩ − K₂⟨b,Ma⟩.
- Its Hessian at the origin is [[0.35 I, −Mᵀ], [−M, 0.35 I]], with eigenvalues **0.35 ± 1 → −0.65 < 0**. The energy is not convex.
- Uniqueness holds for a different reason, the radial reduction derived below: there is a single aligned equilibrium only when **|u_c| > u\* ≈ 0.379**.
- u = 0 is itself an exact fixed point; the mid-zero control sits on it. So the fixed point is not globally attracting.

**B4 — Removing `vec_normalize` is a structural no-op, and the "evidence" for it is a tautology.**
- Each channel of U starts at unit norm. M is orthogonal. The free equilibrium is b_c = r_b(|u_c|) M_c û_c, with the same radial map r_b in every channel.
- So all channels share one norm at every hop, and renormalising multiplies all readout scores by one positive scalar. Argmax cannot change.
- `raw_unnorm − raw_norm = 0` (0/0/15, p = 1) is therefore guaranteed by construction. It says nothing about the attractor. The attractor only keeps norms in the unique-equilibrium regime.
- Item (c) in "What WAS eliminated" credits the physics for this. It should be relabelled as a symmetry consequence.

**B5 — "Self-tied EP dynamically locks M_c(e) = +I" overstates the data and gets the causation backwards.**
- Measured ‖M(e)−I‖:

  | Cell | ‖M(e)−I‖ |
  |---|---:|
  | Sp2 / E_- | 0.000 |
  | Sp2 / E_+ | 0.022 |
  | SO4 / E_- | 0.058 |
  | SO4 / E_+ | 0.131 |
  | SO4 / 2T | 0.145 |
  | SO4 / S_4 | 0.196 |

  Only one cell actually locks.
- Raw chaining works because tied outputs land in the input frame. M(e) ≈ I on span{U} is a consequence of fitting the (g, e) pairs, not a separate mechanism.
- The untied values (1.376 / 1.409 / 1.414) are √2, which is what an unconstrained, Haar-random rotation gives: E‖R−I‖²_F / d = 2. So HF1s_idErr is structural as well.
- This sentence is fixed text in `generate_report.py` and prints whatever the results are.

**B6 — The `quasigroup_24` interpretation contradicts the report's own statistics.** These sentences are also fixed text.
- "Severing the backward wave produces virtually zero drop … confirming absence of multi-hop wave resonance." The pre-registered `HF3s_Q24_SO4_R1_bwdWaveGain` is +0.0289, 13/2/0, p = 6.1e-4, **q_BY = 0.0027**. The effect is small but reliably positive, and a non-significant result could not have confirmed an absence anyway.
- "Its 1-hop accuracy sits near chance." Held-in fit is 0.960. Unseen-pair accuracy is 0.094: 2.3× the uniform rate of 1/24 = 0.042, but below the naked-singles baseline of 0.351. R=1 planning is 0.203 against a chance of 0.157.
- The HF4 key name "AlgebraicStructure" implies a test of associativity. What it actually compares is groups against one fixed loop instance, with the failure already present at 1-hop.

**B7 — `R4_rand_energy` is misdescribed in the lock, the docstring and the executive summary.**
- The lock and the executive summary say "scored by exact physical energy"; the docstring says "equivalent to lowest E_plan".
- The code scores endpoint alignment Σ_c⟨M(w)U(x), U(y)⟩_c of the linearly propagated state. There is no well, no relaxation of intermediate states, and no entropy or WTA term.
- Choosing by alignment is not the same as choosing by minimum E_plan, because E_plan depends nonlinearly on each channel's angle.
- The control is "matched" only in the number of final candidates, not in search effort. Its value equals the best-of-4-random bound computed from the locked chance table: 0.282 against a predicted 0.282 on E_-/Sp2.
- So +0.698 measures "annealing ≫ four random guesses", not a win over a matched-budget search.

---

## Non-blocking repairs

- **N1 — HF1 is a manipulation check.**
  - The untied arm's outputs live in the V frame and are fed into the U slot, so failure at L ≥ 3 is guaranteed unless V ≈ U, and nothing pushes V toward U.
  - The informative comparison, raw tied chaining against untied chaining with the harness, is not pre-registered. It comes out at +0.098 (E_-), −0.053 (2T), +0.051 (S_4); mean +0.032, mixed sign.
  - On E_-, untied with the gauge return is 1.000 in 10 seeds and 0.56–0.69 in 4. So tied-raw minus untied-harnessed has 5 positive seeds and 10 zeros, exact p = 0.0625.
  - Report this as exploratory.
- **N2 — `R1_bwdOFF` is a different system, not E_plan with one term removed.**
  - Its x flow is not −∇E (x_t for t < d ignores x_{t+1}). Its polish energy is not asserted, and it is excluded from the 28,080,000 checks (count verified below).
  - What it shows: goal information reaches early actions only through backward x-coupling. That holds for any two-point boundary planner by construction, so it is not specific evidence of "resonance".
  - Report its violation count.
- **N3 — Gradchecks.**
  - The ideal regime differs from production in β (1e-3 vs 0.004), tol (1e-12 vs 5e-7), dt and step cap. A pass there cannot isolate a tolerance floor from finite-β bias. Re-run production β with tol = 1e-12 on the 4 states; this is deterministic from seed 521.
  - PROD_TOL/(2β) = 6.25e-5 is a state-difference quantity, not a bound on directional error.
  - "cos ≥ 1.000000" is a rounding artefact; the smallest value is 0.99999993.
  - The adapted Sp2/E_- passes are vacuous: both norms are about 1e-11 and they pass on the stationary-zero rule. That is 1 of the 28 "core".
  - Init checks use τ = 2.5, not the deployed 2.0.
  - The lock prose says "sw100"; the binding parameter is 50.
- **N4 — Planner scaffold not disclosed.**
  - E_plan, with its unit-norm well (κ = 1.5), entropy and WTA terms and schedule, is a hand-designed second system. Only the learned (U, R) come from the EP body; the transport's own relaxation is not used.
  - "ODE minimizing E_plan" is loose. During annealing E_plan changes with time. At fixed (T, γ) the flow provably does not increase it. So 0 polish violations is expected once α is latched at T_lo, and is weak evidence.
- **N5 — HF3 follows from representation quality.** The correlation with HF2 is r = 0.727. On the perfect-representation cell, alignment picks out the right word every time: R4_rand sits on the best-of-4 bound. Enumerating all K^d ≤ 256 words should therefore reach about 1.0, against the R=1 planner's 0.664 at d=4. Report what dropping enumeration costs.
- **N6 — Heterogeneity.**
  - E_+/SO4 splits 12/3: seeds 525, 529 and 531 sit at about 0.6 on multi-hop, which matches the 12/15 faithful-lift count. Seed 529 is also the negative seed in HF3.
  - The t-interval there exceeds 1, hence the clamp `*`. Use a bootstrap or Wilson interval and report the split.
- **N7 — §5 does not explain S_4.** Raw multi-hop is 0.974, yet there are 6/15 faithful-lift seeds, 0/15 quotient seeds, and the mean min-channel residual is 0.278, above the 0.25 threshold. Either the threshold is miscalibrated or the code is spread across channels. Also, the homomorphism diagnostic hard-codes the identity as index 0, while §2 uses `identity_from_heldin`. Assert that they are equal.
- **N8 — The "Interior?" column is misleading.** For es32 `Sp2_ch2_untied`, cfg 3 is at the admissible edge: cfg 4 scores 0.849 against 0.837 but fails gradcheck. The oct24 rows are tie-breaks on a ceiling (cfg 1–4 and cfg 3–4 all score 1.000).
- **N9 — State the inferential content plainly.** Every p-value sits at the 2/2¹⁵ floor. LOO, the sign test and Pratt are guaranteed to agree when all signs match. The content is "15/15 seeds, same sign".
- **N10 — Lock hygiene.**
  - The lock is self-attested and lives in an untracked directory, with no external timestamp.
  - No `--verify-seed` log was supplied.
  - Checking the report under `python3 -O` is low-value: report generation is a pure function of the JSON.
  - Commit all artifacts now, including both versions of `generate_report.py`.
- **N11 — HF1 confounds.** On oct24 the arms use different hyperparameters (tied cfg 1, untied cfg 3), and the untied arm has +25–41% parameters. This doesn't matter for a failure that is structural, but the docstring's "isolates ONLY frame tying" is too strong.
- **N12 — The untied failure is not uniform chance.** L=4 scores above L=3: 0.131 vs 0.014 on E_-, 0.117 vs 0.044 on S_4. This structure is unexplained.
- **N13 — Computed but not reported.** `R4_goalOFF`; mid_zero, which is degenerate (u = 0 is a fixed point, so it always reads out index 0); `n_has_unseen_hop` per L; and Q24 accuracy on words whose hops are all held-in. The last of these is the real composition-level negative control.
- **N14 — Notation and wording.**
  - "2 × ℍ² = ℝ⁸" should be ℝ¹⁶.
  - "L = 3..8" should be L ∈ {3,4,6,8}.
  - "ZERO replicas" should be "one trajectory, no selection".
  - "Exact two-phase EP" does not hold in the production regime.
  - "All 3 faithful arms" contradicts §5 for S_4; say "FS-realizable".
  - The sharpness minimum covers `R1_on` only.

---

## Arithmetic and recomputation checks

| # | Check | Reported | Recomputed | Result |
|---|---|---|---|---|
| 1 | Exact p, 15/0/0 | 2/32768 | Only the all-positive and all-negative sign patterns give min(W⁺,W⁻) = 0 | ✓ |
| 2 | HF3s_Eplus, 14/1 | 4/32768 | Seed 529 (\|d\| = 0.0058) has rank 1, so W⁻ = 1; {∅, {1}} × 2 | ✓ |
| 3 | HF3s_Q24_bwd, 13/2 | 20/32768 | Negatives at ranks 2 and 3, so W⁻ = 5; 10 subsets of {1..15} sum to ≤ 5, × 2 | ✓ |
| 4 | Holm, m = 4 | 2.44141e-4 | 4 × 6.10352e-5, running max | ✓ |
| 5 | BH, m = 41 | 6.58537e-5 / 1.28330e-4 / 6.25610e-4 / 1 | 38 tests at the floor: p·41/38; ranks 39, 40, 41 | ✓ |
| 6 | BY | 2.83364e-4 / 5.52197e-4 / 2.69196e-3 | BH × H₄₁ (= 4.30294) | ✓ |
| 7 | t95 CIs (all 4 primaries) | e.g. HF1 [0.8816, 0.9250] | t₀.₉₇₅,₁₄ = 2.14479; half-widths 0.02167 / 0.08559 / 0.10381 / 0.02095 | ✓ |
| 8 | Paired-t p | 1.05e-20 / 1.65e-13 / 5.67e-10 / 2.70e-19 | t = 89.4 / 27.2 / 14.9 / 70.8 at df 14 (tail approximation) | ✓ |
| 9 | HF1 | 0.90329 | (0.9384 + 0.8669 + 0.9046)/3; seed 521 → 0.89783, seed 534 → 0.79833 | ✓ |
| 10 | HF2 | 1.0836 | 0.4074 + 0.6762; seed 529: 0.426 + 0.3435 | ✓ |
| 11 | HF3 | 0.72006 | 0.3503 + 0.3698; also the mean of the d = 2, 3, 4 crossovers (0.6192, 0.8205, 0.7205) | ✓ |
| 12 | HF4 | 0.69200 | 0.5·0.8741 + 0.5·0.5099; seed 534 → 0.62553 | ✓ |
| 13 | HF1 median and IQR | 0.9132, [0.8927, 0.9230] | Linear percentiles at index 7, 3.5, 10.5 | ✓ |
| 14 | §2 means (all 10 rows) | e.g. 2T tied 0.907 | Means over L ∈ {3,4,6,8} | ✓ |
| 15 | L-wise HF2 crossovers; L8 unseen | 0.795 / 1.024 / 1.218 / 1.297; 1.300 | From the §2 cells | ✓ |
| 16 | §3 R1 macros and ablation gains | e.g. 0.831; bwd gain 0.484 | (0.982 + 0.846 + 0.664)/3; 0.831 − 0.347 | ✓ (all 7 rows) |
| 17 | R4 − rand; HF4s components | 0.698 / 0.659 / 0.453 / 0.467 | From the §3 cells | ✓ |
| 18 | Polish checks | 28,080,000 | 39 checks × 10 trajectories per query × 4800 queries per seed × 15 seeds; bwdOFF excluded | ✓ |
| 19 | Episode counts | 150 / 105 | 10 × 15 / 7 × 15 | ✓ |
| 20 | Parameter counts | 1088 / 1152 / 864 / 1536 / 1152 | (14+20)·32; (12+24)·32 and ·24; plus V | ✓ (Sp2 has *fewer* parameters, so the FS crossover is not a capacity effect) |
| 21 | Dev selection | 0.875 / 0.895 / 0.837 | Mean of E_+ and E_- at cfg 3 | ✓ |
| 22 | Gradcheck literals | cos 0.999616–0.999888; fd 5.2e-5–1.9e-4; abs 1.0–2.9e-6 | Only `U_tan` fails in all 4; rel·fd = 1.98e-6, 1.06e-6, 2.89e-6, 2.83e-6 | ✓ (hand-typed) |
| 23 | R4_rand vs the bound Σ_d[1−(1−c_d)⁴]/3 | 0.282 / 0.244 / 0.452 / 0.446 / 0.199 | 0.282 / 0.252 / 0.449 / 0.442 / 0.474 | At the bound for E_-, 2T, S_4; E_+ slightly below; Q24 far below (representation fails) |
| 24 | Untied E_- gauge-returned | 0.902 | 10 seeds at 1.000, one at 0.996, four at 0.56–0.69 | ✓ |
| 25 | Core gradchecks | 28/28 | 10 init + 9 mid + 9 adapted ideal; adapted production 5/9 | ✓ |

**Physics derivations (used in B3, B4, N2, N4)**
- Free equilibrium per channel:
  - (0.35+|a|²)a = u + Mᵀb and (0.35+|b|²)b = Ma. Together these give b ∥ Ma, a ∥ u and |a| = s(0.35+s²), where s = |b|.
  - Define h(s) = [0.35 + s²(0.35+s²)² − 1/(0.35+s²)]·s(0.35+s²). Equilibria satisfy h(s) = ±|u|.
  - min h ≈ −0.3786 near s ≈ 0.56. So anti-aligned equilibria exist if and only if |u| < u\* ≈ 0.379.
  - r_b(1) ≈ 0.938. The fixed point is r∞ ≈ 0.932, with h′ ≈ 11.5 there, so each hop contracts the norm error by ≈ 0.087.
  - This also confirms the report's correct claim that the free equilibrium is radial along M_c u_c. Raw chaining is therefore exactly the product of learned matrices plus one common scalar.
- Planner at fixed (T, γ):
  - ż = −∂E/∂α + c·1 and α̇ = T⁻¹(diag α − ααᵀ)ż, so dE/dt ≤ 0. The x flow is −∇E when the backward term is on. A monotone polish is guaranteed in continuous time.

---

## Exact required fixes

- **F1 (B1)** Add a protocol-deviations register to REPORT.md:
  - D1 — the generate_report guard was patched, with a link to a unified diff `b79824ac… → 13f1ed79…`.
  - D2 — the lock prose says "sw100" but 50 was implemented.
  - D3 — the lock describes `R4_rand` as energy-scored, which the code does not do.

  Also:
  - Run the locked script against `results_d412.json` and archive the log showing it halts only at the gradcheck guard.
  - Make the §7 literals programmatic.
  - Change the header to: "Pre-registered gradcheck criterion: **33/37 pass (adapted_sw550 finite_beta_prod: 5/9)**; the 'core' grouping was defined after the fact."
- **F2 (B2)** Replace "zero multi-hop or planning evaluation during dev calibration" with: "`dev_sweep_d412.py` selected (lr_u, lr_r, τ) on 1-hop accuracy only. Separately, unlocked prototypes and the engine's `__main__` benchmark evaluated multi-hop and planning on dev seed 101 to choose the annealing schedule [cells, logs, SHA-256]." Then archive those files and hash them.
- **F3 (B3, Qualification 2)** Replace "strictly convex single well" with: "The per-node potential is convex but the coupled energy is not (its Hessian at the origin has eigenvalues 0.35 ± K₂ = 1.35, −0.65). Every stationary point has a_c ∥ u_c and b_c ∥ M_c a_c, which gives a unique aligned equilibrium whenever |u_c| > u\* ≈ 0.379. u = 0 is also a fixed point."
- **F4 (B4, Qualification 1c)** Replace the item with: "`vec_normalize` is omitted. This is a no-op by symmetry: all channels share one norm at every hop, so renormalising rescales the readout scores by a common positive constant, and raw_unnorm − raw_norm = 0 holds by construction. The radial map (r∞ ≈ 0.932, contraction ≈ 0.09 per hop) keeps states in the unique-equilibrium regime." Label `HF1s_…unnorm_minus_norm` and `HF1s_…idErr` as structural checks.
- **F5 (B5)** Replace "dynamically locks M_c(e) = +I" with: "With V ≡ U, correct 1-hop outputs land in the input frame and can be fed straight back in. M(e) ≈ I on span{U} follows from fitting the (g, e) pairs. Measured ‖M(e)−I‖: 0.000 for Sp2/E_-; 0.022 for Sp2/E_+; 0.058–0.196 for the SO4 cells. Untied: 1.376–1.414 ≈ √2, the value expected of an unconstrained rotation."
- **F6 (B6)** Replace with: "Held-in fit 0.960; unseen-pair accuracy 0.094 (uniform 0.042; Latin baseline 0.351). The backward-wave gain is small but reliably positive (+0.029, 13/2/0, q_BY = 0.0027). R=1 planning is 0.203 against chance 0.157." Scope HF4 as "groups vs one fixed loop instance, confounded by 1-hop failure". Turn every fixed interpretive sentence into one that depends on the data, or delete it.
- **F7 (B7)** Wherever the report says "matched-R=4 random-plan energy scoring", say instead: "best of 4 uniformly random words, chosen by endpoint alignment Σ_c⟨M(w)U(x), U(y)⟩_c (not E_plan; matched only in the number of final candidates). This equals the analytic best-of-4-random bound (0.282 on E_-/Sp2)."
- **F8 (N2, N4)** Add disclosures:
  - (v) The planning energy (unit-norm well κ = 1.5, entropy and WTA terms, schedule) is a separate hand-designed system; only (U, R) are inherited.
  - (vi) `R1_bwdOFF` is a different, non-gradient system, not E_plan with one term removed. Its polish is not checked and it is excluded from the 28,080,000 count.
  - Replace "ODE minimizing E_plan" with "annealed mean-field flow ending in a local minimum of E_plan(T_lo, γ_max)".
- **F9 (N3)** Change "cos ≥ 1.000000" to "cos ≥ 0.99999993". Change "from the PROD_TOL/(2β) floor" to "consistent with, but not shown to come from, the production tolerance (the ideal regime differs in β, tol, dt and step cap)".
- **F10 (N8)** Relabel the Interior column: es32 `Sp2_ch2_untied` → "EDGE (cfg 4 rejected by gradcheck; accuracy still rising)"; the oct24 rows → "TIE".
- **F11 (N14)** Fix the notation: 2 × ℍ² (ℍ² ≅ ℝ⁸ per channel; D = 16); L ∈ {3,4,6,8}; "one trajectory, no selection"; "FS-realizable arms".
- **F12 (N1, N5, N6, N13)** Add an exploratory section labelled post hoc:
  - tied-raw vs untied-harnessed;
  - an enumeration oracle;
  - `R4_goalOFF`;
  - Q24 accuracy on all-held-in-hop words;
  - the E_+/SO4 12/3 split, with bootstrap intervals.

**Commands to close the unverifiable gaps**, once out of plan mode:
- `shasum -a 256` on all 8 artifacts, plus REPORT.md and `audit_extract.json`, compared against §9 and the provenance log.
- `git diff --no-index locked/generate_report.py generate_report.py`, if the locked copy still exists.
- `python3 -I run_d412.py --verify-seed 521`, and the same with `-O`.
- Read-only queries on `results_d412.json` for the F12 quantities and for the `R1_bwdOFF` polish violation count.