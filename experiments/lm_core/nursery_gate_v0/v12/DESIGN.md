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
