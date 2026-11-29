# Referee report: d411_delayed_temporal_credit (`LM-TEMPORAL-CREDIT`)

**Verdict: PASS-WITH-REPAIRS, with conditions.** The statistics check out and the effects are large. The pre-registered rule does produce `TEMPORAL CREDIT CONFIRMED`. Two provenance problems block acceptance until they are fixed (C1, C2). The claim wording goes well beyond what the four primary contrasts can show (M1–M6, M9). If C2 can't be reconciled from logs, seeds 601–620 lose confirmatory status. The cheapest clean fix is a replication on new seeds under a lock that covers all the code.

| Rung | Verdict | What is actually established |
|---|---|---|
| TEMPORAL-1 | PASS (narrow) | The centered two-phase EP contrast matches finite-difference gradients of both `C_a` and `log P(a\|θ*)`. This holds on random-init bodies, at tol 1e-11, T=0.55, action 1 only. Two of the five sub-checks are tautologies (M5). |
| TEMPORAL-2 | PASS-WITH-REPAIRS | A commit-gated per-bond trace carries the commit-time score gradient across a gap where the fast state keeps no memory. But the primary controls are mostly "no learning" arms, and the delay only scales the learning rate down. |
| TEMPORAL-3 | Pre-registered TC3 passes; the "composition" claim is **not established** | A linear TD critic on the Hop-2 observation, plus the trace, gives Hop-1 credit. The successor structure itself is never isolated. |

---

## Checked by hand: what holds up

- **Physics.** The settle gradient `g_i = s_i(Wc)_i − c_i(Ws)_i + α s_i` matches dE/dθ ✓.
  - With codes at ±π/2, `cos ψ ≡ 0`, so `dc ≡ 0` and `|ds| ≤ 2`. That makes the `2|β|` Gershgorin term a valid bound, and `dt = 0.9/L` is stable ✓.
- **Sign and scale of the centered EP contrast.** `∇_W log P(a) = −(1/T)∇_W[C_a − Σ_b p̄_b C_b]` with p̄ frozen, which is exact at the free point.
  - For a tied bond, `∂E/∂W_ij = −cos(θ_i−θ_j)`, so `ξ = (cos⁺ − cos⁻)/(2βT)` ✓.
  - The finite-difference check perturbs both `W_ij` and `W_ji` ✓.
- **Parameter counts.** `P_BODY = 72+48+24 = 144` ✓, `P_BPTT = 72+36+6+24+6 = 144` ✓, `P_SR = 156` ✓.
- **Task B design.**
  - Every column of the transition table is a permutation, so any cue-blind u₁ (pure or mixed) gets exactly 50% viability ✓.
  - On the m₁ sign patterns, the tetrahedron codes plus the constant Hop-2 channels form a 4×4 Hadamard, so viable vs trap is linearly separable in z ✓.
  - The Hop-2 target map is a bijection, and chance is 0.125 ✓.
- **Locality and causality in the EP arms.**
  - No reverse traversal and no trajectory tape.
  - `r_true` is computed at commit but only consumed at the outcome slot.
  - `x0`, `m1` and the targets are touched only by environment lines.
  - The same random numbers are shared across arms (W0, `u_act`, `hop2_noise`) ✓.
- **Statistics.**
  - The DP is correct: numpy buffers the overlapping in-place slices, and there is a brute-force self-check.
  - Holm: 4×1.907e-6 = 7.63e-6 ✓. BH: 1.907e-6×23/14 = 3.13e-6 ✓. BY: ×H₂₃ (3.734) = 1.17e-5 ✓.
  - I recomputed S6 from the per-seed table: W⁻ = 36 (ranks 1+2+15+18), with tied 0.235 midranks ✓. Sign test 2×4048/2¹⁸ = 0.03088 ✓.
  - TC1 mean = 12.695/20 = 0.63475 ✓, and the t half-width 2.093×0.03043 ✓.
  - All 23 secondary means equal the arm-mean differences ✓. TC4 = mean(S16, S17, S18) ✓.
