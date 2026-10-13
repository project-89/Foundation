# Nursery v0.11 leg: make the earned rungs robust; complete the Gate's first sentence

**Inputs** (v0.10 Decision 0d5d013a and Review 624f9f00; `../v10/DESIGN.md` "Registered v0.10"):
1. Mature memories degrade to the one-mismatch gate (P2-2).
2. R5 "others" is a mean that hides lost relations (P2-1).
3. Attribution (P2-3).
4. R5's restore is not a process restart; R1 and R3 were never run (P2-4; the earned sentences are not usable).

## The gate fix: V011a (`v09/learners_v011_dev.py`)

The dev chain gained default-preserving hooks (`_evidence_match_floor`, `_decay_cus`, `_floor_eps`), verified
BIT-IDENTICAL to the registered `learners_v010.py` on a bandit run. V011a = V010z4 plus three changes:

1. **Leaky evidence** (Lean `EvidenceGatedScaling` leaky gate). Each memory's CUSUM decays with τ_w = C_τ · iv_w, where
   iv_w is the memory's own inter-presentation interval (an EMA). C_τ = 1/(−ln(1 − ln2/ln(1/α))) ≈ 6.13 is DERIVED
   from the Lean liveness condition 1 − λ < inc/h for the weakest increment (log 2).
2. **k ≥ 2.** ε is floored at α^{1/2}, so no single observation reopens a consolidated memory.
3. **Own-stimulus evidence.** A failure (or other-action reward) counts only at a key match ≥ θ_join(n_acc), the
   L1-law own/other boundary.

## Robustness harness (`v09/robust_bandit_v011.py`)

Adapted from the v0.10 referee's `sens_bandit.py`. One training run per (class, seed), evaluated on 5 draws (the
registered one plus 4 alternatives). It reports retention, B, the revision's new rule, others mean, the worst
unchanged-cue drop and the number of cues dropping ≥ 0.25, the restored new rule, and two post-revision sleeps (new,
old, worst drop).

→ **D55:** V010z4 vs V011a, dev 101–116.

## R3 (real restart) and R1 (`v09/suites_v011.py`, `v09/r3_restart_eval.py`)

- The full state, organism bytes (134 KB) + pickled learner (173 KB), survives process death. A fresh process
  evaluates identically.
- **R3:**
  - Procedure: train A, then delay (2000 idle steps), then a maintenance sleep, then SAVE, then a FRESH PROCESS
    retests A.
  - Controls: memory reset; restart from the pre-learning checkpoint; maintenance disabled.
- **R1:** cross-validated nearest-centroid decoding of the cue from the UNCLAMPED (hidden + output) units after one
  settle, against a label-shuffled permutation null.

**Smoke** (dev 101, `per_cue` 8):
- R1: acc 1.00 (chance 0.17, null p95 0.24, p = 0.02 at 50 permutations).
- R3: A 0.910 → restarted 0.896 (retained 0.979; a different PID). Prelearning-restart and memory-reset controls 0.243
  (they fail, as required).
- **Maintenance-disabled control: 0.910. It does NOT fail.** Memory is structural (couplings), not maintained.
  GATE_SCOPED_v0 lists it as a must-fail control → an interpretation question for Michael at prereg.

