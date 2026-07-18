# Domain-role exact-scope design referee — 2026-07-17

**Packet:** `OPS-DOMAIN-ROLE-SCOPE`

**Candidate HEAD inspected:**
`3eaeb9730fbc97c1b0dc37a0cc232ef7a6e7c48a`

**Implementation commit:**
`81a41714e364b326a5c1a88829e0804f660ed758`

**Design receipt:**
`20260717T232152Z-OPS-DOMAIN-ROLE-SCOPE-artifact-ed9a9668788a`

**Receipt-bound design SHA-256:**
`36b724a1c8c4f4886e181c1b67bc3e6c24f9600dd4da4acea71c5ed195fc62a0`

**Verdict:** **PASS for the design-freeze gate.** This is not the software
built-rig verdict and does not promote `PHY-FLUID-MIGRATION` or any fluid
claim.

**Independence:** fresh-role, fresh-context procedural separation. The referee
did not author the amendment, policy, schema, packet binding, implementation,
or tests. This remains a same-repository, same-machine review rather than an
independent security audit. The only Foundation path written by this referee is
this transcript.

## Authorization actually reviewed

The committed target packet assigns actor `codex-ns-domain` to the new
`domain_architect` role and gives that role exactly one role-local path:

`docs/FLUID_DYNAMICS_NS_DOMAIN_HANDOFF_2026-07-17.md`

The broad packet scope still serves the fluid builder, but it does not leak to
the domain architect: session creation intersects it with `role_write_scope`,
and later authorization re-reads both the packet-wide and role-local boundary.
The final fluid referee, built-rig referee, and adjudicator remain distinct
fresh actors.

## Adversarial attacks and results

### A1 — file-shaped lease used as a directory prefix

The attack requested both a sibling fluid document and
`FLUID_DYNAMICS_NS_DOMAIN_HANDOFF_2026-07-17.md/sidecar`. Both session claims
were rejected. After a valid exact-path lease was created, a descendant file
was inserted beneath that spelling; durable handoff rejected the changed path
as outside the lease. This closes the common prefix-containment escape: the
session's `role_scope_exact` marker makes changed-path and required-path checks
use equality.

### A2 — actor alias through a broader packet role

The attack assigned the exact actor string `codex-ns-domain` to a second role
in `PHY-FLUID-MIGRATION`. Strict validation rejected the packet because a
role-scoped actor cannot simultaneously hold another packet role. Session
creation also binds actor, packet, and role by exact string equality, and later
authorization rechecks the current assignment. A session from another packet
or role cannot be relabelled at mutation time.

This is an identity-governance guard, not authentication of the human behind a
new actor spelling; the coordination bus remains a cooperative local control
plane.

### A3 — stale session after authorization revocation

With an active exact domain session, removal of the packet-wide boundary was
rejected as no longer inside the packet scope. Restoring that boundary and
removing `role_write_scope` was rejected before mutation, and strict validation
also failed because policy requires a nonempty scope for every assigned
`domain_architect`. Changing a role boundary so that it no longer contains the
leased exact spelling likewise fails the equality membership check.

### A4 — lifecycle and evidence promotion

The role is present in `policy.roles` but is listed in
`non_promoting_roles` and absent from every `transition_roles` entry. Injecting
it into a transition makes strict validation fail. Live attempts to transition
the fluid packet, record an artifact, and record referee evidence were denied;
the static command audit also confirmed that `record-import` excludes
`domain_architect`. Ordinary handoff and read-only coordination remain allowed,
as intended, but cannot alter packet stage or artifact status.

### A5 — ordinary unscoped-role regression

The new exact behavior is conditional. `packet_role_write_scopes` returns
`None` for an ordinary role without a role-local map, `role_scope_exact` is
false for its newly created session, and `session_covers` retains the prior
directory-prefix rule. Existing integration fixtures continue to create and
exercise ordinary author, builder, referee, and integrator sessions. No global
conversion from prefixes to file equality was introduced.

## Verification evidence

- Focused adversarial integration test:
  `test_role_scoped_non_promoting_domain_architect_is_confined_and_revoked`
  — **PASS**, one test in `314.213s`.
- `./foundationctl check --strict` at the inspected HEAD — **PASS**:
  28 claims, 11 packets, 164 events, 18 organs, 187 Lean nodes.
- Receipt bytes independently matched the design document: 4,604 bytes and
  SHA-256
  `36b724a1c8c4f4886e181c1b67bc3e6c24f9600dd4da4acea71c5ed195fc62a0`.
- No implementation or policy drift was found after the receipt-bound design
  cohort; later commits register and hand off that cohort.

## Non-blocking punches for the software gate

1. `role_scope_exact` is deliberately optional for legacy session records. That
   is safe for this newly introduced role because no valid pre-amendment
   `domain_architect` session could exist. Before applying
   `role_scoped_write_roles` to a role that already has live sessions, derive
   exactness from the current role scope during authorization (or reject a
   missing/false marker) instead of trusting historical session semantics.
2. Add explicit focused regressions for `record-import` denial and for the
   positive control that an ordinary unscoped directory lease still covers a
   descendant. The present code supports both, but the new focused test proves
   the former only by command-list inspection and the latter only through
   neighboring control-plane fixtures.
3. State the enforcement boundary plainly in operator documentation: this is a
   fail-closed `foundationctl` lease and durable-mutation gate, not an operating
   system filesystem sandbox. A participant who edits coordination records or
   repository files behind the control plane is outside the cooperative threat
   model and must be caught by review, Git provenance, and worktree isolation.

## Disposition

The exact actor/path authorization is narrow, non-promoting, revocable, and
separated from final scientific adjudication. The design receipt may be used to
freeze `OPS-DOMAIN-ROLE-SCOPE`. A fresh software referee must still inspect the
committed implementation and close or explicitly carry the punches above
before the operations packet advances beyond its built-rig gate.