- **Asserts.** No bare `assert` anywhere in the pasted code ✓.
- **Good design choices:**
  - TC2 is a magnitude-matched null (update norm 0.019 vs 0.025).
  - The null results for S3 and Δ=32 are reported honestly.
  - BPTT is labelled non-physical, and non-convergence rates are disclosed.

---

## [Critical]

**C1: The Lock v1 → v2 amendment is undisclosed, and "bit-identical" can't be verified.**
- **What REPORT.md omits.** It shows "Locked 09:05:32 → Started 09:05:32". It says nothing about:
  - the earlier lock,
  - the aborted run on the same confirmatory seeds,
  - the post-lock edit to a gate instrument.
  
  Under the program's frozen-instruments rule, that edit is a protocol deviation and must be disclosed.
- **The change itself is acceptable, provided it can be verified.** In the v2 code the 10-step probe draws no RNG and is not part of `passed`. The arms run on their own RNG streams, so the change can't affect any arm or the gate.
- **The supporting evidence probably no longer exists:**
  - `create_prereg_lock()` overwrites `PREREG_LOCK.json`, and the study directory is untracked in git. The v1 lock, and with it the claim that four hashes were unchanged, may be gone.
  - `run_fresh()` writes results only at the very end, so v1 left no per-seed record. "Bit-identical" can only mean the printed console fields.
  - `ho_acc` and `joint_acc` are k/200, so the 3-decimal print is exact for them. `hop1` printed at `.2f` is not exact. Nothing else was printed.
- **A decision point to disclose.** Seed 601's results (TC1 +0.815, TC3 +0.930) were on screen before the choice was made to amend rather than declare the run failed.
- **Repair.**
  - Add a programmatic "Protocol Deviations" section, driven by a hashed `AMENDMENT_v1_v2.json`.
  - Include: the archived v1 engine (`eeba4a…`), a unified diff, the v1 lock or its printed hash table, and the v1 console log with the traceback.
  - State plainly that the 601/602 outcomes were seen before the amendment.
  - Reword "bit-identical" to "identical on the printed fields", unless a full v1 record exists.

**C2: The disclosed timeline looks infeasible.**
- **The arithmetic.** From v1 lock (09:02:58) to v2 lock (09:05:32) is **154 s**. That window has to hold:
  - the BPTT gradcheck,
  - two complete seeds,
  - the abort at seed 603,
  - diagnosis, the 9-line edit, and the re-lock.
  
  v2 averaged 1834.8/20 ≈ **92 s per seed**, so two seeds alone should take about 183 s.
- **The check.** Add `per_seed["601"].elapsed_sec` and `per_seed["602"].elapsed_sec` from the results file. Subtract the JIT recompile in 601, which the engine edit likely forced. If the sum is ≳140 s, the sequence couldn't have happened as stated.
- **Repair.** Produce the timestamped v1 log. If it doesn't reconcile, treat 601–620 as exploratory and run a confirmatory replication on seeds 621–640 under Lock v3 (about 31 min on one core). I'd recommend that replication either way, because it settles C1 and C2.

---

## [Major]

**M1: Three of the four primary contrasts are against arms that don't learn.**
- **`EP_Elig_TraceZero`.** Zeroing the trace at mid-delay erases the only trace before the only update. Its update norm is exactly 0.00000. The arm is just the init body shrunk by 0.9995¹⁶⁰⁰ = 0.449. So TC4 means "EP_Elig vs frozen init", and despite its name it tests no scaling at all.
- **`EP_NoElig`.**
  - It is not τ_e = 0, which would give zero updates.
  - Instead it credits `a_f = argmax` at the blank-slot equilibrium. That action is roughly cue-independent and is not the committed a₀.
  - Its update norm is 21× smaller than EP_Elig's (0.00117 vs 0.0247).
  - Seed by seed it roughly tracks TraceZero: 610 at 0.380/0.380, 620 at 0.015/0.020, 613 at 0.415/0.405.
  - It would credit the wrong action even if passive carry existed.
- **So TC1, TC3 and TC4 all say "learning beats not learning".** Only TC2 is an informative null.
- **Repair.**
  - Reword the TC1, TC3 and TC4 descriptions.
  - Add `NoElig_a0`: the contrast for the committed a₀, taken at the outcome-slot state.
  - Add a norm-matched NoElig.
  - Add a mid-delay trace-scaling dose–response, κ ∈ {0, .25, .5, 1}, with a prediction that accuracy is monotone in κ.
  - Add an EP_Elig arm with immediate reward (Δ=0) as the ceiling for this mechanism.

