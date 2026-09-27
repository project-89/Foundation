# v0.5 development diagnostics (unregistered, creditless, 2026-09-26)

These diagnostics cover dev seeds 101–102 only; the registered seeds were never touched.

- **Body:** Stuart–Landau amplitude-phase units on a Hermitian coupling energy (`organism.py`).
- **Energy check:** the drift is the exact Wirtinger gradient of the energy, and noiseless flow is monotone
  (`smoke_physics.py`).
- **Learner:** EP contrast of the amplitude-weighted moments ⟨w w̄⟩ (`learners.py`).
- **Reference:** the phase-only ungated learner reached A 0.57–0.76 but only 0.26–0.35 after B.
- **Rows below:** means over the 2 seeds.

| # | Change | A | B | A after B | What it showed |
|---|---|---|---|---|---|
| diag1 | amplitudes, all bonds plastic | 0.25–0.51 | ~0.33 | ~0.33 | constant-output collapse; plastic L–L bonds form a dominant output attractor |
| diag2 | L–L and P–P not plastic | up to **0.84** (λ 0.05, P–H 0.3) | 0.33–0.51 | 0.32–0.39 | A learns; no cue-selective engagement (top-module share ≈ 0.25–0.30), so B collides with A |
| diag3 | Oja recruitment | ≤ 0.32 | — | — | runaway receptive fields; every module saturates |
| wta | no learning; bistable units + inhibition | — | — | — | **winner-take-all exists**: top-module share 0.8–0.9, runner-up ≤ 0.1; but the same cue picks the same module only ~55% of the time |
| diag5 | WTA regimes, learning | up to 0.77 | 0.4–0.6 | ≤ 0.36 | one or two modules capture most cues |
| diag6/7 | **mismatch reset** (adaptive-resonance search) | 0.57–0.78 | 0.41–0.68 | up to **0.44** | modules self-organize **by outcome**, consistently across A and B; but query-time routing ≠ search-time routing |
| diag8 | reset + recruitment on all hidden units | ~0.25 | — | — | WTA destroyed: every receptive field drifts toward the average cue |
| diag9 | reset + recruitment on the **engaged module only** | **0.88–0.94** (no mismatch gate) | 0.67–0.85 | 0.21–0.37 | the best learning so far. Outcome modules stay shared across A and B, but consolidating B turns the whole module's receptive field toward the B cue, so A's cues no longer reach it |

## Next indicated step

- **Within-module competition.** Only the best-matching unit inside the engaged module consolidates, so
  different cues occupy different units of the same outcome module.
- **This is nested competition:** modules compete at one level and units compete within them. The
  hierarchical (NPD-style) structure does the work.

## Canon-based redesign (after the 2026-09-26 memory canon survey)

The redesign follows `docs/reviews/memory_retention_canon_2026-09-26/`. `SegregatedEP` ports the
validated segregated-register design:

- **Registers:** each module is a register.
- **Gated read:** winner-take-all between registers.
- **Mismatch-gated writes.**
- **Novelty quench:** committed registers are quenched on a mismatch, so a free register engages.
- **Hold:** committed registers are frozen.
- **Controls:** NO-HOLD and SHARED-read, as in the canon.

| # | Config | A | B | A after B | What it showed |
|---|---|---|---|---|---|
| diag10 | commit after 1 correct engagement | 0.42–0.52 | 0.23–0.29 | **equal to A, per cue** | **The frozen catalogue gives perfect retention.** NO-HOLD falls to 0.25 and SHARED-read to 0.22, as the canon predicts. But every register commits during A (chance-correct answers commit half-learned registers), so B has no free register |
| diag11 | commit after 3 or 6 consecutive correct | 0.51–0.64 | 0.30–0.43 | 0.26–0.49 | Commits drop (6–15) and blocked writes fall, but uncommitted A registers get taken over by B |

## The remaining bottleneck is addressing consistency

