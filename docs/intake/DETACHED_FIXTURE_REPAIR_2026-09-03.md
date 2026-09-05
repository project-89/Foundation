# Detached-checkout fixture repair — 2026-09-03

This is separate, user-authorized control-plane work under `OPS-DETACHED-FIXTURE-REPAIR`.
It does not reopen any retired operations packet and does not change nursery code.

## Defect and custody

The nursery source-adoption attempt `nursery-finite-law-bridge-592427e8-20260903-v1`
failed its single positive suite at candidate
`592427e858620dd6edeb03ce5e70f7ec48967b4b`, tree
`fbb388b70d807ca56ecdd36df884da28a8656531`.
The lifecycle fixture ran `git branch -M codex/integration-a` after cloning a
genuinely detached candidate, so Git refused to rename a nonexistent current
branch. The old fuse, attestation, log, report, and candidate remain immutable.

## Bounded repair

Create the test-local branch at the cloned HEAD. Preserve the candidate commit,
tree, source refs, and every downstream lifecycle assertion. Add small real-Git
regressions for both attached clones and detached candidate commits that have no
named source head pointing to them. A detached checkout at an ordinary branch tip
is insufficient coverage because clone may reattach it.

Run the focused regressions and original lifecycle test as developer checks.
Do not run full CI to reproduce the old failure. Obtain independent FATAL-capable
review, then integrate with the nursery ancestry and fresh deterministic
projections. Any final source-adoption candidate needs its own exact green
readiness receipt before one new fused certification attempt. Do not retry the
failed candidate, bypass a gate, or move main manually.

## Exclusions

No production controller, policy, schema, Lean source, nursery source, proof pins,
experiment parameters, scientific ledger, runtime behavior, claim status, or
gate requirements change. Qualification registration and execution remain a
separate post-adoption engineering workflow.