**M2: By construction, the delay is not a learning problem for the trace.**
- **How the gating works.** `g_commit` writes the trace only at commit slots chosen by the harness, and distractor settles never touch it. The harness is supplying a decision clock. That is an event oracle, not a state-ID oracle, but "distractor-overwritten" applies only to the fast phases, never to the credit store.
- **Consequence for Task A.** EP_Elig at delay Δ is exactly REINFORCE at Δ=0 with learning rate `lr·γ_e^Δ`.
- **The Δ=32 "physical failure boundary" is a hyperparameter artifact.**
  - At Δ=32 the per-episode update is about 0.0247×0.75²⁸ ≈ 8e-6.
  - Over the run, `W_DECAY` shrinks W by 0.45.
  - The dev sweep picked γ_e = 0.75, the lowest value on the grid. That fits γ acting as a learning-rate knob.
- **Repair.**
  - Disclose `g_commit` as a decision-timing input.
  - Add an ungated arm that samples and latches on every settle. That is the real test of distractor interference.
  - Add γ_e = 1.0 (prediction: flat delay curve) and γ_e = 0.9 (prediction: the boundary moves out about 2.7×).
  - Rename the boundary to "trace-attenuation boundary".

**M3: Passive-carry erasure is measured on the wrong body, and probably for the wrong reason.**
- **Wrong body.** `measure_passive_carry_erasure` builds its own random W (`seed*31337+5`). That is not any arm's trained W, and not even the shared W0.
- **Likely wrong reason.** With α = 0.95 and W std 0.18, the blank-input settle probably has a single attractor. That alone wipes memory, distractors or not; even Δ=2 (one distractor) is already at chance.
- **Missing number.** `tdelta_phasor_std` is computed but never reported.
- **Repair.** Run the probe on the trained final W of EP_NoElig and EP_Elig. Add Δ=1 (no distractors). Report `tdelta_phasor_std`.

**M4: TEMPORAL-3 "composition" is never isolated.**
- **TC3 compares against the NoElig strawman.**
  - Plain EP_Elig, with no SR at all, already reaches 0.689 joint accuracy (S7: +0.54 over NoElig).
  - SR − Elig is only +0.113 (BH q 0.032, but BY q 0.12).
  - The matched-γ version is +0.150 (BY 0.035).
- **The successor matrix may not matter.** If M_sr is frozen at the identity:
  - V(z) = w_r·z, with w_r → 0 on z₁ and w_r → E[r|z₂] on z₂.
  - So δ₁ ≈ γ_sr·E[r|z₂], which is still the right direction of Hop-1 credit.
  - M only adds the Hop-1 baseline γE[V(z₂)|z₁].
- **There is an unmatched Hop-1 step size.**
  - EP_Elig's Hop-1 trace is scaled by 0.75¹⁰ = 0.056 at the outcome; times lr 0.03 that is 0.0017.
  - EP_SR's is scaled by 0.8⁵ = 0.328 at Hop-2 arrival; times lr 0.02 that is 0.0066, about 3.9× larger.
  - The long task widens the gap (0.75¹⁸ = 0.0056 vs 0.8⁹ = 0.134).
  - This alone could explain the Hop-1 viability gap (0.903 vs 0.785) and the larger S11 result.
- **Repair.**
  - Add `EP_TD_noSR` (M frozen at I).
  - Add an SR arm whose critic is trained on shuffled rewards, as a parameter-matched null.
  - Add EP_Elig with γ_e = 1.
  - Make the TEMPORAL-3 contrasts SR − TD_noSR and SR − Elig with matched Hop-1 step.

**M5: Three "verifications" are tautologies.**
- **`reval_sign_flip_exact`.** Yes, linearity guarantees it, bit for bit: `(zMᵀ)(−w) = −(zMᵀ)w` in IEEE arithmetic, for any M and w, including an untrained M = I. So "20/20 seeds" carries no information.
  - The docstring describes flipping viable/trap values; the code negates all of w_r.
  - A real test: freeze M, retrain w_r on Hop-2 states with flipped outcomes, and check whether the Hop-1 ranking flips with no new Hop-1 experience. Compare with a model-free critic `u·z₁`, which can't do that.
