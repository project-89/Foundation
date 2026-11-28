# Stage 2B (`d415_active_questioning_curiosity`): hostile audit

The code and statistics hold up. The science is weaker than the report says, and one primary test (AQ4) would pass even for a body that has learned nothing.

**Scope.** I worked only from the text you pasted. Plan mode is on and this session has no file or shell tools, so I ran nothing, hashed nothing and changed nothing. I couldn't audit five things because they weren't included: `dev_sweep_d415.py`, `dev_sweep_d415.json`, `results_d415.json`, `proto_dev_d415.py` and the Lean sources. I don't have line numbers for pasted files, so each finding points to a function name plus the exact code.

**What checks out:**
- The exact Wilcoxon, Holm, BH and BY arithmetic all reproduce.
- The ten SHA-256 digests agree across the lock file, `audit_extract.json` and the report.
- There are no bare asserts in the four code files shown.

**What doesn't:**
- **AQ4 rejects for an agent with no information.**
- **AQ1, AQ2 and AQ4 measure one thing.** They are three closed-form readouts of a single fact (the learned 1-hop transport is accurate), and all three sit at their theoretical maximum.
- **"20/20 faithful lift" hides 2 seeds where only one of the two channels lifts.**
- **AQ3's "spinor" reading is confounded with channel dimension.**
- **Part C's 0/80,993 is the triangle inequality, not an experiment.**

---

## Part A payoff algebra (basis for C1 and M1)

Assume paired random draws (the same draws shared across policies), misses score 0, ID accuracy is `q` on the chosen probe and planning accuracy is `p`. To first order:

| Contrast | Closed form | Agent with no information (q = ½) | Maximum (p = q = 1) | Observed |
|---|---|---:|---:|---:|
| AQ1: Cur − Blind, high penalty | 4p(q−½) − 0.4 | −0.4 | 1.600 | 1.567 |
| AQ2: Cur − Rand, high penalty | (8/3)·p(q−½) | 0 | 1.333 | 1.322 |
| AQ2s ID: Cur − Rand | (2/3)(q−½) | 0 | 0.333 | 0.3315 |
| Cur − Blind, low penalty | 1.2p(q−½) − 0.8 | −0.8 | −0.200 | −0.210 |
| **AQ4 interaction** | 2.8p(q−½) + 0.4 | **+0.4** | 1.800 | 1.777 |
| **Gate − AlwaysProbe, low penalty** | 0.8 − 1.2p(q−½) | **+0.8** | 0.200 | 0.210 |

---

## CRITICAL

**C1. AQ4's null hypothesis is wrong, so AQ4 rejects for any agent with q ≥ ½, including an untrained one.**

Where:
- `d415_engine.py::eval_part_a_curiosity`: `gate_probes = bool((1.0 - p0) * (R_v + L_v) > cp)` and `phase_boundary_interaction = res_hi["cur_minus_blind"] - res_lo["cur_minus_blind"]`
- `d415_tasks.py`: `PART_A_HIGH_REGIME` / `PART_A_LOW_REGIME`

Why:
- **The two regimes differ in probe cost (0.4 vs 0.8), not only in L.** An agent with no information gets interaction = +0.4.
- **The noise is too small to rescue it.** Both regimes reuse the same `hyp_cur` and `blind_choice`, so the per-seed SD is about 2.8 × 0.05 ≈ 0.14 and P(a seed comes out negative) ≈ 0.002. Almost all 20 seeds land positive, Wilcoxon hits its floor, and Holm rejects. If the untrained body also plans badly, every seed is exactly +0.4.
- **The gate is your formula, not the body's decision.** `Act_vs_Probe_Gate` applies supplied constants and never reads the body.
- **The low-penalty "win" is forced, and is largest for the worst agent.** Gate − AlwaysProbe is at least +0.2 for every possible agent and reaches +0.8 for one with no information. The data show this: the weaker E_+/SO4 body beats the near-perfect E_-/Sp2 body on this contrast (0.286 vs 0.210).
- **So the "disordinal sign reversal" adds nothing beyond AQ1.** Its low half is forced and its high half is AQ1. "The gate strictly outperforms both static policies" holds exactly when AQ1 > 0. "No Analysis Paralysis" is not a capability of the organism measured here.

