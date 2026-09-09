# Published handoff guard failure, preserved without retry

The one preparation handoff with --render-generated returned exit 2 after
publishing event
program/events/20260909T091735Z-FND-LEAN-MIND-BRIDGES-handoff-28f4c7a0b2e1.json
and closing lease 20260909T090028Z-codex-sol-3e34bdf1. Its exact observed error:

> ERROR: rendered handoff publication completed at event program/events/20260909T091735Z-FND-LEAN-MIND-BRIDGES-handoff-28f4c7a0b2e1.json and closed session 20260909T090028Z-codex-sol-3e34bdf1, but render authority or generated output changed before post-publication verification; do not retry the handoff, run strict/render recovery

This is transcribed tool output, not a separately authenticated raw log.
The controller hides the underlying guard exception; the exact moving input
was not identified. No concurrency or source-defect diagnosis is asserted.
The event, session closure and two changed generated program views were
preserved; there was no repeated handoff, rollback, permission change,
controller repair, or generator rewrite.

Read-only recovery checks on the published state both returned exit 0:

- foundationctl check --strict: 31 claims, 21 packets, 1957 events,
  18 organs, 560 Lean nodes; PROGRAM CHECK PASS.
- foundationctl render --check: PROGRAM VIEWS CURRENT.

These are observed owner outputs, not independently byte-authenticated logs.
The event and its already-current views were committed unchanged at 37eeea1c.
No repair write was necessary. A new documentation-only integrator lease,
20260909T091919Z-codex-sol-f7fde136, was opened on the clean worktree to record
this incident and archive later integration evidence. It is not a new proof
attempt or release attempt. The independent reviewer receives this record;
exact owner readiness and the unchanged single-use controller still apply.
