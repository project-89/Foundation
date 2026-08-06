# SUBSTRATE SEAM v2 — INDEPENDENT RESULTS REVIEW (2026-08-06)

**Verdict: PASS-WITH-NARROWING.** BODY has genuinely earned `development_demonstration`
(preregistered + causally witnessed). Reviewed objects: seam `324b0f0`, results `e7c17b7`,
custody `ac9c4df`; contract `00ff9fa` + `00d2870` + `0930d6b`. This record is the durable review
event; it grants development-tier standing only — `independent_validation` remains `not_reviewed`
in the Foundation sense, `integration_status` `not_integrated`, `counts_toward_gate` false.

## Independently confirmed
Clean prereg-first lineage through `ac9c4df`; all three trajectories replay exactly; 3,602 events
and 2,400 receipts per seed; zero positive energy steps and matching final gradients; all six
resealed forgeries pass structural validation then fail semantic replay; the independent walker
passes genuine traces and rejects the transcribed fixture; 83/83 tests; `check --strict` PASS
(30 claims, 19 packets, 422 events, 18 organs, 255 Lean nodes).

## Narrowings (binding on how this result may be described)
1. **Seed `271828` was construction-exposed.** The honest phrasing is **two blind seeds
   (`3141593`, `6180340`) plus one exposed seed (`271828`)** — NOT "the cohort ran once, unseen."
   It does not overturn the deterministic result (the trajectory is a fixed function of the seed;
   there was nothing to tune), but "ran once blind" is retired.
2. **F-f is rejected by causal-parent traversal, not numerical physics.** The forgery set is
   caught by two distinct mechanisms — five by recompute-and-compare, one (rewired `data_parents`)
   by the parent-graph check. Both are real; they are not the same guarantee.
3. **A6 stands.** This proves equation-consistent, read-parented execution *records*. It does not
   prove external wall-clock attestation — a valid online run and an exact offline reenactment of
   the same map are indistinguishable to replay. That residual is carried by custody.
4. **The mutable status registry invalidates the execution-time registry digest.** Historical
   records must validate against **their bound execution manifest**, not today's `mechanisms.json`.
   This is the chassis defect repaired next.

## Disposition
Do not rerun BODY. This PASS is recorded. Next: one chassis repair separating immutable execution
manifests from mutable status/review state (narrowing 4), then build RETENTION as the next
isolated adapter.

Co-Authored-By: Claude Fable 5 <noreply@anthropic.com>
