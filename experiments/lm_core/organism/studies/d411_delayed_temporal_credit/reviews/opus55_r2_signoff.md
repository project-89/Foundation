# Round-2 sign-off: d411 v3 (`LM-TEMPORAL-CREDIT`)

**Verdict: SIGN-OFF PASS.** The v3 confirmatory record is clean, and its pre-registered verdict, **`FALSIFIED`**, stands.

- **What this sign-off covers:** provenance, obedience to the locked verdict rule, and arithmetic.
- **What it doesn't cover:** the REPORT's interpretation, because it has none. Section 4 lists the gaps that need an unlocked addendum.
- **Unresolved Round-1 items:** M5(c), M7, and parts of M1 and m11 are still open. None of them can change a number or the verdict.

## 1. What I checked by hand

- **Hash chain.**
  - The 7 locked digests, the lock and the results agree across `PREREG_LOCK.json`, `audit_extract.disk_hashes`, `provenance_check.log` and the REPORT manifest.
  - `dev_sweep_d411.py` and `dev_sweep_d411.json` are unchanged since v1. The tasks file, the engine and the runner all changed.
  - I can't recompute digests here (no shell), and the pasted text may not be byte-exact.
- **Timeline.** Lock 10:04:10 → start 10:04:11 → end 10:44:16 is 2405 s, which matches `total_elapsed`. `locked_at` is stamped after the dev-101 parity runs, so the 1 s gap is consistent.
- **Verdict logic.**
  - Both `CONFIRMED` and `PARTIAL` require `t1_init.gate_pass`, i.e. 20/20.
  - 19/20 therefore gives `FALSIFIED`, which matches the locked rule.
- **Statistics.** I found no arithmetic errors.
  - I recomputed all 4 primary and 40 secondary means from the arm means.
  - From the per-seed table I recomputed TC1, TC3, S13 (n_pos/n_nz 6/19, sum −0.50) and S16 (9/20, sum −0.23).
  - Holm: 4×1.907e-6 = 7.63e-6 ✓.
  - BH: 22 contrasts are tied at the floor, so 1.907e-6×40/22 = 3.468e-6 ✓. S21 gives ×40/30 = 0.01490 ✓. The tail is monotone up to 0.8194 ✓.
  - BY: multiplying by H₄₀ = 4.2785 gives 1.484e-5 ✓.
  - S2's 22/2²⁰: I enumerated the rank subsets with sum ≤ 5.5 and got 11 one-sided ✓.
  - S20 uses n = 19 over 2¹⁹ ✓.
  - Wilcoxon's exact/approx switch tracks ties correctly (TC2 has 0.715 twice) ✓.

## 2. TEMPORAL-1 and the verdict

**What the extract establishes.**
- **Only seed 627 failed.** The pass, cost and score counts are all 19/20, so it is the same seed in each.
- **It failed on magnitude, not direction.** Every seed clears cos ≥ 0.9999 (worst cases 0.9999949 for score, 0.9999977 for cost).
- **627's error sizes.** Since 627 is the only failing seed, the maximum relative errors are its own: 9.28e-3 for the score and 1.04e-2 for the cost.
- **627's cosine.** This is only bounded at ≥ 0.9999949. It isn't actually known.
- **The plain cost check failed as well.** So the error lies in the basic EP-vs-FD comparison, not in the centering or the Boltzmann score.
- **Shape of the error.** cos ≈ 1 with rel ≈ 1% means a norm mismatch of about 0.9% with the direction preserved.

**What it doesn't establish: "slow mode".** That explanation is plausible.
- A soft Hessian direction inflates the finite-β bias.
- At dt ≈ 0.15, 25,000 steps can't reach 1e-11 if λ_min ≲ 7e-3.

But 627's per-seed record (`free_settle_steps`, convergence flags, per-action rel) isn't in what you sent. The gate code also requires `free_conv` and `nudged_conv_all`. Those two criteria are missing from the locked prose, and 627 may have failed them too.

**Interpretation.**
- **What is actually falsified** is "β = 0.002 matches FD to 1e-3 on every body". Neither the O(β²) identity nor TC1–TC4 is falsified.
- **The record still reads `FALSIFIED`.** The locked rule works at the claim level.
- **No re-run.** Re-running 621–640 with a relaxed gate is ruled out by your own rules: frozen instruments, and controls before claims.

