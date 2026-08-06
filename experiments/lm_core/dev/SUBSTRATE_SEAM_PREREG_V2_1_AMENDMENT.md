# SUBSTRATE SEAM PREREG — v2.1 AMENDMENT (2026-08-06)

Amends `SUBSTRATE_SEAM_PREREG_V2.md` @ `00ff9fa` by new commit (the v2 document is unchanged).
Review outcome on v2: **DEV-HOLD** — ancestry and prereg-first PASS; three mechanical
contradictions corrected here. T1's zero-tolerance rule, the fresh seeds (`271828`, `3141593`,
`6180340`), the burned set, the physics, bounds, and all remaining controls **pass unchanged** and
are not restated.

## A1 — Determinism target (corrects the T3 / nonce contradiction)

A fresh process nonce changes every event and therefore the full record digest; a fresh process
cannot reproduce it. T3 is re-targeted: **cross-process comparison binds `trajectory_sha256`** — a
deterministic digest over the ordered trajectory substance (coupling matrix, initial phase, h, step
count, seeds, stream derivation, and every per-step phase/energy/gradient value in canonical
serialization) — **excluding nonce, session, and custody metadata**. The full `record_sha256`
remains in the record but is per-run and is not the determinism target.

## A2 — Ownership (corrects the nonce-as-enforcement error)

Exclusivity is enforced by an **ordinary atomic exclusive ownership claim** (create-exclusive on a
run-scoped claim file; second claimant receives a refusal). The nonce **identifies** the owner in
every event; it does not itself enforce anything. No hostile crash/kill/security testing is in
scope.

## A3 — Two-stage replay (closes the seed-swap hole in F-c)

Replay trusts nothing embedded. **Stage 1:** regenerate the coupling matrix, initial phase, and
stream IDs **from the recorded seed** via the frozen derivation; any mismatch with the embedded
copies is a FAIL (this is what makes F-c — seed swapped, trajectory kept — fail: the regenerated
instance cannot match). **Stage 2:** recompute every float64 transition, energy, and gradient from
the regenerated inputs and compare to the record value-by-value.

## A4 — Frozen trace grammar (corrects T5's arithmetic)

Per scoring run, exactly: **1 coupling-initialization write + 1 initial-state write, then per step
k = 1..1200: one predecessor-state read + one coupling read + one successor-state write**, with
fixed parent roles (successor write's `data_parents` = {predecessor-state event, coupling event}).
Totals: 1200 predecessor reads + 1200 coupling reads + 1200 writes. Any other shape is INVALID.
T5's independent walker checks this grammar exactly and **may not import the seam's traversal or
validation helpers** — its only shared dependency is the event-log file format.

## A5 — Source binding

The record binds the **exact source bytes** of the seam, the replay implementation, and the formula
adapter (not digests alone — a digest is not executable). An auditor holding only the record can
re-run stage 1 and stage 2.

## A6 — F-e redefined, with its epistemic limit stated

F-e is a **fully resealed, internally consistent but non-Euler trajectory**: correct shapes,
monotone energies, valid digests, but at least one transition that is not the Euler step of the
recorded inputs. Stage-2 replay must reject it on the first inconsistent transition. **Stated
honestly: the court can prove transition consistency; it cannot distinguish a valid online run from
an exact offline reenactment of the same map without external attestation.** That residual is
carried by the custody layer (lease + ownership claim + event ordering), not by replay, and no
stronger claim is made.

## A7 — Unstable-control bound

For every instance in the unstable negative control, assert `2.5 > h_max` for that instance before
running it (at the diagnostic's couplings `h_max ≈ 0.025`, so the margin is ~100×; the assertion
makes it per-instance fact rather than assumption).

## Gate

Per the review: a **diff check** of this amendment only — not another broad adjudication — then
immediate runner construction and execution against v2 + this amendment. Ledger v2.x remains
paused.

Co-Authored-By: Claude Fable 5 <noreply@anthropic.com>
