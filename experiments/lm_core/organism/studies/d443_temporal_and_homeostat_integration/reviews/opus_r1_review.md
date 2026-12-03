# d443 (Stage S10-B) referee report: **MAJOR_REVISIONS**, 1B / 7M / 7m

The custody, statistics and reproducibility are clean, and all four primary results survive even after I strengthened their comparators. But one confirmed secondary result and one gate clause are produced by a hand-coded rule, not by the physics. And in every rung, the mechanism the stage names is not what produces the win.

Everything ran read-only. Plan mode was on, so I ran the probes as stdin heredocs and never created `/tmp/d443_audit_probes/`. `git status --porcelain --ignored` was empty before and after, and HEAD is still `21a2a7cd8`.

## What checked out
- **Lock and commits:** `--verify-lock` gives 11/11, selection hash `51e7c24efb0c…` matches. `eeb38de0b` contains 0 fresh files, and `eeb38de0b..21a2a7cd8` changes exactly the 4 fresh files.
- **Code hygiene:**
  - 0 bare asserts and 0 forbidden imports across all 6 files.
  - `d443_body.py` has 0 forbidden-function hits (argmax through solve, including eigh/svd/qr/det) and the string "argmax" appears 0 times.
  - My independent seed-disjointness re-run is clean: 43 prior stages, 18,164 JSON + 2,216 PY files, 0 overlaps, live purity trace clean.
- **Statistics:** my independent recompute is bit-exact. All 10 contrasts are 20/0/0 with p = 2/2²⁰. Holm adjusted p = 7.63e-6, BH q = 1.91e-6, and the t-CIs match to 6 decimals. No secondary duplicates another vector.
- **python3 vs python3 -O:** seed 44311 hashes to `1bf19385…` under both, identical to the stored `per_seed[0]`.
- **Dev grid re-run:** 76.9 s, hash identical, selected settings identical.
- **Gradient check:** EP and BPTT cosines are 1.000000000 on 3 seeds. EP in the actual training regime (18+12 steps, β = 0.08) also agrees with true BPTT at cos ≥ 0.9999.
- **Task wiring:**
  - TH-1 timing is genuine: the action happens at the cue tick, reward only at the end, there is no oracle write flag, and distractors are full 64-D through `W_ear`.
  - TH-2's gates use no oracle slot routing, and the single-cue ceiling is exactly 0.500 on all 20 seeds.
  - TH-3's selector signature is really `(R, nov, params)`, M = 256 runs with zero retuning, and the selector stays robust out to M = 1024 and occupancy 0.95 (Hot accuracy 0.98).
- **No un-gated trace catches CommitSlot.** Best dev-tuned variants on fresh seeds 44311–44320:

| Variant | Fresh accuracy |
|---|---|
| EMA (ρ = 0.9999, η = 1000) | 0.695 |
| Un-decayed sum | 0.707 |
| EMA with reward baseline | 0.734 |
| CommitSlot | 0.9994 |

- **TH-3's static impossibility is real.** The best point on a dense 272-point (T, h̄) grid scores 0.546. The best per-seed oracle static scores at most 0.604, and Endogenous beats it by at least +0.361 on every seed.

## Blocker
**B1 — S6 and gate 8's "hot erodes" clause come from a hard-coded rule** (`d443_probes.py:1185-1192`). The oscillator equations never touch the memory bank. Erosion is injected by a branch on "mean T ≥ 0.35 outside Hot phases", which the endogenous arm can never enter. With the drift rule switched off:
- AlwaysHot retention goes from 0.2922 to 0.9859, identical to Endogenous.
- S6 goes from +0.6937 to **+0.0000 (0/20/0)**.
- Gate 8's hotDrop goes from +0.694 to **0.000**, which fails its > 0.15 threshold.

The overall PASS requires 8/8 gates, so it partly rests on this tautology. It is the same pattern as the d430 TG3 blocker.

