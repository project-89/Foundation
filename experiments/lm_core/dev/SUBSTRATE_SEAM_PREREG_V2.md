# SUBSTRATE SEAM — PREREGISTRATION v2 (2026-08-06)

**Packet** `LM-CORE-RIG` · **author** `claude-fable` (session `20260806T185940Z-claude-fable-fe89295e`)
· **base** `31bcfe9` on `fable/lm-core-substrate-seam-2026-08-05`.

**This commit contains exactly this file. No runner, no adapter change, no result, no fixture is in
it, and none may enter the repository until this document has passed one focused review.** Git
ancestry is the proof: this preregistration strictly precedes every number it governs. The
predecessor cohort (`14ce251`, retracted to `post_hoc_development_diagnostic_unpreregistered` by
`SUBSTRATE_SEAM_CORRECTION_2026-08-05.md`) is preserved unchanged as the reviewed negative boundary.

## 1. Object and question

The BODY organ's U(1) reciprocal-drift dynamics, replacing the retracted transcribed seam with
**online causal stepping**. The question is not whether the equation moves — the retracted cohort's
mathematics survived review — but whether **the court witnesses it move**: every step derived from a
traced read of its predecessor, every trajectory recomputable from its own record, and every forged
record rejected.

## 2. Seeds

- **BURNED (may not score, retained only as regression fixtures):** `1729`, `20260805`, `104729`.
- **FROZEN FRESH COHORT (scoring):** `271828`, `3141593`, `6180340`. Disjoint from every seed ever
  used in this line. Frozen here, before any runner exists.
- Instance family unchanged from the diagnostic for comparability: n = 8 sites, random reciprocal
  coupling per the existing keyed PCG64DXSM stream derivation; step size `h = 0.01`; `1200` steps;
  `h_max = 1/L` recomputed per instance with `L = √2·Σ_{i≠j}|K_runtime(i,j)|`, and `h < h_max`
  asserted at start.

## 3. The causal-stepping contract (what "online" means, frozen)

1. **Read-before-write:** step k+1 is computed only after a traced `state_read` of the step-k state,
   and each `substrate/step` write carries `data_parents` naming the step-k state event and the
   coupling event. A run emitting zero `state_read` events or empty `data_parents` is INVALID.
2. **Exact inputs in the record:** the record embeds the coupling matrix itself (not only its
   digest), the initial phase vector, h, the step count, seeds, and the stream derivation — the
   trajectory must be recomputable from the record alone by an auditor with no repository access
   beyond the record.
3. **Raw records retained:** per-step energy, gradient norm, and phase vector, content-bound by a
   single record digest; runner identity (file digest) bound into the record.
4. **Process nonce:** the run binds a fresh unique process nonce into every event; a second process
   presenting the same session must be rejected at the seam. (Closes the two-processes-one-session
   gap the ledger cannot see.)
5. **Fail-closed unchanged:** non-finite state, mixed dtypes, and `u1_body` validation are exactly
   as in the diagnostic; no weakening.

## 4. Acceptance tests (frozen; each can fail; run order fixed)

- **T1 — descent:** for every step, `E_{k+1} ≤ E_k` in exact float64 comparison (the diagnostic
  observed zero positive deltas; no tolerance is granted). One positive delta → FAIL.
- **T2 — settling:** final `‖∇H‖ ≤ 1e-8` on every scoring seed.
- **T3 — determinism:** `record_sha256` reproduced by a fresh process from the CLI for every
  scoring seed.
- **T4 — causal-forgery controls (the reason this experiment exists).** Each forgery is a fully
  resealed mutant — every digest recomputed after mutation — and **each MUST be rejected by replay
  validation**:
  - F-a: one interior energy value altered;
  - F-b: one step deleted (indices re-consecutived);
  - F-c: seed field replaced, trajectory kept;
  - F-d: coupling matrix replaced, digest recomputed;
  - F-e: entire plausible trajectory fabricated offline (correct shapes, monotone energies);
  - F-f: `data_parents` rewired to skip a step (k+1 claims k−1 as parent).
  Acceptance of ANY resealed forgery → the seam FAILS regardless of T1–T3. Replay must recompute
  the dynamics from the recorded inputs and compare, not merely re-hash.
- **T5 — trace completeness:** `state_read` count = step count; every write's `data_parents`
  non-empty and correctly ordered; verified by an independent walker, not by the seam's own code.
- **NC — dynamics negative controls (must fail):** ascending step (sign-flipped drift) must violate
  T1; step `h = 2.5 ≫ h_max` under an explicit unstable-step flag must violate T1. Their failure is
  required; their success would invalidate the run.

## 5. Falsifiers and outcome ceiling

Any of: a positive energy delta; final gradient norm above bound; unreproducible digest; any
accepted resealed forgery; any unreadable/untraced step. On full pass, BODY may move to
`development_demonstration` (preregistered + causally traced) — with `independent_validation` still
`not_reviewed` (a separate results review is required), `integration_status` still
`not_integrated`, `counts_toward_gate` still `false`. On any fail: the finding is reported as-is;
no tuning of h, seeds, bounds, or controls after this commit.

## 6. Non-goals

No SU(2), no connection dynamics, no learning, no multi-organ interaction, no rung claim, no
evidence-ledger import (v2.x is paused and is not a prerequisite for this development science).

## 7. Review gate

One focused review of this document before any runner is built. The reviewer is invited to attack:
the forgery set's completeness (is there a resealing the replay cannot catch?), the exactness of T1,
the process-nonce mechanism, and whether recompute-and-compare replay is specified tightly enough to
refuse F-e.

Co-Authored-By: Claude Fable 5 <noreply@anthropic.com>
