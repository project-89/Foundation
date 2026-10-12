# V0.10 software review: lmw2-4f692e30 (candidate 6dc0907f)

## Verdict: PASS (faithful, correctly analysed, bit-reproducible). Four P2 narrowings required.

Custody, analysis, leakage and controls hold. The result is a thin pass of mean-based criteria at one fixed evaluation draw; the two near-floor seeds trace to false reopens of mature memories.

## Attacks

**1 CUSTODY_REPRODUCIBILITY: resisted.**
- `learners_v010.py` == `learners_v010_dev.py` (sha256 963c4ac417fb8299...) at 7ab6aa35, b6603ce0, 96ff40f2, fd80423f, 5b07c3e1 and HEAD. The dev file last changed at c25b23b6, before D51-D54.
- Predecessor code (w1/, two_system/, v08/, world1.py, v09 gates/learners) is unchanged since cae23ea6.
- Artifact hashes equal the candidate inventory. `analyze_v010.py` reproduces analysis.json byte-for-byte; its stdout hash equals the receipt.
- Seeds 51-55 first appear in the registration commit; they are absent from dev (101-116, 201) and earlier registered runs.
- Pinned-runtime reruns (py3.12.11, numpy 2.2.6, 1 worker) were bit-identical:
  - v010 frozen/51, full job (372 s);
  - v010 native/54 bandit suite, incl. revision and counters (818 s);
  - twin-rule and kv-equal-bytes, seeds 51-55 (20/20 rows).

**2 VERDICT_ARITHMETIC: resisted.** An independent script (no `analyze_*` import) reproduces every rung and token.
- R4 seed 54: A_pre 41, A_after_A 142, A_after_B 122 of 144. Pass needs >= 121.8. **Margin 0 trials: 121 would fail.**
- R5 seed 52: others = 24.0 of 264 trial-units (0.0909). Pass needs <= 26; margin 2.
- Chain seed 55: 71/96 vs >= 48 and >= control + 14.4; margin 23.
- Retention margins: seed 53 +9 trials, seed 55 +5, seed 52 +16. G2 min 120/144 vs 108.

**3 PREREG_FIDELITY: resisted.** Thresholds, all-seed rungs, R5's own-arm frozen control plus delay/restore, paired means, ablation tokens (+0.02, +0.05) and arm/role set match PREREG. The retention token was added after D53 (disclosed) but is missing from the work-spec/manifest question (P3).

**4 CANDIDATE_IMPLEMENTATION: exploited (a robustness finding; the code is faithful to PREREG).**
- Code does what PREREG says: eps frozen per run, success resets, other-action reward adds evidence, verified clear-and-rewrite, integrated authority read, identity surprise CUSUM, familiar read, key-vs-key merge, elimination, read-time hop. It matches the constant-increment model of EvidenceGatedRevision.lean, except that eps is a Laplace estimate over all failures (no theorem) and recall errors are skipped.
- **Defect in effect:** a memory with eps <= 0.01 (about 98 failure-free routed trials) has k = 1, i.e. the canon one-mismatch gate. Evidence never decays while a memory is idle.
  - Seed 54 trace: register 2 (A cue 1) failed on a B-cue-29 misroute at t=578 (cus 3.13), then on a B-cue-26 misroute 563 episodes later. It reopened and A cue 1 fell from 24/24 to 3/24.
  - Seed 52 trace: one misrouted revision presentation reopened A cue 3's mature register (20/24 to 5/24).