- Under noisy, masked cues, the same cue engages a different register across presentations, so each A cue
  was written into 6–9 registers.
- That produces the commit-early (capacity runs out) versus commit-late (takeover) trade-off.
- The canon's working rigs addressed registers with a steering cue (FASTSLOW_SCALING: a 14.7% cue steering
  signal from the Living-Mind steering organ), not with emergent winner-take-all under noise. That
  addressing mechanism should be ported next.

## Steering and vigilance (the canon's addressing)

- **Steering source:** LIVING_MIND_STEERING_2026-07-20. The keys are trained by EP for "arrival" of the
  cue in its target register.
- **Selector source:** FASTSLOW_SCALING Q3, nearest key with a threshold. Implemented as universal
  vigilance with search: a carved register accepts a cue only if its key cosine is ≥ ρ, otherwise it is
  quenched and the search continues; fresh registers accept any cue.

| # | Config | A | B | A after B | Consistency | What it showed |
|---|---|---|---|---|---|---|
| diag12 | steering, no vigilance | 0.23–0.30 | 0.27–0.32 | 0.26–0.30 | 1.00 | **Collapse:** steering reinforces the current winner, so every cue ends up in one register |
| diag13 | vigilance 0.5 + carving | **0.60** | 0.30 | **0.54** | **0.86** | vigilance gives consistent addressing and about 90% retention, but duplicates on noisy presentations use all 16 registers during A |
| diag13 | vigilance 0.4 / 0.5 / 0.6 + steering | 0.26–0.43 | 0.26–0.38 | 0.26–0.34 | 0.29–0.82 | **steering hurts in every setting** in this small, noisy substrate |

On steering: the canon's organ ran on a 484-site lattice with 13–26% cue content. Our 16 sensory units
with κ = 4 noise and 1/3 masking are far poorer, so the port did not transfer (a disclosed negative).
diag14 tests whether register capacity (16 → 32 → 48) is the remaining limit.

| # | Config | A | B | A after B | Consistency | Registers used A/B | What it showed |
|---|---|---|---|---|---|---|---|
| diag14 | vigilance 0.5, 32 registers | 0.52 | 0.39 | 0.42 | 0.86 | 31.5/31.5 | **duplicates expand to fill capacity** |
| diag14 | vigilance 0.4, 32 registers | 0.55 | 0.46 | 0.38 | 0.88 | 15/23.5 | B improves a little; retention falls |
| diag14 | vigilance 0.5, 48 registers | 0.49 | 0.46 | 0.38 | 0.93 | 42.5/45 | same pattern |
| diag14 | NO-HOLD / SHARED-read controls | — | — | 0.22 / 0.26 | — | — | the controls fail as the canon predicts |

**Root cause.** A register's key is carved from single noisy presentations, so it tracks the latest noisy
sample rather than the clean cue. A later noisy presentation then falls below vigilance and spawns a
duplicate.

**Indicated canon fix.** A completion-gated running-mean key (CRM, from the Nursery cue-association line:
Decisions NURSERY_CUE_ASSOCIATION_RULE_PROBE / CRM_REPAIR, 2026-08-26). The key becomes a running mean of
the cue presentations the register accepts.

| # | Config | A | B | A after B | Consistency | Registers used A/B | What it showed |
|---|---|---|---|---|---|---|---|
| diag15 | **CRM running-mean keys**, vigilance 0.5, commit after 6, 16 registers | **0.66** | **0.58** | **0.51** | 0.87 | 11.5/16 | **the best balanced result so far.** B learns and duplication falls, but A keeps only about 77%, with some A cues dropping to 0.2–0.3 |
| diag15 | CRM, vigilance 0.4 / 0.6 / 24 registers | 0.54–0.61 | 0.32–0.55 | 0.41–0.47 | 0.68–0.89 | — | — |
| diag15 | SHARED-read + CRM | 0.32 | 0.36 | 0.33 | 0.55 | — | the control fails |
