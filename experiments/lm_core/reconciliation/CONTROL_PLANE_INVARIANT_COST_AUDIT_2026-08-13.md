# Foundation control-plane invariant/cost audit — preliminary custody checkpoint

**Work:** `LMWORK-0052`  
**Bound baseline:** `adaeebeeef58fd2c9f5e37005272a60e891ea2bc`, tree `74809ccb205ad86cae1293ac985662b572352011`  
**Status:** preliminary source checkpoint only; not a completed audit, review, optimization, or permission to weaken a validator.

The first instrumented Foundation-test attempt was intentionally stopped. Its
per-test timing and Git-process observations were useful, but its direct
in-process strict-validation counter was not installed because the test module
loads `foundationctl` without registering it in `sys.modules`. The active audit
session and claim also altered the coordination state seen by tests whose
fixtures assume an empty bus.

The clean measurement therefore requires an empty coordination bus. This
checkpoint changes only the two audit-owned files so the source commit can make
the current claim authority stale, allowing a no-registry-change claim
abandonment and terminal handoff. A fresh, corrected, read-only benchmark will
then run without a session or claim. The final candidate will replace this
checkpoint with:

- the complete 64-family invariant-to-incident/adversary ledger;
- per-test wall and CPU measurements;
- process-tree peak RSS and subprocess/Git/Foundation command counts;
- explicit strict-validation accounting and its observer limits;
- exact environment, command, source, output, and cleanliness bindings;
- the four-gate/five-object target and independently reviewable successor slices.

No implementation, schema, policy, test, CI, Lean, generated-view, scientific,
event, or historical authority byte is changed here. No invariant is inferred
redundant from cost, and no scientific execution, promotion, or credit is
authorized.
