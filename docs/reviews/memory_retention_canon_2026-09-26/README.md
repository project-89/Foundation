# Learning without forgetting and power-law memory: what the program already has (2026-09-26)

This survey was prompted by Michael's correction that the v0.4/v0.5 retention mechanisms were being
reinvented. The earlier mechanism harvest covered only work since 2026-08-26, so it missed the July corpus.

- **Method:** two Sonnet readers (the Foundation July corpus; the parent coherence_lattice repo) and one
  verifier. All 10 verified claims were confirmed; 4 were narrowed.
- **Narrowing:** several Lean files self-label as "Rung 0 scratch", meaning sorry-free but not promoted.
- **Raw findings:** `survey.json`.

## The program's answer to learning without forgetting

- **Forgetting on a shared variable is forced.** `RetentionPlasticity.lean` proves
  `retention_forces_zero_plasticity`: in one shared variable with overlapping codes, perfect retention
  forces zero new learning. This is exact, with no smallness hypothesis.
- **The only proven escape is segregation** (`segregated_escape`).
- **Selective or importance gating of a shared variable is futile.** SELECTIVE_PLASTICITY (parent repo,
  2026-07-20) tested uniform, top-k sparse, threshold, Fisher-EWC, combined, and Fiedler-structural gating;
  0 of 40+ cells passed.
- **Rehearsal into a shared medium also fails** (TWO_VARIABLE_SUBSTRATE, CONTINUAL_LOOP).
- **Validated escapes** (parent repo, preregistered, same oscillator family):
  - *Segregated registers:* retention holds at 1.000 through 8 tasks in a live loop (CONTINUAL_LOOP). A new
    item carved into its own register kept 8/8 priors (FACTORIZED_SUBSTRATE).
  - *Coupling budget:* independence holds only while inter-register coupling stays below about 0.3–0.4× the
    module's hold barrier.
  - *Gated registers:* 4 registers on one medium can be addressed by a cue steering signal with no oracle
    (FASTSLOW_SCALING). Catalogue protection is scale-free, but the novel-carving hyperparameters do not
    transfer across sizes.
- **The write law, in Lean** (sorry-free; some files are scratch tier):
  - Protected-innovation and ridge writes preserve old readouts exactly, with λ as the retention–plasticity
    dial.
  - An approximate version bounds forgetting for imperfect physical writes.
  - An 8-term ledger ties centered EP to the protected write.
- **Commit discipline.** `ThermalEpochCapitalLegality.lean` provides hot exploration followed by a cold
  reconsolidation receipt: commit only with protected-retention evidence, otherwise roll back.
- **Mismatch-gated writes (SH05, Lean).** A correct prediction opens no write. The retention proof relies
  on A and B occupying disjoint cells.

## Power-law memory

- **Lean.** `PowerLawMemoryHorizon.lean` proves that a power-law kernel with exponent ≤ 1 gives a divergent
  horizon, while an exponential kernel's horizon stays bounded. `SpatialTemporalMemoryBridge.lean` gives
  the conditional QLRO scaling bridge.
- **Empirical.** EDGE_MEMORY_V2 (2026-07-05) confirmed scale-free memory in a marginal/critical QLRO coupling
  band of a 2D XY lattice. The v1 null turned out to be instrument bias.
- **Correction (verified 2026-09-26):** the survey reader claimed this verdict lived only on an unmerged
  branch. That is wrong. It is on Foundation main (`docs/EDGE_MEMORY_V2_VERDICT_2026-07-05.md`, with code
  and results in `experiments/ep_kuramoto/edge_memory_v2*.{py,json}`). What is stale is the parent repo's
  `coherence-lattice-compression/docs/analysis/MECHANISM_AUDIT_2026-07-22.md`, which still calls the
  experiment un-run.
- **Scope.** This is persistence of the substrate's own activity (working memory, timing). It does not
  retain learned couplings across tasks. The critical-carry follow-up was AMBIGUOUS.

## Warnings

- **The two-timescale ratchet failed in production.** The K_slow/K_fast ratchet in `lattice_engine` froze in
  some configurations and outran bridge protection in others.
- **Depth does not add retention.** Depth alone did not raise memory on the tested vehicles
  (DEPTH-NEUTRAL). The idea that each nested tier adds its own memory band (H-MEM) is untested.
- **Unwired mechanisms are a recurring pattern.** MECHANISM_AUDIT 2026-07-22 records that mechanisms
  validated in scout rigs keep being left unwired.

## What this means for v0.5

- **v0.5's forgetting is the forced regime.** Task B consolidates into the shared receptive field of A's
  module.
- **The canon-based redesign:**
  - keep the amplitude WTA and the mismatch gate;
  - the gate selects **which segregated register** within the winning module to write, under the
    inter-register coupling budget;
  - the write law is the ridge protected-innovation update;
  - commit or roll back on a protected-retention check;
  - acceptance tests are the no-hold, shared-vs-gated-read and matched-displacement hostile controls.
