# Foundation–Hermes adapter contract

**Version:** 1
**Date:** 2026-08-22
**Status:** implemented Foundation-side contract; Hermes transport not installed
**Authority:** projection and launch preparation only; no scientific or merge authority

## Purpose

This contract turns the Hermes–Psyche–Foundation collective design into sockets
Hermes can consume without becoming a second research ledger. Foundation names
and schedules the work. Hermes may mirror cards, start an official provider
harness, track process attempts, and carry notifications. A card movement can
never grant a role, mutate Foundation state, consume a scientific nonce, accept
evidence, or award credit.

The implementation is intentionally Hermes-free. It can be tested now with a
JSON file standing in for the board. When Hermes arrives, its adapter should
map its API onto these versioned documents rather than reinterpret repository
internals.

## Boundary map

| Concern | Current owner | Adapter behaviour |
|---|---|---|
| Work identity, generation, dependencies, scope, readiness | Foundation v2 objects and scheduler | Project exactly; never edit |
| Research intake and backlog directions | Unified `researchctl intake` projection | Mirror as inert triage/todo cards; never launch |
| Exact producer/executor command | WorkSpec + `researchctl` | Prepare one preflighted invocation |
| Review, Decision, integration roles | Foundation projection | Prepare an official-harness agent bundle |
| Actor identity | Current packet role map | Derive automatically; no actor CLI argument |
| Process lifecycle, heartbeats, notifications | Future Hermes | Not implemented here |
| Scientific evidence and credit | Foundation receipts, Review, Decision | Always false in adapter records |
| Canonical settlement | One Foundation integrator | Never performed by the adapter |

One reconciliation detail matters: `researchctl plan` suppresses a Work after
its exact command has run. That is correct for preventing command replay, but
the same Work may still need software, contract, preregistration, result, or
Decision roles. Therefore the adapter projects every role from
`foundationctl lm-schedule --json`. It calls `researchctl` only when the next
role is the registered producer or executor.

## Commands

### Project the board

```bash
./foundation-hermes-adapter snapshot --output /private/tmp/foundation-snapshot.json
```

The snapshot is deterministic and content-addressed. Executable `cards` carry:

- Foundation Work and WorkSpec identity;
- exact generation and projection digest;
- Foundation stage, readiness, blocker, next role, and next action;
- projected external state;
- profile hint and resource class;
- read-count, exact write paths, and scope digest; and
- explicit `projection_only=true` and `scientific_credit=false` ceilings.

The same snapshot contains a separate `intake_cards` array. These are backlog
cards assembled by `researchctl intake list` from the native content-addressed
intake plus preserved legacy intake surfaces. An intake card contains its
provenance, status, priority, research direction, suggested paths, and exact
projection digest, but always carries `action_authorized=false`,
`execution_authorized=false`, and `scientific_credit=false`. Hermes may place
unadjudicated cards in **Triage** and adopted cards in **Todo**. It must never
pass an intake card to `prepare`; scoping and Work registration are separate
Foundation operations.

Hermes should use `card_key` as the immutable projection identity and
`idempotency_key` for card creation. The human-friendly Hermes card ID remains
presentation state.

### Prepare one worker

```bash
./foundation-hermes-adapter prepare \
  --snapshot /private/tmp/foundation-snapshot.json \
  --work lmw2-0123456789abcdef0123456789abcdef \
  --provider openai \
  --model gpt-5 \
  --profile isolated-foundation-worker \
  --preflight \
  --output /private/tmp/launch.json
```

The adapter derives the actor and packet role from the current committed
packet. A caller cannot supply them. The private launch bundle contains:

- exact Foundation commit and tree;
- Work, WorkSpec, role, actor, packet role, and profile identities;
- environment fields the trusted launcher must inject;
- a bounded task prompt;
- the exact `researchctl run` invocation for producer/executor roles; and
- an `lm-run-preflight` result when `--preflight` is requested.

For Review, Decision, and integration roles, the invocation array is empty and
the mode is `official_harness_agent`. Hermes must start the named official
provider harness with the injected identity and prompt. The agent performs the
existing Foundation role workflow and stops at the next role boundary. This
contract deliberately does not fabricate a generic Review command that
Foundation does not yet possess.