- **Sign-mutation null.** Swapping ±β reuses the same two settles, so the mutated contrast is identically −ξ. The extract confirms it: max_sign_mut = −0.9999999788686419 = −min_cos_score.
  - Replace it with discriminating mutations: an uncentered contrast (drop p̄), the wrong action, or permuted bonds.
- **Lean check.** symPart(sin) = 0 only tests that sin is odd. It never touches ξ or the update path, and ξ is symmetric by construction (one scalar per bond).
  - `DelayedSuccessorEligibility.lean` wasn't supplied, so I couldn't check the theorem's statement.
  - Push a sin-based trace through the symmetrizing update and show the result is zero, where a cos-based trace is not. Or drop the check from the gate.

**M6: EP_SR's organ doesn't match the "pure physics / zero tape" wording.**
- **A latched cue copy.** `z1` / `z_latched` is an exact 12-float digital copy of the commit-slot input, held across the gap. That is precisely the cue information M3 says is erased.
- **A harness-segmented critic.**
  - The TD update fires exactly at Hop-2 arrival.
  - M_sr learns z₁ → z₂ and skips the distractors entirely, so the critic never sees Δ₁.
- **Unmatched capacity.** 300 parameters vs 145, even though M's effective degrees of freedom for V are only 12.
- **Unmatched dissipation.** `_apply_bond_update_nb` runs twice per Task-B episode for EP_SR. Decay is applied 6000× (0.9995⁶⁰⁰⁰ = 0.050) vs 3000× for the other arms (0.223).
- **Repair.**
  - Reword as "oscillator body + digital three-factor controller (per-bond trace, input latch, linear critic)". The program allows a digital controller; just say so.
  - Apply decay once per episode, or report the difference.

**M7: Gaps in what the lock covers.**
- **The analysis code is unlocked.** `generate_report.py` is not in `LOCKED_FILES`. I checked that the primary verdict code matches the locked prose, but LOO, BH/BY and the secondary list are unlocked.
- **The dev sweep isn't tied to an engine.** `dev_sweep_d411.json` records no engine hash.
- **Stale docstrings suggest the body changed after calibration.** They say N=18, N_HID=8, α=0.25, 138 bonds, "W_in,in=0 full", and "BPTT=138".
- **Repair.**
  - Check that `dev_sweep_d411.json` → `arm_param_counts.EP_Elig.body_params == 144`.
  - Re-run the dev sweep under the v2 engine and diff the trial scores. Only timestamps and the short-probe fields should differ.
  - Lock `generate_report.py` in v3.

**M8: The TEMPORAL-1 gate is a crash, and its scope is narrow.**
- **The design flaw.** `_require(passed)` raises, so every saved record has `pass=True` by construction.
  - The pre-registered branch "FALSIFIED if TEMPORAL-1 fails" can never be reached.
  - Any failure forces an amendment, which is exactly how v1 → v2 happened.
  - The report hardcodes "PASS (20/20)" in its rows.
- **The scope.**
  - Random init only, never a trained W.
  - T = 0.55, while production uses 0.5.
  - `action_idx = 1` only.
  - tol 1e-11, while production uses tol 1e-5 with a 1200-step cap and 2.2–4.0% of settles not converging. The 10-step probe shows unconverged EP drops to cos 0.861.
  - Before the lock, the gate was run on one dev seed only.
- **Repair.**
  - Record failures instead of raising.
  - Run the gradcheck on each arm's trained W, at production tolerance and temperature, for all four actions.
  - Bound the non-convergence impact by re-running a few seeds with `max_steps = 5000`.

