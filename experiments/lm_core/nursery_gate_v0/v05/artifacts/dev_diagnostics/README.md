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