**D55 (partial, dev 101–108): V011a vs V010z4 IDENTICAL on retention.** False reopens never occur on these dev seeds
(1 reopen per run = the revision's). The P2-2 failure appeared only on the registered seeds, so the dev seeds cannot
validate the fix. → D57a uses the spent v0.10 registered seeds 51–55 as a disclosed dev set (v0.11 will register on
fresh seeds).

The dev seeds expose a DIFFERENT failure, under both classes: **revising c* destroys another cue** (seed 102 worst
unchanged-cue drop 0.875; seed 106 0.5).

**D56 trace** (seed 102, c* = cue 1, rule 1 → 3), two identity errors at the supersede:
- **Cue 0** (rule 2) 0.958 → 0.333 although its register is untouched. `_retire_prototypes` removes EVERY prototype
  with a non-new action that matches c* at the GIST level (θ* = 0.36). Cue 0's prototype went, cue 0 became
  "unfamiliar", and it was read by the wrong path.
- **Cue 5** (rule 1) lost its register. `_retire_stale` retired a committed register with the same OLD action that
  merely CAPTURED c*'s presentation at θ_new.

→ **V011b:** both decisions use the already-derived "same stimulus" boundaries:
- a prototype is retired only at IDENTITY level (match ≥ θ_join(n_members));
- a register is a stale duplicate only at KEY-vs-KEY overlap ≥ θ_merge.

D57a: V010z4/V011a/V011b on spent seeds 51–55. D57b: V011b on dev 101–116.

**D55 complete** (16 dev seeds; every metric at its WORST over 5 evaluation draws):

| criterion | V010z4 (registered) | V011a |
|---|---|---|
| robust R4 | 14/16 | **15/16** (115: 0.838 → 0.909; 116: 0.784 → 0.856; both had extra false reopens under V010z4) |
| R5, mean criterion | 14/16 | 13/16 |
| **R5, per-cue** (no unchanged cue drops ≥ 0.25) | **10/16** | 12/16 |
| per-cue after two post-revision sleeps | 10/16 | 10/16 |

Under the honest per-cue robust criterion, the REGISTERED organism passes R5 on only 10/16 dev seeds. The Review's P2-1
was right.

**V011a regression:** seed 110 never revises (new rule 0.0), and 108 is at 0.708. This is the seed that, under v0.10,
needed the other-action-reward path. → D58 trace.

**D58 trace** (seed 110, V011a): register 5 is YOUNG.
- **Its ε comes from post-commit trials only:** ε̂ = 1/2, so each failure adds log 2 and k = 7, longer than the
  10-episode revision window once exploration is counted.
- **A stale run** started by an old misroute (rarely routed memory: iv ≈ 137, τ ≈ 840 episodes) kept that weak frozen ε.
- **Result:** reopened at episode 8; no supersede in time; rev_new 0.

→ **V011c:**
- **(i) Commitment is evidence:** ε = (fails + 1)/(trials + commit_streak + 2), so a just-committed memory has ε 1/8
  and k = 3.
- **(ii)** A new run (fresh ε snapshot) starts when the decayed evidence falls below one failure's worth.

Queue:
- D57a: V010z4/V011a/V011b on spent seeds 51–55;
- D57b: V011b/V011c on dev 101–116;
- D57c: V011c on 51–55.

**D57a** (spent v0.10 registered seeds 51–55, disclosed dev use; worst over 5 draws):

| | V010z4 | V011a | V011b |
|---|---|---|---|
| robust R4 | 4/5 (54: 0.784) | **5/5** (54: **0.974**) | **5/5** |
| R5 per-cue | 2/5 | 1/5 | **3/5** |
| per-cue after post-revision sleep | 2/5 | 1/5 | **4/5** |
| worst unchanged-cue drop | 0.08–0.79 | 0.08–0.38 | **0.08–0.25** |
| new rule (min) | 0.875–1.0 | 0.583–1.0 | **0.5**–0.958 |

- **The gate fix removes the P2-2 false reopen** (seed 54).
- **Identity-level retirement removes most collateral damage.**
- **Revision is now too slow on seed 51** (the young-memory pattern) → V011c (D57b/c).

**D57b** (dev 101–116; worst over 5 draws):

| | V010z4 (D55) | V011b | **V011c** |
|---|---|---|---|
| robust R4 | 14/16 | 15/16 | **15/16** (102: 0.783 under every class) |
| R5, mean criterion | 14/16 | 15/16 | **16/16** |
| **R5 per-cue** | 10/16 | 13/16 | **13/16** |
| per-cue after post-revision sleep | 10/16 | 13/16 | **13/16** |
| seed 110 new rule | 0.958 | **0.0** | **0.917** |

**V011c is the candidate.**

Remaining failures:
- 109 (worst drop 0.333; 0.417 after sleep);
- 110 and 111 (0.25 = at the threshold);
- 102 retention 0.783 (class-independent).

→ D59 traces (109 revision damage, 102 retention) under V011c.

**Registration drafts** (`v09/gate_v011.py`, `v09/analyze_v011.py`):
- multi-draw pooled bandit suite (draw-0 outputs identical to W1);
- R3 real-restart and R1 suites;
- per-arm suite selection;
- ablations: no-hop, no-familiar-read, no-merge, no-elimination, one-mismatch;
- proposed PRIMARY = R1 ∧ R2 ∧ R3 ∧ R4 (pooled, all seeds), the Gate's first earned sentence;
- secondary: R5 (robust per-cue), R5_SLEEP, R6, ROBUST_G2, GEN, ablation tokens.

**D57c** (V011c on spent 51–55): identical to V011b. Robust R4 5/5; per-cue R5 3/5; seed 51 revision still slow (new
0.5).

**D59 traces** (V011c):
- **102 retention** is a READ issue, not a gate issue. The familiar register read helps some cues (cue 0: dense 7/24 →
  register 22/24) and hurts others (cue 1: dense 23/24, a young register 17/24). It always trusts the register.
  Combining both systems' readouts is a larger change, deferred.
- **109 revision damage (D59c, D59d):** familiarity is NOT the cause (θ_fam fell 0.619 → 0.566; cue 1 stays familiar),
  nor the register (same key, never written, never retired). **Cue 1's OWN register 9 now answers c*'s NEW action** (0)
  instead of its own (2); the dense organ is unchanged (24/24 both). `engage()` only QUENCHES the other registers (μ
  −0.2 → −4.2). A quenched oscillator still relays drive linearly, and c*'s heavily rewritten register (strong P and L
  couplings) leaked its new answer into the read of a similar cue. The dense-organ read (`_gated_settle`) already
  DISCONNECTS registers; register engagement did not.

