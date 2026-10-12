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
