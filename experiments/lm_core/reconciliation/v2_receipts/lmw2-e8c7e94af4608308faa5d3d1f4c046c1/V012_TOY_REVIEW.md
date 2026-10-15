# Referee review: v0.12 (lmw2-e8c7e94a, candidate 1cb56417), actor fresh-lm-core-software-referee

## Verdict: PASS
The registered result is faithful, correctly analysed and bit-reproducible. PRIMARY FAILED (R3, 4/5) stands.
No P1. Five P2 narrowings are needed in the Decision (R1 meaning, R3 mechanism, tokens, leak control, carrier wording).

## Attacks
**1. CUSTODY_REPRODUCIBILITY: resisted.**
- No non-artifact file differs between the frozen 7b37e81f and fd761471 (the run's authority commit). The 4 artifact hashes match the candidate seal; gate.log has 80/80 jobs; stderr is empty.
- Re-running the registered `analyze_v012.py` on result.json gives a byte-identical analysis.json (SHA e143fec0).
- Seeds 71-75 are unused in earlier registered results and dev scripts.
- Hibernation: wall-clock feeds only timing.json; fixed seeds drive everything else. Separate reruns (different hash seed and host state) reproduced seed 73 r3x to 16 digits (restart kept 0.8355387523629489) and seed 75 r1x exactly (0.6806 / 0.5556). The pause is harmless.

**2. VERDICT_ARITHMETIC: resisted.** My independent script (no analyze_* import) agrees with analysis.json on every rung, token and per-seed field.
- Seed 73 r3x: 630/720 trials correct, 665 needed, so 35 trials short (kept 0.8355, 0.0645 under the bar). The other seeds clear the bar by 34-55 trials.
- Seed 75 r1x: gain 0.125 = 18/144, margin 3.6 trials over the 0.10 bar.
- Seed 72 r1x untrained: 91/144 = 0.632 (trained 0.917).
- Token diffs: identity +0.0879, proto +0.0201, evidence gate +0.1707.

**3. PREREG_FIDELITY: resisted.** `analyze_v012.py` implements R1-R4, the tokens, the all-seed rule and PRIMARY = AND exactly.
- P3: PREREG says every A/B quantity is pooled over 5 draws. r1x and leak are single-draw (144 trials).

**4. CANDIDATE_IMPLEMENTATION: resisted.**
- Spy (seed 201, per_cue 4): 54/54 V012e write settles are marked and the innermost settle sees 2 active hidden rows (the engaged register); V011d and no-write-gating are 44/44 ungated with 32 rows. No write settle was unmarked.
- The leave-one-out test, the deferral (evidence is kept) and confirmed-only prototypes match the prereg.
- Ablations by function identity: no-proto-hygiene's `_proto_update`, `_id_unit`, `_absorb` are V011d's own functions; no-identity returns True; one-mismatch has ALPHA=1; no-write-gating calls V011d.engage.

**5a. SUITE_LEAK: exploited (vacuous, no verdict impact).**
- Only `.rule` is corrupted. No learner reads it. Learners read `world.action_codes`, and call `reward_fn` once per episode.
- The two runs are therefore trajectory-identical and the effect is 0 by construction (bit-identical A in 5/5 seeds).
- It proves no `.rule` read, as a grep does. There is no positive control.

**5b. SUITE_CARRIER: resisted, with narrowing.**
- A's blocks are identified correctly (committed at end of A, 6-7 registers).
- The full 2x2 ablation takes A to chance (-0.023..0.048) and spares B (0.95-0.97). The irrelevant-block ablation hits B (0.71-0.87), not A.
- A is redundant. Registers alone ablated leave A at 0.68-0.92 and slow store alone leaves 0.80-0.99, so no single carrier is necessary.
- The irrelevant control is blocks-only, not matched to the combined ablation, and count-mismatched on seeds 72 and 74.

**5c. SUITE_R1X: exploited.**
- Seed 75 re-drawn on 5 noise keys: gain 0.125, 0.181, 0.069, -0.007, 0.042 (mean 0.082 < 0.10). The registered draw is a lucky pass.
- Shuffled-reward-trained comparator (A accuracy 0.14-0.30, i.e. nothing learned): decode 0.90 on seed 75 and 0.96 on seed 74 (5 draws each).
  - Properly trained seed 75: 0.70.
  - Properly trained seed 74: 0.88 at the registered draw only.
  - Untrained: 0.62 / 0.67.
- The R1 gain is plasticity-driven, not outcome-contingent. The untrained comparator does not support "because of what it learned (reward)".

**5d. SUITE_R3X_R3I: resisted.** r3x is a real fresh process from pickle plus checkpoint (parent pid differs). The parent's A_before_restart equals the restart A in all rows. Controls are at 0. The suite can fail (v011 0.32, no-identity 0.55).
- r3i is vacuous: its idle run starts from a fresh state and cannot touch memory.

**6. R3_FAILURE_ANALYSIS: resisted (the 0.836 is real).**
- The distractor phase (576 episodes, about 144 rewarded) flushes the 128-entry FIFO archive. 0 of A's entries remain in 6 of the 7 draws I inspected (key 25 kept 13).
- The first maintenance sleep raises theta_fam (0.568 to 0.64-0.68) in every draw. The dense-organ "cold commit" validates only against that noise archive.
- Loss needs the dense sleep to be accepted:
  - key 21 (3 sleeps, the registered draw): T moved, A 0.875, kept 0.836.
  - key 25 (1 sleep): accepted (True, 0.531 to 0.555), |dT| 0.72, kept 0.78.
  - keys 24 and 26: rejected (False), kept 0.985 and 0.987.
  - keys 22 and 23: kept 0.987 and 0.990.
  - Key 27 was killed at the time cap.
- Restoring the dense T gives 0.975; restoring the prototype/familiarity state gives 0.972. T_rule and C restores do nothing (T_rule stayed 0). Restoring all four gives 1.0.
- Same trained state, 6 distractor draws: 2 fail. Maintenance-disabled retains 1.0 in 5/5 seeds, so the sleeps cause the loss.
- This is a candidate-side defect, triggered by a legitimate stressor whose volume is tied to the archive capacity.

**7. TOKEN_INTERPRETATION: exploited (fragile to seed 73).**
- Identity +0.088 per seed: +0.009, +0.073, +0.285, +0.071, 0. Without seed 73 it is +0.039 (fail).
- Proto +0.020 per seed: +0.002, +0.015, -0.034, +0.002, +0.116. Without seed 73 it is +0.034 (pass).
- Evidence gate is robust: +0.015, +0.048, +0.440, +0.198, +0.152.
- D74 is not contradicted. Random distractors sit far below the identity floor, whereas D74 concerns a genuinely similar stimulus.
- The prereg's mechanism ("not reopens", prior 0.20) was wrong. No-identity shows reopens and supersedes in 4/5 seeds (e.g. seed 73 cues 4 and 5 fall to 0.125 and 0.308).
- The identity check is inert in the R4 bandit suite (misroute_defers only on seed 72). D74's similar-stimulus limit is untested on 71-75.

**8. OTHER: resisted.** Secondary rungs have wide margins. The analyzer's None-as-0.0 in means is never hit.

## Punch list
- **P2-1.** R1 passed as registered but is not outcome-contingent. A shuffled-reward organism decodes better than the trained one. Seed 75's gain is not robust (mean 0.082 over 5 draws). Do not word R1 as "because of what it learned".
- **P2-2.** R3 failed through a real mechanism (flushed archive, then dense sleep accepted). Seed 73's trained state fails in 2 of 6 distractor draws. Correct D69 ("dense sleep rejected, not the channel") and D70 ("hygiene closes it"). The 0.85 prior rested on 6 dev seeds.
- **P2-3.** Cite the tokens with the seed-73 dependence. Identity passes only through seed 73. Proto fails only because of seed 73. Evidence gate passes robustly.
- **P2-4.** The leak control is structural (by construction), not an empirical must-fail control.
- **P2-5.** A is carried redundantly by registers and the slow store. Say "union, not single carriers".
- **P3-1.** r1x and leak are single-draw despite the pooled wording in the PREREG.
- **P3-2.** r3i is vacuous. The maintenance-disabled control is not a must-fail (retains 1.0, descriptive by the PI's choice). Do not claim all Gate must-fail controls.
- **P3-3.** Dev used Python 3.11. The reproduction was only done under the pinned 3.12.11, with no difference found.

## Citable summary
On fresh seeds 71-75 PRIMARY failed on R3 alone. Interference retention was 0.964 / 0.991 / 0.836 / 1.002 / 0.996, with idle retention 1.0, and a restart from serialized state in a fresh process.
R2 (leak 0 by construction), R4 (kept 0.979-1.002, worst cue drop <= 0.058, full carrier ablation to chance) and R5, R6, G1 and G2 passed.
R1 passed at the registered draw, but it measures plasticity-dependent cue echo, not reward learning. Seed 75's gain is not robust.
Seed 73's loss is reproduced bit-exactly and is a candidate sleep-consolidation defect, not a harness artifact. The evidence gate protects retention robustly (+0.171).
Ceiling: rung 0, this organism, W1, these suites.