- The alpha = 1 ablation changes one parameter but removes the threshold on four paths (reopen, authority lapse, identity surprise, other-reward grant). It tests "no accumulation", not "CUSUM vs fixed k". It also passes R5 5/5 (new >= 0.79, others <= 0.057, restore >= 0.79, using the candidate's frozen control) and R6 5/5. Only retention (>= 0.80 on 2/5) and G2 depend on the gate.
- "Derived" thresholds (theta*, theta_join, S(n), P95_OTHER) use hard-coded W1 constants (kappa 4, observed fraction 2/3, D 16). Midpoint rules were adopted after dev failures.

**5 LEAKAGE_AND_ORACLES: resisted.**
- Static: learners use `world` only for `action_codes`; `cue_idx` feeds logs only.
- Dynamic (bandit + chain, seed 52, per_cue 24): every episode/respond/sleep/observe got a world object that raises on any attribute but `action_codes`, and cue_idx = -999. Rows were bit-identical to baseline.
- Reward was called once per episode (490 of 490). respond() made 15 batch calls with 0 state-digest changes (organism C/T, committed/carved/streak/n_acc, authority, mem_action, cus, tried, tables).
- Paths exercised: reopen, supersede, retirement, merge, elimination, 97 hops.

**6 CONTROL_VALIDITY: resisted (R5 control is weak).**
- Frozen: all event counters are 0 (5 seeds x 4 suites). It is an untrained organism (new-rule 0.17-0.42, chance 0.25), so it only rules out harness leakage. The informative contrast is v092 (trained, no revision): new 0.00-0.04.
- Shuffled: reward-driven paths fire (surprise 1-7, retired <= 6) yet A, B, G1, G2 stay at 0.09-0.47. All margins are >= 0.52.

**7 ROBUSTNESS_INTERPRETATION: exploited.** The criteria use one fixed evaluation draw (24 presentations per cue). I re-evaluated the same trained learners on 4 other draws (registered draw first).
- Seed 52 R5 others: **0.091 / 0.121 / 0.114 / 0.121 / 0.102**. All 4 alternative draws exceed 0.10.
- Seed 55: cue 1 fell 24 to 15, cue 2 fell 19 to 15; others 0.03-0.07 on all draws.
- Seed 54 retention: **0.802 / 0.806 / 0.802 / 0.785 / 0.842**. One alternative draw fails.
- Post-revision sleep (2 sleeps; seeds 52, 54, 55): new = 1.0 and old = 0.0 persist, but other cues degrade (seed 52 cue 4: 21 to 10; seed 55 cue 1: 15 to 5).
- Hop-off, seed 55: chained x to a 0.74 to 0.33 (< 0.50), same training counters. R6 depends on the read-time hop.
- A24 is 0.57-0.72 (R4 covers 12 cues in 16 registers). Tuned on dev 101-108; seed 110 was post hoc.

**8 ANYTHING_ELSE: resisted (P3 only).** Stable-world gate events are not zero (G2 reopens 0/0/1/0/2). The result config omits `candidate_plastic_bytes`; KV stays at the v0.9.1 budget (~120 KB) while the candidate holds unbounded exemplar lists (seed-52 bandit: ~434 KB). The ledger's "8 scaffolds" omits merge, elimination and the familiar read.

## Punch list
- **P2-1** R5 "others" is a mean over 11 cues. Seed 52 passes only at the registered draw (4 of 4 alternatives >= 0.10), and unchanged relations were damaged (seed 52 cue 3 -0.625; seed 55 cue 1 -0.375). Narrow to "mean |change| < 0.10 at the registered draw". LMHYP-0010 "preserving unchanged relations" is not shown.
- **P2-2** R4 passes with a 0-trial margin on seed 54. A whole stimulus was lost to a false CUSUM reopen (misroutes 563 episodes apart). The alpha = 0.01 window bound does not hold under a non-stationary stimulus mix. A 5/5 pass bounds the per-seed failure rate only at <= 45% (95%).
- **P2-3** Do not attribute R5 or R6 to the evidence gate, CUSUM or the Lean file: the alpha = 1 ablation also passes both. No hop, merge, elimination or familiar-read ablation was registered (my hop-off check supports the hop for R6 only).
- **P2-4** R5's "byte-exact restore" checkpoints the organism only (C, T, rng). Learner tables stay in-process, so it is not a process restart (LMHYP-0009). R5 never sleeps after revision.
- **P3-1** Derived thresholds use hard-coded W1 constants; small constants are undisclosed (hop 4 settles, `[-64:]` window); V010i (identity-routed authority read) is dead code.
- **P3-2** Laplace eps is over all failures (no theorem); the gate fires in stable worlds.
- **P3-3** Storage and ledger are stale (config omits bytes; KV not resized; ledger omits merge and elimination). No equal-bytes claim.
- **P3-4** The manifest question omits EVIDENCE_GATE_PROTECTS_RETENTION. Protection is not uniform (retention diff on seed 55 is -0.066; G2 diff on seed 53 is 0).
- **P3-5** The R5 frozen control is non-discriminating; cross-runtime reproducibility is untested.

## Citable summary
On fresh W1 seeds 51-55 the frozen v0.10 organism (bit-reproducible) meets the preregistered PRIMARY = R4 and R5 and R6 on 5/5 seeds at the registered evaluation draw. Also met: R2_ALL, ROBUST_G2 (min 0.833), G2 non-inferiority to v0.9.2 (-0.003), GEN_G1/G2 5/5. The evidence threshold buys +0.119 G2 and +0.175 retention against the alpha = 1 ablation; the ablation also passes R5 and R6, and v0.9.2 fails R6 (0/5). R6 depends on the read-time hop. Not citable: preserved unchanged relations; a robust R4 or R5 margin (seeds 52, 54 are draw-dependent); retention over a real restart; the evidence gate as cause of R5 or R6; byte parity; generalization beyond W1's constants.