**Part of this is on Round 1.** I asked for a wider scope (4 actions, T = 0.5, trained W) and a reachable FALSIFIED branch. I never questioned whether one body's magnitude tolerance should veto a claim whose primary evidence is empirical. The wider gate found an edge case on first contact, which is what a gate is for. A rule that lets instrument precision veto the claim is still a design defect that v4 should fix.

## 3. Round-1 findings

| Item | Status | Notes |
|---|---|---|
| C1 | Resolved by replication | The forensic record is still incomplete: no unified diff, no archived v1 engine. `v1_aborted_run.log` is cited but was neither supplied nor hashed. This is moot for v3. |
| C2 | Resolved | 65.2 + 52.7 = 117.9 s, under the 140 s threshold I set. That leaves about 1 s for the BPTT gradcheck plus seed 603's FD, and 35 s from abort to re-lock. Tight but feasible for an agent. v2's seed 601 is 18.7 s slower, about the JIT recompile I predicted. The source of the 09:04:57 abort time isn't given (the log has no timestamp). |
| M1 | Mostly | `NoElig_a0` sits at chance (0.263), so passive carry fails even when the correct action is credited. κ and Δ = 0 were added. A norm-matched NoElig wasn't run; TC2 covers magnitude. TC4 is still compared against an arm whose update norm is exactly 0, and the prose doesn't say so. |
| M2 | Resolved | `g_commit` is disclosed, the ungated arm was added, γ_e ∈ {0.9, 1.0} were run, and the boundary was renamed. |
| M3 | Resolved | The probe now runs on trained W, includes Δ = 1, and reports `tdelta_phasor_std`. |
| M4 | Arms resolved; interpretation missing | Every isolating arm was run. M_SR comes out null on performance, and the REPORT never says so (N3). |
| M5(a) | Resolved, with caveats | A real test, but at the critic level only (N4). |
| M5(b) | Resolved | The mutations discriminate: uncentered 0.73, wrong action −0.03, permuted bonds +0.04. |
| M5(c) | **Not resolved** | `0.5·(D + Dᵀ)` of a matrix built as `[i,j] = s`, `[j,i] = −s` is exactly 0 in IEEE arithmetic for any θ. It also never touches `_apply_bond_update_nb`, which stores one scalar per bond. **This was my Round-1 suggestion, and it was wrong.** The property holds by construction. Relabel it as structural and take it out of the gate. |
| M6 | Resolved | The framing was rewritten and decay now runs once per episode. Minor gap: the Hop-2 TD event's timing comes from the harness, and this isn't stated. |
| M7 | Partial | `generate_report.py` is locked and the body_params check passes. The dev sweep was not re-run under the current engine and records no engine hash. The dev-101 parity numbers have nothing to be compared against. The tasks file changed after v1 and no diff was shown. |
| M8 | Resolved | The gate no longer crashes. It covers 4 actions, T = 0.5 and trained W, and the max_steps sensitivity was run. The convergence criteria are missing from the locked prose. |
| M9 | Resolved | |
| m1–m12 | Mostly | m2, m3, m4, m5, m7 and m9 are fixed. Still open: the tasks docstring still says "Distractor-Overwritten" (m1); the Task B evaluation difference is undisclosed (m6); m8 is disclosed only as hardcoded text; m10 covers Task A only; m11 added comments only. |

## 4. New defects and overclaims

- **N1 (design).** A per-body magnitude tolerance vetoes the whole claim. For v4:
  - Give each rung its own verdict.
  - Test the identity itself: rel should shrink ∝ β² across β ∈ {0.004, 0.002, 0.001}, rather than being checked at a single β.
- **N2 (major, uninterpreted): `max_steps = 5000` moves individual seeds a lot.**
  - Task B EP_SR goes 0.925→0.635, 0.985→0.880 and 0.955→0.980.
  - Task A goes 0.875→0.780.
  - TC1–TC4 are safe: their effects are 0.57–0.68 and the controls sit near chance.
  - The arm-vs-arm nulls of 0.01–0.04 (S13–S16, S23, S24) fall well inside this numerical sensitivity. Read them as "no detectable difference", not as equivalence.
  - All results describe the system with settles capped at 1200 steps.
