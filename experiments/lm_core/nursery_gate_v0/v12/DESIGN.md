# Nursery v0.12 leg: earn the Gate's first sentence outright

**Inputs** (v0.11 Decision eb79f978: the first sentence was NOT earned). Needed:
1. the two missing must-fail controls (R2 answer-leak corruption; R4 carrier ablation);
2. an adaptation-sensitive R1;
3. a per-cue R4;
4. a retention test that can fail;
5. the seed-61 false reopen resolved;
6. write-path gating (Review P2-3).

## D63: the seed-61 false reopen (spent v0.11 registered seed, disclosed dev use)

Cue 3's mature memory (register 4; 27 own trials, 1 failure; ε frozen 0.057, floored to 0.1) took routed presentations
of NEW B cues 26 and 25 during B training. Their key match was 0.609, 0.569 and 0.662: above the own-stimulus floor
(0.542) and typical of the memory's own matches. Three failures in 24 episodes (τ ≈ 49) reached log(1/α), so the
memory reopened and was superseded to cue 26's answer (1). **Cue 3 was lost: 1.00 → 0.17.**

Single-presentation identity cannot separate genuinely similar stimuli (the sibling problem, now in B learning).
AVERAGES can: in key-vs-key overlap, true duplicates sit at 0.75–0.88 and different similar stimuli at 0.59–0.68.

## Learners (`v09/learners_v012_dev.py`)

- **V012a (write-path gating, Review P2-3):** a second wrapper on `learners_2s.langevin` (the EP write settles). It
  gates only when the μ field carries `gate_writes=True`; V011d is bit-identical with it installed.
- **V012b (group-identity check, D63):**
  - A default-true hook `_confirm_change(w)` sits at the three reopen/grant sites of the dev chain (V011d
    bit-identical).
  - V012b keeps each memory's OWN-stimulus centroid (rewarded presentations with its answer) and the centroid of the
    current evidence run's failing presentations.
  - A reopen happens only if they overlap at ≥ the derived same-stimulus boundary: the midpoint of S(k)S(n)/S(∞)² and
    the measured different-stimulus tail (the max overlap between own-centroids of memories with different answers).
  - Otherwise the failures were misroutes of a different stimulus: the memory is protected and the run cleared.

→ **D64:** V012b on seed 61 (does cue 3 survive?). **D65:** V012a/V012b robust, spent 61–65 + dev 101–116.

## Gate items needing interpretation (proposals; Michael decides at prereg)

| item | proposal |
|---|---|
| R2 answer-leak corruption | the learner receives a world object with a CORRUPTED answer table (`rule` permuted) while reward stays true. Native A − corrupted-leak A must be ≤ 0.05: no answer channel is used. |
| R4 carrier ablation | after B, remove A's carriers: (i) A-phase registers; (ii) also the dense organ's state reset to pre-A. A's retained gain must collapse (< 50%) for the full ablation; (i) alone is descriptive (it shows which carrier holds A). |
| adaptation-sensitive R1 | present the cue, RELEASE the clamp, free-run, then decode from hidden + output. The trained organism must exceed both the shuffled null and the untrained organism. |
| R3 that can fail | the delay holds DISTRACTOR experience (novel cues, random reward, plasticity on) plus sleeps, then save / terminate / fresh process. A must retain ≥ 90%. |
| per-cue R4 | no A cue loses ≥ 0.25 of its post-A accuracy after B (pooled). |

**D64:** V012b on spent seed 61. **Cue 3 survives B training (1.00).** At t = 609 the evidence reached log(1/α), but
the failing presentations' centroid (B cues 25/26) did not match cue 3's own centroid. The reopen was blocked.

**v0.12 Gate suites** (`v09/suites_v012.py`); smoke on dev 101 at `per_cue` 8:

| suite | result |
|---|---|
| **leak** (corrupted answer table to the learner; rewards and scoring true) | A 0.875 = 0.875: no answer channel is used |
| **carrier** | A after B 0.556 (small budget); A's blocks ablated 0.521; blocks + dense organ ablated **0.229 = chance** (the full ablation fails as required) |
| **r1x** (clamp released, free-run, decode) | trained **0.847** vs untrained **0.576** (+0.27); null p95 0.22. The untrained body is above chance, so the criterion must be the gain over untrained. |
| **r3x** (48 distractor episodes: novel random patterns, random 25% reward, plasticity on; + 3 sleeps; then fresh-process restart) | A 0.875 → **0.694 (71% retained). It CAN fail, and does at small budget.** The organism partly learns noise and consolidates it. |

→ **D66:** these four suites at full budget on dev 101–104 (queued after D65).

## D65: V012a vs V012b, 21 seeds (spent 61–65 + dev 101–116), pooled 5 draws

| | R4 (gain kept ≥ 0.8, B ≥ 0.7, all draws) | R5 per-cue | post-sleep per-cue | failures |
|---|---|---|---|---|
| V012a (write gating) | 20/21 | 20/21 | 20/21 | 110 gain kept 0.718; 112 revision new = 0 |
| V012b (+ fixed-boundary centroid check) | 21/21 | 17/21 | 17/21 | 61, 104 genuine revision BLOCKED (new = 0); 111 worst drop 0.292; 112 as V012a |

- **V012b's fixed boundary blocks genuine revisions.** With k = 2–3 failing presentations the centroid overlap is too
  noisy to sit above a boundary set for averages, and V012b clears the run after a block, so evidence never accumulates.
- → **V012c:**
  - a one-sided test at the gate's own α: the failing presentations' mean match to the own centroid must not fall
    below the own presentations' mean by more than z_α·σ_own/√k;
  - a failed check DEFERS the reopen (evidence keeps accumulating) instead of clearing it;
  - failing presentations older than τ_w leave the window.

## D68: seed 112's failed revision under V012a (trace)

The revision budget is 10 presentations. Episodes 1–3 failed and reopened register 4; episode 4 explored a = 0 and failed.

- **Episode 5 was a noisy presentation.** It matched EVERY carved register at ≤ 0.454, below θ_new, so it recruited a
  fresh register 12. Register 4's key was intact: it matched episodes 4 and 10 at 0.66 and 0.64.
- **Episodes 5–9 went to register 12.** Its key, written from the cue, now competed with register 4's. Register 12 was
  rewarded once at the new answer (a = 1, episode 6), but as a FORMING register it does not hold a single success, so
  it explored 0, 2, 3.
- **Episode 10:** register 4 (revising, with 2, 0 and 3 eliminated) was one step from the answer when the budget ran out.

**Mechanism:** a revising stimulus split across two registers. Neither got enough evidence in 10 episodes. This is a
trajectory-level fragility (the presentation noise at that moment), not caused by write gating. V011d's trajectory
simply did not hit it on 112.

Possible fixes, noted and not yet implemented:
- recruit only when the stimulus is NOVEL to the revising memory's identity, not just below θ_new for one presentation;
- win-stay for forming registers.

## Suite rework + smoke (dev 101, `per_cue` 8, V012c, pooled 5 draws)

- **r3x controls added.**
  - Maintenance disabled: the state BEFORE the sleeps, restarted fresh.
  - Pre-learning checkpoint, and memory reset.
  - r3i = the v0.11 idle protocol, scored pooled.
  - The restart evaluator `r3_restart_eval_v012.py` is new and pooled. The v0.11 `r3_restart_eval.py` was restored to
    its code of record.
- **r3x smoke:**

  | state | A | gain kept |
  |---|---|---|
  | after A | 0.85 | — |
  | after 48 distractor episodes, BEFORE sleep | 0.85 | 100% |
  | after the 3 sleeps (fresh-process restart) | 0.744 | 83% |
  | pre-learning / memory reset controls | 0.233 | 0% |

  **The distractor experience itself did not touch A; the SLEEPS consolidated it and cost A 17% of its gain.**
  Maintenance consolidates whatever was experienced, including incoherent random-reward noise. The Gate lists
  "maintenance disabled" as a must-fail R3 control. Here it is the opposite: maintenance is the forgetting channel.
  This is a substantive finding for "learn what coheres". The consolidation weights should not let incoherent
  experience into the slow store.
