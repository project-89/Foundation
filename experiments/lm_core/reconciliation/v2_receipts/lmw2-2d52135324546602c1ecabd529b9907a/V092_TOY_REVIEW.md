# V0.9.2 independent software review (lmw2-2d521353, candidate 24b8232f, checkout 43bb0048)

## VERDICT: PASS
The registered result is faithful and correctly analysed. Every token and rung recomputes, the code is unchanged since registration, and seeds 43 and 44 re-run bit-exactly. There is no P1.
Six claims must be narrowed in the Decision (P2). The token outcomes are unaffected. Scripts and outputs are in `rr/`; every run used `run_exact_python.sh`.

## Attacks
1. **CUSTODY_REPRODUCIBILITY: resisted.**
   - `nursery_gate_v0` outside `artifacts/` is identical at `c47820ee`, `384e1aca` (the receipt's authority commit) and HEAD. The registered manifest equals the repo manifest. The four artifact sha256s match the candidate inventory.
   - Re-running `analyze_v092.py` on `result.json` is byte-identical to `analysis.json`.
   - All 50 digital rows (twins, mlp, kv, reservoir; every role; 5 seeds) re-run to identical JSON.
   - A fresh single-job G2 rerun of the candidate reproduces seeds 44 and 43 exactly (train_success, train_after, test, per-cue). So there is no cross-job contamination.
   - Seeds are 41-45; dev used 101-108. The registration smoke is unarchived, so its seeds are unverifiable (P3-4).
2. **VERDICT_ARITHMETIC: resisted.**
   - My script (no `analyze_*` import) reproduces every token and per-seed rung:
     - ROBUST_G2 5/5; parity -0.0681 (rule), -0.0681 (l1), -0.0042 (G1); the five seed tokens 5/5; ARCHIVE_DISCONNECTED true.
     - R2 5/5; R4 fails on seeds 42 and 45; R5 and R6 fail; A12 R2 fails on seed 45; A24 R2 fails on all seeds.
   - Seed 44 G2 is 108/144 = 0.75, exactly representable. The test is 6 held-out combos x 24 reps = 144 trials; 107/144 = 0.743 would fail. The margin is ONE trial.
   - The twin-rule and twin-l1 means coincide (0.9389) because seeds 43 and 45 differ by +1 and -1 trial. This is not aliasing; the bandit rows differ.
3. **PREREG_FIDELITY: resisted.** `analyze_v092.py` matches the PREREG thresholds, arms, roles, AND-primary, all-seed floor, mean parity and NO_MEMORY vs v091-no-rule. Residue is P3-3 only.
4. **CANDIDATE_IMPLEMENTATION: exploited (partly).**
   - **Confirmed by spies on full G2 runs:**
     - Prototype updates equal rewards (383/960, 405/960).
     - Every `body_drive` call has T = 0, hidden rows/cols of C = 0, registers quenched, unobserved P at -16, K = 4, and to/away nudges.
     - My independent CGP re-implementation matches to 4e-16.
     - The read is identical with `archive=[]` and with `P_mem` emptied.
     - T_rule is bit-identical when recomputed with a poison archive and the dense sleep removed. The archive is touched only by the truthiness gate.
   - **Not as described:**
     - **Rule-guided wake is inert.**
       - After the first sleep, 798/798 seed-44 wake episodes took the familiar branch (organ off), so the `org.T` swap does nothing. With the wake disabled, the seed-44 run is bit-identical.
       - On seed 43 one novel episode diverges and G2 moves 0.875 to 0.910.
       - D22's "proposed on 83%" is just `use` = (T_rule exists) = 5/6.
       - The registered code on dev seed 107 gives 0.910 (dev D22 0.917; D20 0.41 under a different RNG stream), so "wake fixes starvation" is unsupported.
     - **The plasticity step is a digital closed form.** `cgp_organ` uses digital reliability weights, a digital K-average and a GLOBAL max|T| rescale to S_T (non-local). T_rule is stored learner-side and recomputed each sleep. The Lean scope is Z4 / averaged drift.
     - **The physical measurement is not shown necessary.** Literal and body drives agree (phase R 0.998); dev seed 107 G2 is 0.882 / 0.903 (arbitrated / rule-only) with the literal drive vs 0.910 / 0.924 with the body drive.
   - **v092-random-replay is a compound control.** It also randomizes the dense replay, so G1 falls to 0.27. It shows that replay content matters but does not isolate CGP or the body drive (P3-2).
5. **BASELINE_VALIDITY_AND_TWIN_FAIRNESS: resisted.**
   - The twins are reward-only, use no cue identity, see the same episodes, cadence and derived thresholds, and are unconstrained references. The l1 lambda is dev-tuned, which favours the baseline.
   - KV / MLP / reservoir are floored on G2 by split design (about 0.00), so BEATS_EQUAL_STORAGE_G2 is uninformative.
   - KV capacity sweep: G1 0.597 at 455 entries and 0.586 at 1000, 2000 and 5000; G2 about 0.003. The storage tokens do not hinge on byte accounting.
6. **ROBUSTNESS_INTERPRETATION: exploited.**
   - **Eval-draw sensitivity on seed 44's trained state.**
     - Stimuli and dynamics re-drawn (60 draws): mean 0.762, SD 0.038, range 0.667-0.826, P(>=0.75) = 0.63. Dynamics only: 0.73. Stimuli only: 0.77. About 1 in 3 draws would have failed PRIMARY.
     - Seed 43 passes 60/60 (min 0.771).
   - **Replay-noise sensitivity (10 re-sleeps, same prototypes).** Seed 44 averages 0.782 (0.736-0.826), 9/10 >= 0.75. The registered organ drew the low end; the state's true accuracy is about 0.76-0.79, at the floor.
   - **Cause.** Seed 44's rule organ covers only 33/64 ideal entries, with 30 off-support. Only 2.8% of test trials go to the dense system. All 6 held-out combos are lower than under v0.9.1.
   - **Versus v0.9.1 (paired).**
     - Diffs are -0.028, -0.021, -0.028, -0.146 and +0.319 (mean over seeds 41-44 -0.056). The 0.871 vs 0.851 mean comes from seed 45 alone.
     - I reproduced v0.9.1's seed-45 failure (0.569): thin archive clusters, 36 rule entries, 20 on the ideal support.
     - v0.9.1 has failed the floor on 2/10 registered seeds, so P(5/5 pass by chance) = 0.33.
   - A one-episode perturbation moves G2 by 0.035 on seed 43. A lower typical accuracy for a floor still at the cut is a trade; a robustness gain is not established.
7. **STORAGE_ACCOUNTING_AND_CONTROLS: exploited (minor).**
   - The budget (120,320 B) counts 32 x 264 B for the prototype table. Seed 44's actual state is P_sum + P_ph + P_cnt = 640 B per prototype (20 KB at the cap) plus unbounded `P_mem` (98 KB; 76 KB read by the theta_fam median).
   - The verdict is insensitive (attack 5), but "equal storage" is inaccurate.
   - Memory is far below the lookup twin: A12 0.76 vs 0.93, A24 0.50 vs 0.89. A12 equals v091-no-rule on every seed, so the A12 half of NO_MEMORY_REGRESSION is vacuous.

## Punch list
- **P2-1**: Do not cite "robust". Say "G2 >= 0.75 on 5/5 registered seeds; minimum exactly 0.750 (108/144), a one-trial margin; per-state pass probability about 0.6-0.9 under re-drawn eval or replay noise".
- **P2-2**: No "robustness gain over v0.9.1". It is lower on 4/5 seeds and the mean gain comes from one seed.
- **P2-3**: Rule-guided wake is not an operative component. Attribute the outcome to online prototypes, reliability weights and the CGP rule; correct the D22 narrative.
- **P2-4**: "Physical" means body-measured drives only. The plasticity rule is a digital closed form with a global renormalization, T_rule is learner-side, and necessity of the physical measurement is not shown.
- **P2-5**: "Parity" is a 0.10 mean non-inferiority margin. The candidate trails twin-rule and twin-l1 on 5/5 seeds (-0.014 to -0.160; seed 44 exceeds the margin), with about 2x the twin's error rate.
- **P2-6**: No memory, capacity or retention claim: A24 0.50, B 0.70, R4/R5/R6 fail, and A12 is vacuous in NO_MEMORY_REGRESSION.
- **P3-1**: Storage accounting is stale (`P_mem` uncounted); tokens are insensitive.
- **P3-2**: BEATS_EQUAL_STORAGE_G2 is split-floored. The CONSOLIDATION_EFFICACY control is compound.
- **P3-3**: A stale uncitable GEN_G2_BEATS_DIGITAL stays in the `analysis.json` arms block. There is no seeds==41-45 assertion. DERIVATION_MAP has a V term in the margin that the code lacks.
- **P3-4**: The smoke seeds and the "0.931 vs 0.938" check are unarchived. I replaced them partly with the dev seed-107 rerun (0.910 vs 0.917).

## Citable summary
On fresh seeds 41-45 in W1 the registered v0.9.2 candidate meets held-out G2 >= 0.75 on all five seeds, as pre-registered. The values are 0.924, 0.917, 0.875, 0.750 and 0.889, mean 0.871. The minimum is exactly the floor (108/144). The mean is 0.068 below the digital rule twin, inside the 0.10 margin, and the candidate trails the twin on every seed. G1 is 0.996. The candidate beats an equal-bytes KV store on G1 and on split-floored G2. The rule organ comes from body-measured, prototype-replayed drives through a digital closed-form coherence-gated rule. The wake guidance is inert, the read never touches the archive, and memory capacity and R4-R6 are weak or fail. Rung 0 development evidence only.
