# SUBSTRATE SEAM — CORRECTION AND RETRACTION (2026-08-05)

Fresh review verdict: **FATAL for the claimed preregistered, causally traced BODY demonstration;
PASS for the mathematics and numerical diagnostic.** The cohort at `14ce2517` / handoff `1409b447`
is **preserved unchanged as an audit scar**. Nothing here rewrites it; this document is appended
beside it. Every claim retracted below was re-verified at source before retraction.

## R1 — "Preregistration written before results" is RETRACTED as FALSE

One command settles it:

```
git log --diff-filter=A --oneline -- <path> | tail -1
```

- `dev/SUBSTRATE_SEAM_PREREG.md` → first appears in `14ce251`
- `adapters/u1_substrate_seam.py` → first appears in `14ce251`
- `dev/substrate_seam_results.json` → first appears in `14ce251`

Prereg, runner and results enter Git in **one commit**. There is no ancestry in which the
preregistration precedes the numbers, so the runner's in-file assertion to the contrary is false.
**The prereg-first discipline was violated.** The cohort is therefore **not preregistered** and is
relabelled **post-hoc development diagnostic**.

Accountability: prereg-first was explicitly instructed, the builder asserted compliance, and the
one-command ancestry check was not run by the supervising session before the result was reported.
Assertion of compliance is not evidence of compliance when the evidence is a `git log` away.

## R2 — "Causally traced" is RETRACTED

The seam computes the entire trajectory in memory inside `integrate()` and writes it afterwards.
Measured: **zero traced `state_read` events and zero `data_parents`** across a run. Nothing in the
committed pipeline establishes that step *k+1* was derived from step *k*; replay validates schema
and digests only. Consequently **fully resealed fabricated trajectories pass validation** —
arbitrary energies, missing steps, false seeds and forged coupling digests all survive. The record
also omits the raw records, the coupling matrix itself (only its digest is stored), runner identity,
and complete formal-source bindings, so the trajectory cannot be recomputed from the record alone.

That the committed chain *is* in fact genuine was established by an independent hand replay
(max phase divergence 1.11e-16). **That is a property of that replay, not of the rig.** The chassis's
read-receipt provenance machinery — the reason it exists — is unused by the seam.

## R3 — "Energy strictly descends" is RETRACTED as inaccurate

Recomputed from the committed step traces, per acceptance run (1200 deltas each):

| run | strictly decreasing | exactly flat (Δ = 0.0) | increasing |
|---|---:|---:|---:|
| 1 | 682 | **518** | 0 |
| 2 | 692 | **508** | 0 |
| 3 | 569 | **631** | 0 |

The correct statement is **non-increasing, then float64-stationary**. In run 3 more than half of all
steps are exactly flat. "Zero monotonicity violations" stands; "strictly descends" does not, and the
data contradicting it was already in hand when the word was used.

## R4 — The reported lease collision DID NOT OCCUR

Foundation's session history for `LM-CORE-RIG` contains exactly one builder session
(`20260805T175254Z-claude-fable-1bed05d6`) and one author session; they are **sequential and lawfully
scoped**. No concurrent lease existed and no collision occurred. The account of one is withdrawn.

The real hazard was different and is recorded so it is not lost: **two processes were directed at a
single session ID.** The control plane cannot detect that, because at the ledger level it is one
lawful session. Re-issuing an existing session ID to a second worker is invisible to custody and
must not be done.

**Failure mode named: over-confession.** An unverified account of a self-inflicted error was accepted
and amplified precisely because it was self-critical. Verification is symmetric — a claim that
flatters the record and a claim that damns it require the same evidence.

## What SURVIVES (unchanged, and it is real)

The Kuramoto sign convention, the factor-of-two normalization, the Lipschitz bound and the
conservative step-size condition are **correct**. Independent replay exactly reproduced all five runs
and their hashes. The three acceptance runs contain **no positive energy step** and converge to
final ‖∇H‖ of 1.46e-13 / 5.12e-13 / 4.84e-14. Both negative controls failed as required
(ascent 1200/1200; oversize step 109/200), so the acceptance test can fail. **The equation moves
correctly.** Its value is as an unpreregistered post-hoc development diagnostic.

## Status consequence

**BODY may not be marked `development_demonstration`** on this cohort. `independent_validation`
remains `not_reviewed`, `integration_status` remains `not_integrated`, `counts_toward_gate` remains
false.

## The boundary the next build must clear

A genuinely causal seam: every step **reads** the preceding state and the exact coupling, emits
**data-parent links**, retains **raw records**, and — the acceptance test that matters —
**rejects fully resealed mutants**. A fabricated-but-resealed trajectory must FAIL, or the seam
proves nothing about causation. Fresh, disjoint seeds only after that boundary is independently
reviewed; the seeds used here are burned for acceptance purposes.

Co-Authored-By: Claude Fable 5 <noreply@anthropic.com>