- **carrier 2×2 smoke:**

  | ablation | A | A gain kept |
  |---|---|---|
  | none (after B) | 0.590 | 58% |
  | A's registers | 0.531 | 48% |
  | slow store (dense + rule organs → pre-A) | 0.364 | 21% |
  | both | 0.253 | **3% (chance)** |
  | irrelevant (B's) registers | 0.590 | 58% (no effect; specificity holds) |

  B falls 0.465 → 0.333 when the slow store is ablated (it holds B too). A is carried REDUNDANTLY: no single carrier
  ablation reaches chance; the full one does.

**Registration drafts** (not final; criteria wait for D66/D67 and Michael's choices):
- `gate_v012.py`:
  - arms: candidate; v011 paired; no-identity-check; no-write-gating; one-mismatch (α = 1, no check); no-hop; twin; kv;
  - the candidate's native suites run as 4 parallel jobs, with rows merged.
- `analyze_v012.py`: PRIMARY = R1 (r1x, with an adaptation gain) ∧ R2 (+ leak) ∧ R3 (r3x + r3i) ∧ R4 (+ per-cue + carrier).

## D69: the sleep-time forgetting channel (full budget, V012c, dev 101/102)

576 distractor episodes, then 3 sleeps:

| | 101 | 102 |
|---|---|---|
| A gain kept after distraction, before sleep | 100% | 100% |
| after the sleeps | 98.5% | **89.8% (below the R3 bar)** |

Restoring single components from the pre-sleep state:

| restored | 102 |
|---|---|
| dense T | 89.8% |
| T_rule | 81.3% |
| registers' couplings C | 89.8% |
| **prototype/familiarity table** | **100%** |

- The dense organ's EP sleep was REJECTED by its own cold commit at every sleep, so it is not the channel.
- **Two defects in the v0.9.2 prototype table:**
  1. **Forced absorption.** Past N_PROTO_MAX = 32, a rewarded observation that matches nothing at θ* is still added
     to the best same-action prototype at ANY match, including A's prototypes.
  2. **Single observations set familiarity.** θ_fam = ½(median self-match + MAX different-action pair overlap). The
     max over a growing set of random one-observation prototypes rises (multiple comparisons), so A's cues stop being
     familiar and lose the register read.

  V010h's fine identity table has the same max-over-pairs threshold.
- **→ V012d (the K_MIN rule, "no single observation counts", applied to familiarity):**
  - observations join only at ≥ θ*; when the table is full they replace the oldest unconfirmed (one-member)
    prototype, or are dropped;
  - only confirmed prototypes (≥ 2 members) enter P_unit, θ_fam and the identity read/threshold.
  - The rule organ already gives < 2-observation sites weight 0.

**D70:** r3x for V012d on 101/102 (full budget). D66 (suites) was re-queued for V012d after D67.

**D70 (V012d r3x, full budget):**

| seed | gain kept after distraction + 3 sleeps + fresh-process restart | V012c |
|---|---|---|
| 101 | 98.7% | 98.5% |
| 102 | **98.6%** | 89.8% |

Maintenance-disabled 100%; pre-learning 0%. **The prototype hygiene closes the sleep-time forgetting channel.**
→ D71: V012d bandit robustness on 21 seeds (queued after D66).

## D67: V012c (one-sided deferring identity test), 21 seeds

| criterion | result | notes |
|---|---|---|
| R4 | **21/21** | — |
| per-cue R4 (pooled worst A-cue drop after B) | **21/21 < 0.25** | max 0.167 on seed 65; seed 61 0.025, so cue 3 is protected |
| R5 per-cue | 18/21 | genuine revisions BLOCKED on 107, 112, 113 (new = 0; 112 and 113 never reopen) |

V012a lost only 112 on R5. **The identity test protects A but costs genuine revisions.**

Hypothesis: deferral keeps earlier misroute failures (B cues) inside the failing window, so the real rule change
arrives with a mixed failing set that fails the test. **→ D72 traces 113 and 107.**

## D72–D74: blocked revisions and the identity test's statistical limit

**D72 (V012c trace, 107 and 113).** The hypothesis that contamination by earlier misroutes blocked the reopen was
WRONG. The failing window held ONLY the revised cue's presentations (k = 3..9), and their mean match to the own centroid
(0.667–0.704) sat 0.004–0.022 under the floor at every check. The cause is in-sample bias: each own presentation is part
of the centroid it is scored against. For n = 32 and typical overlaps this inflates the own mean by ≈ 0.025; the
failing presentations are out-of-sample.

**→ V012e (= V012d + LEAVE-ONE-OUT own statistics), the unbiased test.**

**D73 (V012e).** Both revisions now go through at the first check (k = 3: failing 0.667–0.670 vs floor 0.647):

| seed | new rule |
|---|---|
| 113 | 1.00 |
| 107 | 0.958 |

**D74 (V012e, seed 61).**
- The misroute group (B cues 25/26) now PASSES the test, and the memory reopens (t = 609).
- Cue 3 still ends at 0.958 after B, because its own later presentations re-established the memory. The protection
  came from recovery, not from the check.

**The limit is statistical, not an implementation defect.**
- Cue 26 overlaps cue 3 at ≈ 0.60 against cue 3's own LOO ≈ 0.67 (σ ≈ 0.07).
- Separating them at α = 0.01 needs z·σ/√k ≤ (0.67 − 0.60)/2, i.e. k ≈ 20 failing presentations; the reopen fires
  at k = 2–3.
- An unbiased identity test cannot both admit genuine revisions within W1's 10-episode budget and refuse genuinely
  similar new stimuli. V012c/d "won" seed 61 only through the in-sample bias that also blocked 3/21 genuine
  revisions.

**Candidate → V012e** (unbiased). Per-cue R4 is measured honestly on 21 seeds:
- D71: V012e robust;
- D75: G2 + chain on 101–108 (prototype hygiene touches familiarity);
- D66e: the Gate suites for V012e.

All are queued after D66 (V012d suites).

## D66: the v0.12 Gate suites at FULL budget (V012d, dev 101–104, pooled 5 draws)

| suite | 101 | 102 | 103 | 104 |
|---|---|---|---|---|
| leak effect (A native − A with corrupted answer table) | 0 | 0 | 0 | 0 |
| carrier: A kept after B | 0.987 | 1.000 | 0.993 | 0.996 |
| — A's registers ablated | 0.774 | 0.935 | 0.785 | 0.862 |
| — slow store ablated | 0.973 | 0.921 | 0.948 | 0.961 |
| — **both** | **0.007** | **0.077** | **0.009** | **−0.026** |
| — irrelevant (B's) registers | 0.987 | 1.002 | 0.993 | 0.996 |
| — B after the full A ablation | 0.961 | 0.965 | 0.953 | 0.979 |
| r1x trained / untrained (p) | 0.951 / 0.576 (0.005) | 0.840 / 0.521 | 0.889 / 0.444 | 0.646 / 0.458 |
| r3x retained (fresh process) | 0.971 | 0.989 | 0.987 | 0.993 |
| — maintenance disabled / pre-learning / reset | 1.0 / 0 / 0 | 1.0 / 0 / 0 | 1.0 / 0 / 0 | 1.0 / 0 / 0 |

- A is stored REDUNDANTLY: in its registers AND in the slow store; either alone holds most of it.
- The full ablation returns A to chance while B is spared, so the carrier identification is specific.
- r1x: the adaptation gain is +0.19…+0.44; seed 104 is the weakest (trained 0.646).
- Maintenance is not needed for retention (structural memory), as in v0.11: the maintenance-disabled control stays
  descriptive.

## D71: V012e (candidate), 21 seeds (spent 61–65 + dev 101–116), pooled 5 draws, worst over draws

| | V012a | V012c | **V012e** |
|---|---|---|---|
| R4 (gain kept ≥ 0.8, B ≥ 0.7) | 20/21 | 21/21 | **21/21** (min 0.823, seed 65) |
| per-cue R4 (pooled worst A-cue drop < 0.25) | not measured | 21/21 | **21/21** (max 0.167, seed 65) |
| R5 per-cue | 20/21 | 18/21 | **20/21** (112 only: D68 split revision) |
| post-sleep per-cue | 20/21 | 18/21 | **20/21** |

Seed 61 under V012e: 2 reopens (the misroute one and the genuine one). Cue 3's drop is 0.033: it is re-established by
its own presentations.

**D75 (V012e, dev 101–108):**
- **G2:** 0.896 / 0.819 / 0.882 / 0.854 / 0.882 / 0.910 / 0.889 / 0.875. Min 0.819, mean 0.876 (v0.11 dev min 0.812).
- **Chain (R6):** 0.958–1.0, with A-only 0.17–0.26 and B-only 0.16–0.38, so R6 holds 8/8.

Prototype hygiene leaves generalization and chaining intact.

**Harness smoke** (seed 201, `per_cue` 8, 4 workers):
- `gate_v012.py` → `analyze_v012.py`, EXIT 0, wall 50 min.
- The first smoke caught a real bug: ablation classes built with `type()` in `__main__` cannot be pickled for the
  fresh-process restart. They now live in `ablations_v012.py`.
- Estimated registered wall: ≈ 8–9 h.

**D66e (V012e Gate suites, dev 101–104): identical to V012d's D66 table** (leak 0; full carrier ablation −0.03…0.08
with B spared; r1x gain +0.19…+0.44; r3x 0.971–0.993). No reopen event touches these suites on these seeds, so the
leave-one-out change is inert here. **Dev phase complete; the candidate is V012e.**

---

## Post-registration: the v0.12 registered run and Review (Work lmw2-e8c7e94a; Review 4ef1dcb5 PASS)

**PRIMARY FAILED, on R3 only.** Seed 73's interference retention is 0.836 (630/720, 35 trials short); its idle retention
is 1.0.

| | result |
|---|---|
| R1, R2, R4 | 5/5 |
| R5, R5_SLEEP, R6, ROBUST_G2, GEN, HOP | pass |
| EVIDENCE_GATE token | +0.171 (robust, all 5 seeds positive) |
| IDENTITY token | +0.088 (only via seed 73) |
| PROTO token | +0.020, FAIL (only because of seed 73) |
| v011 paired, seed 73 | 0.321 |

**Corrections to this record (Review P2-2):**
- **D69 was incomplete.** On dev 101/102 the dense-organ sleep was rejected by its cold commit, but the commit
  validates against the ARCHIVE. The 128-entry FIFO archive is flushed by the distractor phase (about 144 rewarded
  distractor entries). On seed 73 the dense sleep is ACCEPTED against that noise archive and moves T.
  - The Review's restores (seed 73): dense T → 0.975; prototype/familiarity state → 0.972; T_rule and C → no effect.
  - BOTH channels operate. θ_fam still rises at the first sleep (0.568 → 0.64–0.68), even with confirmed-only
    prototypes, since distractor prototypes can reach 2 members.
- **D70 overclaimed.** "Prototype hygiene closes the sleep-time forgetting channel" held on 101/102 only. On seed 73's
  trained state, 2 of 6 distractor draws fail (0.836, 0.783).

**Other Review findings for the next leg:**
- **P2-1. R1 (released-clamp decode) is NOT outcome-contingent.** Shuffled-reward organisms decode the released cue at
  0.90–0.96: plasticity on the body creates cue echo whatever the reward. Seed 75's gain is not robust (mean 0.082 over
  5 draws). The "trained − untrained" design was wrong. The comparator must be the shuffled-outcome organism, or R1
  must be redefined.
- **P2-4.** The leak control is structural (no learner reads `.rule`). It is a code-level guarantee, not an empirical
  must-fail.
- **P2-5.** A is carried redundantly (registers and slow store). Only the union ablation removes it.
- **The identity check is NOT inert under interference.** Without it, A memories get reopened and superseded by
  distractor failures (4/5 seeds; seed 73 cues 4 and 5 fall to 0.125 and 0.308). My "expected null" prior (0.20) was
  wrong. D74 (the similar-stimulus limit) still stands; it is a different case.