**Fix:** withdraw AQ4 as confirmatory. Under a new lock:
- Test it against an untrained (sweep 0) arm, or against the analytic +0.4.
- Hold c_probe fixed and vary only L.
- Put the regimes near the threshold.
- Make the gate use the body's own reliability estimate q̂.

---

## MAJOR

**M1. AQ1, AQ2 and AQ4 are closed-form readouts of one learning outcome, all at their maximum, with no negative control.**
- With ID = 1.000 and planning = 0.996, the observed values are just what the payoff formulas give (table above).
- The primary family therefore contains two empirical facts, not four:
  - E_-/Sp2 learned near-exact transport.
  - Sp2 beats SO4 on E_-.
- The nulls for AQ1–AQ3 are proper (an agent with no information scores ≤ 0), so those rejections stand. But the executive summary's "4/4 primary contrasts reject" overstates the evidence.
- Add an untrained (sweep 0) arm and an arm with R shuffled across symbols.

**M2. Curiosity's choice of an informative probe over a dummy one is built into the task.**
- `make_part_a_episodes` sets `a1 = base_ops.copy(); a2 = base_ops.copy()`, so 4 of the 6 slots have op_1 == op_2.
- Those slots produce bit-identical predictions, so Q ≡ 0 for any transport, trained or not. `np.argmax(Q_mat)` therefore always picks an informative probe.
- Report §2 confirms it: "Sel Informative" = 1.000 in all four cells, including the obstructed SO4/E_-.
- AQ2's size is set by the 4:2 probe mix (maximum 1.333). The only learning-dependent choice, coset vs antipodal, appears only in the AdvNoise secondary.
- A fair comparator would be a random draw among the Q > 0 probes, or argmax-Q from an untrained body.

**M3. Sensory input is computed algebraically, in the learner's own coordinates, and the noise barely acts.**
- `_probe_and_classify` computes `obs = u_hat[y_true] + noise_eta * noise_dirs`.
- **No physical dynamics at evaluation.** Parts A, B and C never call `_nb_relax_boltz_ep`; they multiply learned matrices by learned vectors, M(g)·û(x). "Physical oscillator body" describes training and the 1-hop readout only.
- **No independent sensor.** The observation lives in the learner's own embedding û, so ID accuracy depends only on how self-consistent the learned transport is (ε), which 1-hop training drives down.
- **The noise is far too small to matter:**
  - On S^15, η·dir puts about η/4 ≈ 0.21 on the decision axis.
  - The margins are 0.71 (coset) to 1.0 (antipodal).
  - A flip needs a unit-vector component above 0.83 in 16 dimensions, which has probability well under 1e-3.
  - ID is ≥ 0.974 in every Part A cell, including the obstructed one (0.987).
- "SNR-matched" is true but beside the point: noise plays no role in any primary contrast.

**M4. Part A probes mostly reuse training pairs, and nothing is split by held-in vs held-out.**
- Each Part A prediction M(op)·û(x0) is a 1-hop pair, and about 62.5% of them fall in the 640 held-in training pairs.
- `eps_mat` averages over all 1,024 pairs, training pairs included.
- "Zero exposure to active-questioning tasks" is literally true but misleading.
- Report ε, Q and ID separately for held-in and held-out pairs.

**M5. Two of the 20 E_-/Sp2 seeds lift on only one channel, and the report hides it.**
- Two choices mask it:
  - `has_faithful_lift = any(...)` counts a seed as faithful if any one channel is.
  - Report §3 reads `z_trace_min`, the most negative channel.
- Five independent readouts show that seeds 702 and 705 have one faithful channel out of two (Q_anti = 2.0, Δ = √2):
  1. Part A and Part B mean Q_anti = 3.800 = (18·4 + 2·2)/20.
  2. Q-gap per-seed differences are 1.905 (702) and 1.693 (705); the other 18 seeds are 3.65–3.92.
  3. AdvNoise Anti − Coset is negative only at 702 (−0.27) and 705 (−0.18), because √2/2 = 0.707 < η = 0.85.
  4. Part C mean Δ = 1.941 = (18·2 + 2·√2)/20.
  5. Boundary-aligned accuracy at η = 0.85 and 0.95 is 0.90, which is 18/20.
