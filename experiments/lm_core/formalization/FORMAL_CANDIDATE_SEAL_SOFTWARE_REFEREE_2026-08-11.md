# Formal-candidate seal and checker — fresh software referee

Date: 2026-08-11

Work: `LMWORK-0015`

Reviewed commit: `0b8b30a1d2e527f3c016de7386ee2198e9ef44a7`

Submission event: `20260811T065715Z-LM-CORE-RIG-decision-f3464ff96331`

Verdict: **FATAL**

This is an independent, read-only adversarial review of the exact submitted
candidate. It grants no theorem, evidence, integration, rung, scientific, or
promotion credit.

## Blocking findings

1. **The required real MCP integration fails after submission.** The
   disposable integration fixture copies `LMWORK-0015` with its live
   `queue_state = submitted`, then attempts to claim it. This was hidden when
   the exact MCP 2.0 runtime was absent and the test skipped. The repair must
   reset only the disposable fixture to `ready`, leave the live item submitted
   or blocked, and exercise the integration test with the pinned runtime.
2. **Request filename and request substance can disagree.** A valid formal
   request A copied unchanged beneath another valid digest filename B is
   accepted by `lm-formal-check` when looked up as B. The loaded request's
   internal `request_id` and `request_sha256` must both equal the lookup and
   filename identity before any receipt lookup or disabled-state response.
3. **Candidate declaration provenance is unbound.** The checker imports the
   chosen candidate modules, then accepts caller-named declarations reachable
   through those imports. It does not prove that a chosen candidate source
   defines each declaration. The repair must bind every declaration to exactly
   one selected candidate module using Lean's defining-module information (not
   text grep, namespace resemblance, or `#check` reachability), and record the
   defining module and source path. Seal time should also reject already
   registered proof declarations presented as candidate output.

Until finding 3 is closed, live Lean execution must remain disabled and the
honest scope is only “a named reachable declaration can be checked,” never
“the candidate declaration was verified.”

## Defenses that passed

- Strict Foundation validation passed at the reviewed descendant.
- The focused formal suite passed five of five tests.
- The MCP surface was exactly eleven tools and excluded caller identity
  arguments.
- Seals bound clean committed source blobs and rejected stale HEAD/source,
  extra fields, credit, promotion, and theorem-status escalation.
- The disabled checker image could not be escalated into worker-side Lean
  execution or scientific credit.

## Required repair evidence

The successor must include adversarial tests for a request stored beneath the
wrong digest, a transitively imported theorem presented as candidate output,
an existing registered theorem presented as candidate output, direct and
multi-source defining-module attribution, and the real MCP integration after
the production work item is no longer `ready`. It must remain creditless and
must receive another genuinely fresh review.
