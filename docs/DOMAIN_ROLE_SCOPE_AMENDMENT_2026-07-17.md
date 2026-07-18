# Exact non-promoting domain handoff role

Packet: `OPS-DOMAIN-ROLE-SCOPE`  
Design candidate: `81a41714e364b326a5c1a88829e0804f660ed758`  
Target packet: `PHY-FLUID-MIGRATION`

## Purpose

Permit an existing Navier–Stokes domain expert to write one durable source-audit
handoff without granting authority over Lean files, claims, packets, artifacts,
generated views, lifecycle transitions, or any other fluid document.

The authorized identity and path are exact:

- actor: `codex-ns-domain`
- role: `domain_architect`
- path: `docs/FLUID_DYNAMICS_NS_DOMAIN_HANDOFF_2026-07-17.md`

## Policy contract

`program/policy.json` declares `domain_architect` in all three relevant places:

1. `roles`, so packets may assign it;
2. `role_scoped_write_roles`, so every assignment requires an explicit
   packet-local role boundary;
3. `non_promoting_roles`, so validation fails if the role appears in any
   lifecycle transition authorization.

The role is absent from every `transition_roles` entry. Existing mutation
commands also keep their explicit role allowlists: `domain_architect` cannot
record artifacts or imports, record referee evidence, or transition a packet.
It may create its exact leased document, use ordinary read-only coordination,
and end its own session with a durable handoff event.

## Packet and schema contract

The optional packet field `role_write_scope` maps an assigned role to a unique,
nonempty list of concrete Foundation-relative paths. Globs, absolute paths,
dot/empty aliases, parent traversal, and symlink escape are rejected. Each
role path must also lie within the packet-wide `write_scope`.

For every role named by policy `role_scoped_write_roles`, validation additionally
requires:

- a nonempty packet-local role boundary;
- an assigned actor;
- no second role in that packet for the same actor, preventing a broader-role
  alias from bypassing the narrow lease.

`PHY-FLUID-MIGRATION` binds `codex-ns-domain` only to the exact handoff path.
Its final referee, built-rig referee, and adjudicator remain fresh actors.

## Runtime enforcement

At `session-start`, each requested write path must satisfy the packet-wide
boundary and equal one of the role-specific paths. A role-scoped session is
marked `role_scope_exact`; changed-path and required-path coverage then use
equality, not prefix containment. Thus a file-shaped lease does not authorize
`HANDOFF.md/child` even if the target file does not yet exist.

Before every later operation by an active write session, `authorize_session`
re-reads the current packet and policy and checks every lease again. Removing
or narrowing either the packet-wide boundary or the role boundary revokes the
existing session before generic dirty-path accounting or mutation.

Unscoped roles preserve the existing packet-prefix behavior. Existing session
records remain valid because `role_scope_exact` is an optional, type-checked
field; new role-scoped sessions always receive it.

## Adversarial checks

The focused integration test exercises these gates:

- sibling fluid document rejected despite the broad packet glob;
- `HANDOFF.md/sidecar` lease rejected;
- descendant mutation under the exact lease rejected;
- exact file creation and durable handoff accepted;
- `record-artifact`, `record-referee`, and packet promotion rejected;
- failed authorization creates no session or event;
- removal of packet-wide scope revokes an active session;
- removal of role scope revokes an active session and fails strict validation;
- assigning `codex-ns-domain` a second packet role fails strict validation;
- adding `domain_architect` to a transition fails strict validation.

Commands and results on the exact candidate:

```text
python3 -m unittest tests.test_foundationctl_integration.ControlPlaneIntegrationTests.test_role_scoped_non_promoting_domain_architect_is_confined_and_revoked
PASS

./foundationctl check --strict
PROGRAM CHECK PASS: 28 claims, 11 packets, 161 events, 18 organs, 187 Lean nodes
```

The repository-wide integration run also exposed two stale semantic-packet
fixtures whose expected `LM-SEMANTIC-EAR-MOUTH` receipt statuses/stage already
disagree with this branch before the amendment. This packet does not change
that semantic packet; those failures are not treated as a PASS or hidden.

## Review gate

A fresh design referee must attempt to break the exact-path, actor-alias,
continuing-authorization, and non-promotion invariants. A review that finds
nothing is a failed review. Only an exact-commit PASS bound to this design
receipt may transition `OPS-DOMAIN-ROLE-SCOPE` from `proposed` to `frozen`.