→ **V011d: gated engagement.** In every engaged settle and write, every other register is DISCONNECTED (shunting
inhibition), not merely damped. Implemented as a μ array carrying `gate_units`, recognized by a wrapper on the settle
functions. Unmarked settles are untouched: V010z4 is bit-identical with the wrapper installed.

→ D60b (seed 109 cue-1 leak check) and **D60** (V011d robust, dev 101–116 + spent 51–55).

**D60b:** gating closes the leak. Seed 109 cue 1 holds at 24/24 before and after the revision. Its register's own read
improves too, from 18/24 under V011c to 24/24.

**D60, V011d robust** (worst over 5 draws):

| criterion | V010z4 (registered, dev) | **V011d dev 101–116** | **V011d spent 51–55** |
|---|---|---|---|
| R4 | 14/16 | **16/16** (gain kept 0.851–1.0) | **5/5** (0.914–1.0) |
| R5, mean criterion | 14/16 | **16/16** | **5/5** |
| **R5 per-cue** | 10/16 | **16/16** (worst drop ≤ 0.208; mostly 0.00–0.04) | **5/5** (≤ 0.083) |
| per-cue after post-revision sleep | 10/16 | 15/16 (110: 0.417) | **5/5** |
| new rule (min) | 0.79–1.0 | **0.917–1.0** | **0.917–1.0** |

**The seed-102 retention failure (D59b, attributed to noisy young registers) was the same leakage.** Quench-only
engagement corrupted register reads everywhere, not only after revisions.

→ **D61:** G2/chain on 101–108 and G1/ladder on 101–104 under V011d (gating changes training dynamics everywhere).

**D61, V011d non-bandit suites (dev):**

| suite | V011d | V010z4 / v0.10 reference |
|---|---|---|
| G2 (101–108) | **0.894** (min 0.812) | 0.879 (min 0.826) |
| G1 (101–104) | **0.977** | — |
| R6 (101–108) | **8/8** (chained 0.958–1.0 vs controls ≤ 0.333) | — |
| ladder A12 / A24 (101–104) | 0.986–0.993 / **0.637–0.804** | A24 0.57–0.72 (registered) |

Gating costs nothing elsewhere. **V011d is the v0.11 candidate.** The registration harness was switched to V011d
(ablations derive from it); full smoke running.

**v0.11 harness smoke** (seed 201, `per_cue` 4, every arm, role and suite): 13/13 jobs; the analysis computes every
token. One bug was caught and fixed: the post-revision sleep was applied to digital references, which have no sleep.

**D62, R3 and R1 at full budget** (V011d, dev 101–108):

| | Result |
|---|---|
| **R3 retained** (delay + maintenance sleep + SAVE / TERMINATE / FRESH-PROCESS restart) | **1.00 on 8/8** |
| pre-learning-checkpoint control | 0.17–0.26 (= A_pre: fails as required) |
| memory-reset control | 0.17–0.26 (= A_pre: fails as required) |
| maintenance-disabled | **0.95–1.0, does NOT fail.** Memory is structural (couplings), not maintained. |
| **R1** (cue decoded from unclamped units) | 0.95–0.99 (p = 0.005 at 200 permutations) |

## Registered v0.11 (Work lmw2-f5b6436b, seeds 61–65): PRIMARY PASSED; every secondary token passed; Review ec7a8df0 PASS with 5 P2

**Result** (pooled 5-draw):

| token | result |
|---|---|
| R1 | 5/5 (0.96–0.99) |
| R2 | 5/5 |
| R3 | 5/5 (retained 1.0; controls 0) |
| R4 | 5/5 (A kept 0.815–0.998) |
| R5 robust | 5/5 (worst drop ≤ 0.025 vs v0.10 paired ≤ 0.233) |
| R5_SLEEP | 5/5 |
| R6 | 5/5 |
| HOP_CAUSES_R6 | 5/5 |
| ROBUST_G2 | min 0.847 |
| gate-retention token | +0.054 |

Ablations: the familiar read carries B (+0.151) and retention (+0.152); elimination and merge slightly HURT retention
(−0.032, −0.044).

**Review findings, for the next leg:**

1. **The false reopen recurs** (P2-1). Seed 61: A cue 3 1.00 → 0.23 after 2 CUSUM reopens. Without merging or
   elimination, and in v0.10, cue 3 survives. Diagnose post hoc on spent seed 61 (an interaction between merge and
   elimination and the gate).
2. **Gating does not cover the EP WRITE settles** (P2-3): writes go through `learners_2s.langevin`, which is unpatched.
   It is wake/read gating only. Patch the write path and measure.
3. **Must-fail controls never run** (P2-5): R2 answer-leak corruption; R4 carrier ablation (A's blocks). Implement.
4. **R1** decodes from an untrained body, which tests transmission, not adaptation. **R3** cannot fail by decay; it is
   a persistence round-trip. Consider harder R3 perturbations.
5. **Selection optimism:** dev worst gain_kept 0.851/0.914 vs registered 0.815. G2 0.858 vs v0.10 0.879. A24 fails R2
   on 2/5.