A producer/executor launch is lawful only if the exact preflight passes again
immediately before process creation. The launch bundle itself says
`foundation_mutation_authorized_by_bundle=false`; it is a checked instruction,
not a capability token.

`--snapshot` reuses a prior projection without replaying the full scheduler.
The adapter accepts it only when its stable-JSON self-digest, every card digest,
clean branch, commit, and tree still match the live checkout. One poll can
therefore feed many preparations cheaply; any canonical movement invalidates
the cache and forces one fresh projection.

### Reconcile a board projection

```bash
./foundation-hermes-adapter reconcile \
  --snapshot /private/tmp/foundation-snapshot.json \
  --cards /private/tmp/hermes-cards.json \
  --output /private/tmp/reconciliation.json
```

The input follows
[`hermes_external_cards.schema.json`](../experiments/lm_core/command_center/hermes_external_cards.schema.json).
The output contains only external actions:

- `upsert_external_projection` for a missing card;
- `reset_external_projection` when a card claims a false state or stale digest;
- `archive_external_projection` when no current Foundation projection exists.

Deleting a card cannot delete a Work. Forging a green `done` card causes a
reset toward Foundation truth. Reconciliation always carries
`foundation_mutation_authorized=false`.

## Schemas

- [`hermes_snapshot.schema.json`](../experiments/lm_core/command_center/hermes_snapshot.schema.json)
- [`hermes_launch_bundle.schema.json`](../experiments/lm_core/command_center/hermes_launch_bundle.schema.json)
- [`hermes_external_cards.schema.json`](../experiments/lm_core/command_center/hermes_external_cards.schema.json)
- [`hermes_reconciliation.schema.json`](../experiments/lm_core/command_center/hermes_reconciliation.schema.json)
- [`hermes_process_event.schema.json`](../experiments/lm_core/command_center/hermes_process_event.schema.json)

All records use Foundation stable JSON and SHA-256 content identities. No card
or launch bundle may contain credentials, OAuth tokens, private nonce reveals,
or unrestricted host paths.

## Hermes takeover checklist

Hermes can take over implementation and operation after it supplies a small
transport adapter satisfying these tests:

1. Poll `snapshot`; idempotently upsert executable and intake cards by `card_key`.
2. Store `projection_sha256` and never infer authority from column position.
3. Run `reconcile` periodically and apply only its external actions.
4. Allocate one isolated profile home and worktree per running worker.
5. Call `prepare --snapshot ... --preflight` just before dispatch. Regenerate
   once if the cached authority has moved.
6. Launch the official provider harness using the bundle's injected identity;
   do not let the worker construct identity or argv.
7. Record Hermes attempt ID, PID/session, heartbeat, exit, and delivery receipt
   as process facts linked to the Foundation card key, conforming to
   `hermes_process_event.schema.json`.
8. On completion, refresh the Foundation snapshot. Never mark scientific PASS
   because a process exited zero.
9. Reclaim a stale Hermes process only after checking Foundation session,
   activity, attempt, and receipt state.
10. Keep one canonical Foundation integrator; queue settlements behind it.
11. Treat intake as memory, not permission: a board move may request scoping,
    but only a newly registered Foundation Work can become dispatchable.

The initial operating envelope should remain 10–20 mostly read-only or Lean
workers. The pure scheduler and projection tests cover 256 disjoint lanes, but
the activation-bound production capacity remains lower until its separate
authority successor is accepted.

## Remaining Foundation-side gaps

These are explicit, finite gaps—not reasons to delay the read-only Hermes pilot:

- Review and Decision object composition still relies on an intelligent agent;
  there is no single high-level `researchctl review` command.
- The live production capacity ceiling requires a governed authority upgrade.
- Full snapshot generation still performs the authoritative scheduler replay;
  a checkpointed incremental projection is a later performance improvement.
- The invocation-boundary lifecycle still needs an explicit distinction
  between pre-command custody failure and a consumed command attempt.
- Hermes process receipts and heartbeats are typed transport facts, but
  Foundation deliberately does not ingest them as research authority.

The adapter is ready for a read-only board and supervised dispatch pilot. The
missing Hermes transport should be ordinary integration work, not an excuse to
reopen Foundation's evidence constitution.