**M9: BPTT_Ref is a reference, not an upper bound.**
- **Task A.** Once r is known, the policy gradient at t=0 needs no backprop through time. Reverse traversal only trains the terminal-value representation.
- **Task B.** Hop-1 credit is the Monte Carlo final reward with a learned baseline, which is the same information EP_Elig has.
- **So S4 (+0.122) and S8 (+0.191) measure architecture, not the cost of forward-only credit.** The differences are: a softmax head, a state-dependent baseline, gradient clipping, and a learning rate at the grid edge.
- **Repair.** Say "non-physical reference", drop "ceiling gap", and add EP_Elig at Δ=0.

---

## [Minor]

- **m1: Stale or wrong docstrings.**
  - The engine header; "all 138 bonds" in the gradcheck.
  - Task B Gap-2 and outcome indices are off by one. The code runs Δ₂ distractors and puts the outcome at t = Δ₁+Δ₂+2.
  - The Task B return docstring lists 11 items, but 13 are returned.
  - The `hop2_cond` comment says "independently of Hop 1", but the value is conditional on Hop 1.
  - EP_NoElig is described as "τ_e = 0".
- **m2: Wrong denominators.** Zeros are dropped, so S3/S4 use 2¹⁷, S6 uses 2¹⁸, and S6b/S11/S11b/S20 use 2¹⁹. The column header and the lock text both say "2²⁰".
- **m3: The LOO check is vacuous.** With all 20 differences positive, every 19-seed subset hits the floor p, so "20/20 stable" is guaranteed.
- **m4: Unregistered or unrun analyses.**
  - The BH/BY family, LOO and BY were never pre-specified.
  - The registered passive-probe contrasts at Δ=2 and 6 were never tested.
  - The registered SR revaluation analysis was never tested.
- **m5: Wilcoxon is not exact.** scipy's "exact" Wilcoxon falls back to a normal approximation when there are ties (8.8e-5 vs the DP's 1.9e-6). The report should say so.
- **m6: Evaluation differs from training.**
  - Task A evaluation has no distractors or blank slot; Task B evaluation has no Gap-2 or outcome slot.
  - Each commit settle starts from the previous episode's equilibrium, so results depend on episode order.
  - The held-out sets are new noise draws around the same 8 (or 4) prototypes, not novel cues. Accuracies are quantized by cue (0.750 = 6/8, 0.875 = 7/8).
- **m7: A dropped seed.** ShufElig `hop2_cond` has n = 19 (one NaN seed), and the REPORT table drops it silently.
- **m8: The grid doesn't bracket the optima.** γ_e = 0.75, SR lr = 0.02 and BPTT lr = 0.05 were all selected at a grid edge.
- **m9: Weak determinism checks.**
  - The snapshots' `prereg_lock_sha256` is never checked against the current lock.
  - `-O` only shows the code doesn't depend on asserts; the numba code is unaffected by it anyway.
- **m10: A weak disjointness check.** It only compares the first 10×10 episodes. The separate RNG streams guarantee disjointness anyway.
- **m11: Agent and environment are interleaved.** They share each njit function. Splitting them would make the no-peeking guarantee checkable mechanically.
- **m12: Small mismatches between lock text and code.**
  - The gate code includes `cos_prod ≥ 0.99`, but the lock text doesn't mention it.
  - TC1's name includes "TEMPORAL-1 Gradcheck", but the contrast doesn't.

---

## Repairs, in priority order

1. **Lock v3 and replicate on seeds 621–640.** The lock should hash `generate_report.py` and record gate failures instead of raising. This resolves C1, C2, M7 and M8.
2. **Rewrite REPORT.md.** Add Protocol Deviations and Limitations sections, and reword per M1–M6 and M9.
3. **Add the missing arms and probes**, as secondaries in v3 or as their own pre-registered study:
   - `NoElig_a0`, a norm-matched NoElig, and the κ dose–response;
   - an ungated eligibility arm, and γ_e ∈ {0.9, 1.0};
   - `EP_TD_noSR`, a shuffled-critic SR arm, and an EP_Elig Δ=0 ceiling;
   - the erasure probe on trained W, plus Δ=1.
4. **Replace the three tautological checks** (M5) with discriminating ones.
5. **Fix the minor items.**

I made no changes and wrote no plan file: this session has no file-write or plan-exit tool. Items that need artifacts I wasn't given are left as checks for you: the v1 files, the dev JSON, the per-seed `elapsed_sec`, and the Lean file.