## Majors
- **M1 — TH-1 credit comes from norm salience, not the commit slot.**
  - The cue/distractor norm gap is d′ = 6.6. θ = 1.24 sits at the midpoint of the generator's two norm modes and was not dev-tuned.
  - θ = 1.1 drops accuracy to 0.705; θ = 1.0 drops it to 0.359.
  - A threshold-free ‖x‖⁸-weighted trace (no slot, no θ) scores **1.000 on fresh seeds versus 0.9994**.
  - With equal cue and distractor norms, CommitSlot falls to 0.3455, below TrueEMA's 0.381.
- **M2 — the TH-1 TrueEMA comparator was under-tuned.** Its ρ = 0.999 is the grid edge and the score rises monotonically toward it. Tuned variants reach 0.734 versus 0.578, so the true effect is about +0.27. That lies outside the reported CI of [+0.326, +0.442]. S1 and S2 are inflated the same way.
- **M3 — TH-2 is a working-memory result, not a credit result.** Giving the EMA-credit baseline the same gated latch working memory scores **0.926 versus TwoHop's 0.9325**. Swapping it the other way (EMA working memory, gated credit) scores 0.624. About 98% of the gap comes from the latch.
- **M4 — TH-3's regimes are labeled by the initial conditions.** R_probe reads the planted initial phase spread (N(0, 0.16) for Cold, uniform otherwise). In the phase-swap test, Critical trials given synchronized phases are classified as Cold 120/120: Endogenous scores **0.000 while the oracle Critical point scores 1.000**. The thresholds are label-supervised midpoints, and the selector captures 1.001 of the oracle. Gates 4 and 5 and secondaries S4 and S5 inherit this.
- **M5 — the SO(64) wire is inert.** `z_in_state` and `z_work` are never read by anything that is scored. Zeroing or freezing the wire reproduces seed 44311's TH-1 and TH-4 outputs bit-exactly (primary differences 0.4611 and 0.2656 unchanged). The "live wire" integration claim and the TH-4 title rest on a component with no causal role.
- **M6 — TH-4's Day-2 writes stress nothing.** Endogenous retention equals AlwaysCold's on 20/20 seeds. Writes go into free slots, and Day-2 memories are never recalled or scored. The Abrupt null's retention of 0.219–0.25 is just the deterministic overwrite of 12 of 16 slots.
- **M7 — the gate-honesty check fails on 5 of 8 gates, beyond B1.** Several clauses are guaranteed by construction:
  - Gate 7's Abrupt clause.
  - Gate 3's two null clauses: OneStep cannot represent XOR, and OpenLoop never learns.
  - Gate 1's precision/recall clauses: false-positive rate 3.5e-4 and false-negative rate 1.0e-3 follow from the generator design.
  - Gates 4 and 5 depend on the planted labels from M4.

## Minors
- **m1** — TH-4's static arms are confined to separate 3×3 boxes and hit their edges. A dense grid finds (0.22, 0.42) at 0.777 versus 0.748, shrinking the primary from +0.241 to +0.212 (still 20/0, minimum +0.172).
- **m2** — TH-2's TrueEMA ρ_s = 0.99 sits at the grid edge, but extending it changes nothing material (0.597).
- **m3** — `np.argmax` (lines 386 and 722), `argsort` and `det` live in the harness. The "pure physics" claim only holds for the body file, which is all the check covers.
- **m4** — BPTT_Oracle_Ref back-propagates through the settling steps of an oracle-chosen cue tick, not through episode time. The comment at line 361 is misleading.
- **m5** — S2, S3 and S4 are not independent evidence. S2 is a slice of TH-1's primary, S4 is half of TH-3's joint score, and S3 is a one-sample test against a constant 0.50.
- **m6** — The C4 unit check only tests the function signature plus 3 dummy points.
- **m7** — The supervised calibration of the C4 thresholds is not disclosed.

## Required revisions
1. Reclassify S6 and gate 8's clause 2 as construction checks.
2. Rescope the rung claims:
   - TH-1: salience-gated eligibility.
   - TH-2: gated working-memory latch.
   - TH-3: supervised dispatcher over construction-labeled regimes.
3. Strike the live-wire claims.
4. Correct the TH-1 effect size.
5. Add the NormPow, 2×2 (working memory × credit) and phase-swap controls under a successor lock.

I couldn't write the plan file or call ExitPlanMode because neither tool was available in this session, so this report is the deliverable.