- **N3 (major): the REPORT has no interpretation.**
  - The verdict trigger appears only as a FAIL cell in the per-seed table.
  - §9.2 item 3 lists S13, S16, S23 and S24 as what the M_SR isolation "rests on", without saying that all four are null. A reader would infer support the data don't give.
- **N4: S26 and S27 are effectively one-sample tests.**
  - **Both comparators are structural zeros.** ΔV_MF ≡ 0 because `w_mf` is never touched, and ΔV_noSR ≈ 0 because the probe explicitly trains w·z₁ → 0.
  - **So both contrasts just test ΔV_SR < 0.** That is still a genuine test: it needs M z₁ to carry a policy-weighted z₂ component, and with M = I the shift is about 0.
  - **The test is critic-level, though.** The policy lives in W. A TD critic with M = I gets revalued Hop-1 credit as soon as it sees z₂ again.
  - **That explains the pattern:** M_SR "uniquely dominates" S26/S27 and ties S13/S23.
- **N5: some report labels are hardcoded.**
  - "Discriminating" is computed from means, not from the per-seed maximum.
  - The same 19/20 is labelled "PARTIAL" in one place and "FAIL" in another.
  - "Zero post-lock edits", and the grid-edge note.
- **N6: two results never reach the REPORT.**
  - The trained-W gradcheck's overall result is 18/20 (one score failure and one prod failure, on different seeds). It appears only in the extract.
  - Seed 627's full record appears nowhere.
- **N7 (process): v1's vulnerability is still there.**
  - `create_prereg_lock` overwrites the existing lock.
  - Results are written only at the end of the run.
  - The study directory is untracked (`?? ./`).

  An aborted earlier v3 attempt would therefore leave no trace. Nothing suggests one happened, and re-locking in order to obtain FALSIFIED would make no sense, but the chain is self-attested. Fix for the future:
  - refuse to overwrite an existing lock;
  - append a line per seed as each finishes;
  - commit the lock before the run starts.
- **N8: minor accuracy items.**
  - **ShufElig/ShufCritic are a lag, not a shuffle.** They read `(ptr+11)%16`, which is the outcome from 5 episodes back. It's still a valid null, but rename it.
  - **"Ungated" doesn't write every settle.** It skips the blank outcome settle, although the docstring says every settle.
  - **"Flattening at γ = 1" rests on two points:** Δ = 0 at 0.854 and Δ = 32 at 0.860.
  - **S4 compares different initial bodies.** W0 is drawn from an RNG keyed on Δ, so Δ = 0 and Δ = 4 share the architecture but not the body.
  - **The trained-W gradcheck uses a random `phi_in`** rather than a task cue.
  - **Two cited files aren't hashed:** `results_d411_v2_*.json` and the v1 log.

## 5. Rung by rung

**TEMPORAL-1: the pre-registered gate failed (19/20).**
- **Direction is established.** The minimum cos is ≥ 0.999995 across 20 random bodies × 4 actions, and ≥ 0.9999993 on trained bodies.
- **Magnitude is within 1e-3 on most bodies:** 19/20 random-init and 19/20 trained.
- **At production settings** (tol 1e-5, 1200 steps), cos ≥ 0.99 on 20/20 random-init bodies and 19/20 trained ones.
- **The mutation checks discriminate.**
- **Still open:** why 627 shows a ~1% magnitude error, and whether that error scales as β².
- **The Lean check carries no evidential weight.** I still haven't seen the statement of the theorem in `DelayedSuccessorEligibility.lean`.

**TEMPORAL-2: 4/4 primaries, but nothing is confirmed under this lock.**
- **Observed effects:**
  - A commit-gated trace learns cue → action from a delayed outcome.
  - The fast state is erased. On the trained Elig body the probe is at chance after a single distractor. The trained NoElig body is monostable at the blank slot (std 5e-5), because its W has decayed to about 0.45× its initial value.
  - Both passive-carry controls sit at chance.
  - The magnitude-matched misaligned null sits at chance (TC2).
  - The commit gate is worth +0.20 (S2), yet an ungated trace still learns: 0.647, +0.37 over NoElig (S3).
