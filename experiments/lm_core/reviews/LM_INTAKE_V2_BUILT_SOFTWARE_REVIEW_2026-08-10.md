# Living Mind intake v2 — built-software review

Date: 2026-08-10

Reviewer: `fresh-lm-core-software-referee`

Role: `built_rig_referee`

Review kind: software

Verdict: **PASS**

## Exact candidate

- reviewed HEAD: `b2be475578e3b7f3616c8e2a0c228b9ba8d4a86d`
- reviewed tree: `0178b095d4df09b697257ada38f2ffdd651b22e1`
- work item: `LMWORK-0014`
- submission event: `20260811T031813Z-LM-CORE-RIG-decision-e0e52f79eac4`

The final candidate is an exact descendant of the repaired source commit
`17ee20c3b9ba87e0318213069759982ade979d13`. The intervening commit changes only
the author handoff event and generated views; it does not alter `foundationctl`,
the intake registry or schema, MCP code, launchers, or tests.

## Adversarial history and closure

The review did not begin green. At `f2a0838596d4b52a9f5a55a4dbc54015a9dc7ed1`
the candidate remained **FATAL** because the broker-owned source check compared
paths by exact equality. A concrete `program/events/<event>.json` descendant
therefore remained admissible as an intake source.

Commit `17ee20c3b9ba87e0318213069759982ade979d13` closed that defect with a
prefix-aware exclusion. Fresh boundary attacks rejected:

- a real committed `program/events/*.json` child;
- the `program/events` directory token;
- deeper event descendants;
- backslash-normalized descendants;
- doubled-separator and `..` aliases; and
- the exact intake and work-registry paths.

The earlier load-bearing defects were also rechecked as closed:

1. Intake is a durable broker capability of a valid active Living Mind claim,
   rather than being hard-coded to the now-submitted implementation work item.
   The event role must be claimable for the recording work.
2. Under the shared lock, each call reloads and validates the live intake
   registry and receipt set before deriving its next ID. Sequential calls from
   the same stale launch context append distinct IDs (`LMINTAKE-0002` then
   `LMINTAKE-0003`) without losing the predecessor or its event.
3. Caller-supplied identity, authority, packet, session, claim, source digest,
   credit, action authority, and execution authority remain absent from the MCP
   arguments and are derived by the broker.
4. The real stdio MCP integration path invokes `intake_record`; the declared
   surface remains exactly nine explicitly annotated tools.

## Validation

- `./foundationctl check --strict`: PASS — 30 claims, 19 packets, 491 events,
  18 organs, 263 Lean nodes.
- `./foundationctl render --check`: PASS at the exact reviewed HEAD.
- `python3 -m unittest experiments.lm_core.tests.test_intake -v`: PASS, 6/6.
- `python3 experiments/lm_core/command_center/mcp_server.py --self-check`: PASS;
  nine tools, no exposed identity arguments, command/scientific execution false.
- Focused path-boundary probes: PASS as enumerated above.
- The optional live-runtime MCP integration is present and calls the intake
  tool; it is skipped in an environment that does not supply the separately
  pinned `FOUNDATION_MCP_PYTHON` runtime.

## Scope and limits

This PASS certifies only the source-bound, append-safe, creditless intake
mechanism and its bounded MCP surface. An intake record is not evidence, a
scientific result, executable work, review, adjudication, claim or rung credit,
or permission to run anything. Its source must already be a committed
Foundation blob inside the active work item's declared scope. Human scoping and
a separate lifecycle remain mandatory before an atom can become work. This
review performs no adjudication and grants no scientific or execution authority.