- **Both statistics also favour the 4-channel arm.** Taking "any" or "min" over 4 channels (SO4) vs 2 (Sp2) biases toward SO4. E_+/SO4's "13/20 faithful" comes with Q_anti = 1.206: each SO4 channel adds 1.0, so that is about 1.2 of 4 channels on average.
- **Disclosure 1's "Q_max = 4.000 on every arm"** is the theoretical ceiling, not what was reached.
- Report the all-channel faithful count, `z_trace_mean` and per-seed Q_anti.

**M6. AQ3's "spinor vs real" reading is confounded with channel dimension.**
- **E_- is blocked by dimension, not by being real:**
  - E_-'s faithful irrep is 4-dimensional and quaternionic, so its smallest faithful real form is 8-dimensional.
  - A 4-dimensional real channel can't send z to −I. An SO(8) channel can.
  - The report's own Lean theorem name, `..._real_lt_eight_zero_...`, says "real and dimension < 8".
- **E_+ is blocked by a different mechanism:** Sp(2)'s quaternionic (ℍ) commutant can't hold the real-type irrep.
- So the "Frobenius–Schur crossover" pairs a dimension obstruction with a commutant obstruction.
- A real SO8_ch2 arm (D = 16) can represent both groups faithfully; whether EP finds that is the missing control.
- Until then, the supported claim is "8-dimensional ℍ-linear channels vs 4-dimensional real channels", not "spinor".

**M7. AQ3 does not separate questioning from planning, despite Disclosure 3.**
- **Planning carries the same obstruction.** `make_part_b_polarity_episodes` sets the two goals as an antipodal pair (`g2 = table[z_idx, g1]`). A body that can't tell g from zg also can't plan to the goal it identified: E_-/SO4 planning accuracy is 0.656 in Part B vs 0.771 in Part A.
- **The viability gap is never apportioned.** The ID gap (0.35) and planning gap (0.34) are reported separately, but there is no rescoring with an oracle ID or an oracle plan.
- **Probing hurts the obstructed arm.** E_-/SO4 curiosity (−1.038) scores below its own Blind policy (−0.874).
- AQ3 is an end-to-end capacity effect; it also shows in 1-hop unseen accuracy (0.876 vs 1.000) and ε (0.564 vs 0.0009). Rename it and add the oracle rescoring.

**M8. Part C's "verification" can't fail.**
- `cert_mask = (eta + L*path_eps_max) < 0.5*delta_true - 1e-9`.
- With orthogonal transport (max_orth_err 2.7e-15), two triangle inequalities give d(obs, p_true) ≤ η + Lε < Δ − Lε − η ≤ d(obs, p_other).
- So 0/80,993 can only fail through a bug or rounding. It is a unit test.
- About 80% of the certified trials come from the final E_-/Sp2 bodies, where ε ≈ 0.001 leaves a huge margin.
- The "sharp boundary" is also forced, because `adv_dir` is the exact worst-case direction.

**M9. SO4's selected configuration sits at the edge of its grid.**
- The lock and report §6 mark it "edge_cfg0": the lowest learning rate on a 3-point ray, chosen on 2 dev seeds.
- Its E_- scores (0.846 / 0.833 / 0.841) differ by less than dev noise, so the optimum isn't bracketed.
- AQ3 compares arms, so uneven tuning is a live confound; the flat profile suggests it's small.
- Extend the ray below cfg 0 using dev seeds 101–102 only.

**M10. The Lean citations can't be checked from this bundle.**
- **No evidence the theorems exist or build.** No `.lean` file is locked or hashed, and there is no build log or `#print axioms` output. Given the earlier citation-fabrication incident, treat every theorem name as unverified until checked against the source.
- **Scope mismatch.** The real-obstruction theorem is about exact homomorphisms. The SO4/E_- arm has Q_comm = 0.542 and Q_anti = 0.766, so it isn't one, and the theorem's "zero divergence" doesn't describe it.
- **Normalization.** The `d415_tasks.py` docstring still uses the old scale (antipodal "≈ 4·n_ch = 8.0"), while the engine gives 4.0 on the unit sphere. Confirm which one the Lean statement uses.

---

## MINOR