- **The delay cost is pure trace attenuation.** Accuracy tracks γ_e^Δ alone, whatever Δ is:

  | γ_e^Δ | Condition | Accuracy |
  |---|---|---|
  | 1 | Δ = 0 | 0.854 |
  | 1 | Δ = 32, γ_e = 1 | 0.860 |
  | 0.56 | Δ = 2 | 0.863 |
  | 0.32 | Δ = 4 | 0.846 |
  | 0.18 | Δ = 6 | 0.831 |
  | 0.034 | Δ = 32, γ_e = 0.9 | 0.816 |
  | 0.010 | Δ = 16 | 0.676 |
  | 1e-4 | Δ = 32 | 0.245 |

  Δ = 4 vs Δ = 0 is null (S4). So the gated trace solves the delay by construction: Δ only scales the update against `W_DECAY`. At Δ = 32 the update is about 7e-6, against roughly 9e-4 of decay.
- **Still open:**
  - A self-timed commit gate, which is the real temporal-credit problem.
  - A norm-matched NoElig arm.
  - TC4 is still compared against an arm that makes zero updates.

**TEMPORAL-3.**
- **Established:** forward-only two-hop credit beats the magnitude-matched nulls (S12 +0.670, S11 +0.682). Hop-1 viability is 0.93 vs 0.49.
- **Three other arms do just as well:**
  - the plain trace (S14 −0.035, not significant);
  - a TD critic with M = I (S13 −0.025; S23 +0.012);
  - a zero-decay trace (S16 −0.012; S24 +0.016).
- **The long-span EP_Elig deficit is Hop-1 attenuation.** S21 is +0.144, with a Hop-1 trace scale of 0.75¹⁸ ≈ 0.006. Setting γ_e = 1 closes the gap, and Hop-1 viability rises from 0.70 to 0.91.
- **The learned M_SR supports critic-level revaluation** (19/20 seeds flip).
- **Not established: that successor structure contributes to credit or behaviour here.**
  - Task B doesn't require composition: one joint trace solves it.
  - v2's SR − Elig (+0.113; BH 0.032, BY 0.12) did not replicate: −0.035 here, with new seeds and once-per-episode decay.
- **Open:** a task, or a policy that reads action-conditioned successor values, where M_SR is necessary. Otherwise rename the rung "two-hop forward credit".

## 6. Next steps

1. **Leave every locked file and `REPORT.md` byte-identical.** Commit the study directory as it stands (your call).
2. **Add an unlocked, dated addendum** covering:
   - the trigger in prose, plus 627's full record;
   - N2, N3, N4 and N6;
   - the M5(c) relabel;
   - the M7 status.
3. **Diagnose 627 as an exploratory analysis, clearly labelled.** It can't change the verdict:
   - β ∈ {0.0005 … 0.004};
   - ε ∈ {1e-7, 1e-6, 1e-5};
   - step cap 25k vs 200k;
   - λ_min of the Hessian at θ*.
4. **Registry entry:** `LM-TEMPORAL-CREDIT = FALSIFIED` (v3, TEMPORAL-1 gate on seed 627; TC1–TC4 4/4). Don't upgrade any rung from this cohort.
5. **For v4, use new seeds 641–660** and disclose 627 as the motivation:
   - verdicts per rung, and the β-scaling criterion;
   - the lock and logging fixes from N7;
   - a dev sweep re-run under the current engine, with its hash recorded.
6. **Add two new tests to v4:**
   - **A delay-equivalence test.** Prediction: EP_Elig at Δ = 0 with lr × 0.010 should give about 0.68.
   - **A TEMPORAL-3 primary that needs M_SR,** or else the narrower rung name.

I made no changes and wrote no files: plan mode is on, and this session has no file-write or plan-exit tool. To finish checking by hand I would still need:
- seed 627's gradcheck record from `results_d411.json`;
- the v2→v3 diff of `temporal_credit_tasks.py`;
- `v1_aborted_run.log`;
- the dev JSON;
- `DelayedSuccessorEligibility.lean`.