**m1. Duplicate contrasts are counted as extra evidence.** These are exact identities:
- `AQ4s_..._GateMinusAlwaysBlind_HighPenalty` ≡ AQ1 (the same 20 values).
- `..._GateMinusAlwaysBlind_Combined` ≡ AQ1/2 (0.7835).
- `..._GateMinusAlwaysProbe_Combined` ≡ the low-penalty value / 2 (0.10495).
- `FS_Crossover_PolarityViab` ≡ AQ3 + E_+ reversal (1.6325 + 0.48825 = 2.12075).
- `FS_Crossover_PolarityID` ≡ 0.3475 + 0.20525.

BH adapts to how many p-values are small, so padding it with floor p-values loosens the thresholds for the rest. No decision changes here (largest q_BY is 0.00136). Don't lead with the crossover q-value: a significant interaction alone doesn't make the crossover disordinal (the `disord_viab` check itself is correct).

**m2. Wording errors in the statistics.**
- "Valid under arbitrary dependence" is attached to the Wilcoxon test. That is a property of Holm and BY. Signed-rank needs independent seed differences that are symmetric under H0.
- The "Exact 2^20" header is wrong for `Eplus_PolarityViab`, which has a zero and is 208/2^19.
- The lock's `…signed_rank_plus_sign_test` leaves the decision rule ambiguous.

**m3. Conclusions are hard-coded in `generate_report.py::build_report`.**
- The text "the advantage **reverses sign**" would print whatever sign the data had.
- So are "beats Always_Probe", "100.0% accuracy", "0.60 < 0.80", "550 sweeps", "τ = 2.0" and "640/1024".
- Generate them from the data or drop them.

**m4. `verify_provenance` exempts the report generator from the hash check** (`if fn != "generate_report.py"`) and would just relabel a changed file "Post-hoc repaired". The file is unchanged here, so nothing was breached, but the loophole should be closed.

**m5. Two of the 16 gradcheck passes are empty.**
- At the adapted E_-/Sp2 checkpoint, the R-block "passes" only because the gradient is effectively zero: cos 9.5e-7, rel 0.957, ‖ep‖ 1.8e-11.
- `verify_provenance` only requires passes for init, mid-sweep and ideal-regime checks, not adapted finite-β ones.
- All gradchecks are on seed 701 alone.

**m6. The determinism check has a hole.** `_cmp` lets NaN through, because `abs(nan−nan) > max_diff` is False. It also covers only seed 701 and doesn't re-check the gradchecks or the replay.

**m7. The single-thread claim doesn't cover the MILP solver.**
- `scipy.optimize.milp` (HiGHS) runs its own threads, which the OMP/OPENBLAS/NUMBA/VECLIB/MKL variables don't control.
- With `time_limit=15` and `mip_rel_gap=0.80`, the split also depends on the HiGHS version.
- `d415_tasks.py`'s docstring claims thread pinning but sets nothing.

**m8. Ties are broken inconsistently.**
- Parts A and B send ties (`|d1−d2| ≤ 1e-12`) to `blind_choice`.
- Part C and the replay use a bare `d1 < d2`, so ties go to H2. This doesn't affect the certificate.
- Separately, Random's fallback on a dummy probe reuses Blind's draw, so on those episodes Random is exactly Blind − c. That is why AQ2's variance is so small.

**m9. The replay is not the episode that was scored.**
- It uses planner seed tag 41590 (the scored runs use 41561/41562) and classifies without tie-breaking.
- Its telemetry is synthetic:
  - `energy = -q_cur`
  - `ep_invariant_ok: True` is hard-coded
  - the "mental simulation" is a `sin(step*1.3)` blend
- The schema check only confirms keys exist, not compatibility with d414's adapter.
- Label it illustrative.

**m10. Locked docstrings are stale or unedited.**
- Part A's says coset Q ≈ 4.0 and antipodal ≈ 8.0; the observed values are 2.0 and 4.0.
- Part B's contains "Let's check — … Actually wait:".

**m11. Two different z-trace definitions are mixed.** The Part B table uses the raw `R_all[z_idx]` trace, while the faithfulness test uses the gauge-fixed `Rc[0].T @ Rc` trace. Example: E_+/Sp2 shows a min z-trace of −0.857 with 0/20 faithful.

**m12. Provenance gaps.**
- `proto_dev_d415.py` was hashed only after the fact and was never locked.
- The lock was written 1 second before the run and is self-attested (the report discloses this).
- Nothing in the bundle rules out the fresh seeds having been seen during design.

---

## NOTE

- **n1. Every primary is 20/0/0, so the tests saturate.** Wilcoxon = sign test = the floor, the worst leave-one-out result is automatically 2/2^19, and the paired-t p ≈ 1e-24 is meaningless. The exact DP test adds no resolution here.
- **n2. The bootstrap reuses the same resampling for every contrast.** It reseeds with 20261128 each time, so every contrast gets identical resample indices. Percentile CIs at n = 20 also under-cover.
- **n3.** `pratt_method` is the script's guess, not read from scipy's result.
- **n4. E_- and E_+ bodies of the same arm and seed start identical.** The body RNG has no group tag. That's fine for pairing; just don't call them independent.
- **n5. "Zero backprop" is a misleading description.** EP here gives the exact gradient (cos = 1.000000 against finite differences), so this is exact gradient descent through an equilibrium. Say that.
- **n6. Two "integrity" numbers are true by construction.** `max_eval_res < 1e-7` holds by the convergence rule. The polish check covers only the last 39 fixed-temperature steps.
- **n7. The AdvNoise result was fixed by the choice of η.** η = 0.85 sits between √2/2 and 1, and the 18/2 split equals the number of fully faithful seeds.
- **n8. Smaller oddities:**
  - "L = 2" for 1-hop pairs collides with Part C's depth L.
  - `blind_hyp_choice` is i.i.d., not balanced.
  - The noise "pairing" across arms is nominal: same 16-vector, different channel layout.
  - In Part A, the hypothesis-to-goal link is only a label, so "spatial/relational ambiguity" is a name, not a mechanism.

---

## What holds up

- **The statistics code is correct, and the adjusted p-values reproduce:**
  - The DP Wilcoxon and its brute-force unit test in `create_prereg_lock` are correct.
  - Holm: 4 × 1.907e-6 = 7.63e-6.
  - BH: 1.907e-6 × 17/14 = 2.316e-6, with 14 ties at the floor.
  - BY: BH × H₁₇ (3.4396).
- **The ten digests match** across `PREREG_LOCK.json`, `audit_extract.json` and report §9.
- **The design is sound where it matters:** dev and fresh seeds are disjoint, and the arms share the same split, episodes and noise draws.
- **AQ1, AQ2 and AQ3 have proper nulls,** so their rejections stand as tests, just with a narrower meaning.

## Read-only checks to close the open items

1. Run `shasum -a 256` on the 9 locked and output files. `REPORT.md` should come out as `e87fe70b…`, matching `provenance_check.log`.
2. Run `grep -nE '\bassert\b' *.py`, including `dev_sweep_d415.py`.
3. Run `grep -nE '\b7(0[1-9]|1[0-9]|20)\b' proto_dev_d415.py dev_sweep_d415.py` and `git log --follow PREREG_LOCK.json` to look for fresh-seed exposure.
4. In `results_d415.json`, read the per-channel `center_trace` for `E_minus__Sp2_ch2` seeds 702 and 705 to confirm M5.
5. For each cited Lean theorem, run `lake build` and `#print axioms`, then compare its statement and normalization with the code's inequality.

## Needed for a resubmission

Under a new lock on new seeds (e.g. 721–740):
- an untrained (sweep 0) arm and an R-shuffled arm
- AQ4 restated per C1
- an SO8_ch2 arm (M6)
- rescoring with an oracle ID and an oracle plan (M7)
- a noise level that actually stresses ID (M3)
- results split by held-in vs held-out pairs (M4)
- all-channel lift reporting (M5)

---

## VERDICT: REVISE_AND_RESUBMIT

AQ4, as specified, can't support its own claim (C1), and several headline framings go beyond the data (M2–M8).

There is a shorter path:
- **What it takes:** a text-only revision that withdraws AQ4 as confirmatory and corrects M2–M8 and m1–m3.
- **What it would earn:** a **CONDITIONAL_PASS** for AQ1–AQ3, which still reject under Holm with m = 4.

Keeping the claims as currently worded (four confirmed capabilities, "spinor" advantage, verification of the Lean horizon) requires the new locked cohort.