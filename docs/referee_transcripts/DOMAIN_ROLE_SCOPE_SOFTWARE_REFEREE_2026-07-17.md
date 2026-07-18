# OPS-DOMAIN-ROLE-SCOPE Software Referee Report

Verdict: PASS

Reviewer actor: fresh-role-scope-built-referee
Session: 20260718T003310Z-fresh-role-scope-built-referee-8f133b31
Review kind: software
Packet: OPS-DOMAIN-ROLE-SCOPE
Reviewed current tip: fd350a7a30342455738413c1df616c6e6fbf2e77
Implementation candidate: c3f96b8d320e950a0e1d3bbee6e37645393239a1
Manifest commit: 970eceaed89f97819106f9a96b0473738ca391d1
Built-candidate receipt: 20260718T003010Z-OPS-DOMAIN-ROLE-SCOPE-artifact-7442a33aa517

## Scope Reviewed

I reviewed the exact-domain-role software candidate for the control-plane gate
from `building` to `ready_to_fire`. The review covered:

- exact role-local lease creation and continuing authorization;
- fail-closed behavior for legacy sessions lacking `role_scope_exact`;
- denial of transition, artifact, import, and referee actions to
  `domain_architect`;
- preservation of ordinary prefix semantics for non-role-scoped writers;
- exact packet binding of `codex-ns-domain` to only
  `docs/FLUID_DYNAMICS_NS_DOMAIN_HANDOFF_2026-07-17.md`;
- cooperative, non-OS-sandbox threat boundary documentation.

## Attacks And Findings

1. Exactness at session creation: PASS.
   `foundationctl` computes packet role scopes through
   `packet_role_write_scopes` and rejects missing required role scopes for
   policy-scoped roles (`foundationctl:4023-4051`). `cmd_session_start`
   requires each requested path to be inside the packet write scope and, when a
   role scope exists, equal to one of the concrete role paths
   (`foundationctl:4130-4145`). It marks such sessions with
   `role_scope_exact` (`foundationctl:4175-4177`).

2. Continuing exactness and legacy fail-closed behavior: PASS.
   Every mutating authorization calls `ensure_session_scope_still_authorized`
   before checking changed paths (`foundationctl:4340-4349`). That function now
   refuses a role-scoped current packet when the session lacks
   `role_scope_exact is True`, forcing legacy/prefix sessions to restart
   (`foundationctl:4064-4070`). For exact sessions, `session_covers` accepts
   only the exact leased path and not descendants (`foundationctl:4203-4209`).

3. Non-promotion for `domain_architect`: PASS.
   `domain_architect` is in policy roles, but not in any transition role set;
   `role_scoped_write_roles` and `non_promoting_roles` both list it
   (`program/policy.json:189`, `program/policy.json:198-202`). Artifact and
   import recording exclude the role from their allowed role sets
   (`foundationctl:4559-4567`, `foundationctl:4651-4660`). Referee recording
   and transitions likewise use role allowlists checked by `authorize_session`
   (`foundationctl:4320-4323`).

4. Packet binding for `codex-ns-domain`: PASS.
   `PHY-FLUID-MIGRATION` assigns `codex-ns-domain` only as
   `domain_architect` and binds `role_write_scope.domain_architect` exactly to
   `docs/FLUID_DYNAMICS_NS_DOMAIN_HANDOFF_2026-07-17.md`
   (`program/packets/PHY-FLUID-MIGRATION.json:22-32`,
   `program/packets/PHY-FLUID-MIGRATION.json:46-50`). The packet-wide docs glob
   remains present, but role-local exact checking prevents the domain actor from
   inheriting that broader author scope.

5. Regression coverage: PASS.
   The focused integration test covers outside-path and descendant-path session
   denial (`tests/test_foundationctl_integration.py:1042-1068`), exact-path
   handoff success and descendant mutation denial (`:1070-1095`,
   `:1159-1169`), transition/artifact/referee/import denial (`:1097-1158`),
   packet-scope revocation and missing exact-marker denial (`:1183-1229`),
   missing role scope and actor-alias rejection (`:1231-1262`),
   non-promoting policy rejection (`:1264-1280`), and ordinary unscoped prefix
   descendant acceptance (`:1282-1315`).

6. Threat boundary: PASS with caveat.
   `program/README.md` states that `role_write_scope` exact leases are
   cooperative Foundation-relative boundaries and that the bus is coordination
   state, not a network or OS-level sandbox (`program/README.md:42-60`). This
   is sufficient for the Foundation control-plane gate, but it is not a
   security boundary against a malicious local process with filesystem access.

## Validation Reviewed

The built-candidate manifest records:

- `./foundationctl check --strict`: PASS, 28 claims, 11 packets, 168 events,
  18 organs, 187 Lean nodes (`docs/DOMAIN_ROLE_SCOPE_SOFTWARE_MANIFEST_2026-07-17.json:75-80`);
- focused role-scope integration test: PASS, 1 test in 581.262 seconds
  (`docs/DOMAIN_ROLE_SCOPE_SOFTWARE_MANIFEST_2026-07-17.json:81-85`);
- `git diff --check`: PASS (`docs/DOMAIN_ROLE_SCOPE_SOFTWARE_MANIFEST_2026-07-17.json:86-90`).

The manifest also preserves the full-suite caveat: unrelated stale
`LM-SEMANTIC-EAR-MOUTH` fixture assertions are not used as this OPS packet's
success criterion (`docs/DOMAIN_ROLE_SCOPE_SOFTWARE_MANIFEST_2026-07-17.json:92-95`).

## Residual Risk

- This is cooperative process isolation, not adversarial filesystem isolation.
  A malicious local process can still edit bytes outside `foundationctl`; the
  gate relies on committed events, path leases, and strict validation to detect
  unauthorized Foundation mutations.
- `record-import` still performs parent-source resolution before role
  authorization. The tested tracked-parent fixture reaches the role denial, so
  this is nonblocking for the required domain-architect promotion denial. A
  future ergonomics hardening could authorize earlier for faster failure.
- The review subagent originally launched for this report was interrupted after
  no output; this report is authored under the fresh built-referee actor/session
  and should be treated as the durable review.

## Conclusion

The candidate satisfies the software gate for OPS-DOMAIN-ROLE-SCOPE. It
mechanically permits `codex-ns-domain` to write only the dedicated NS domain
handoff file, denies all promoting actions to that role, fails closed for
legacy exactness ambiguity, preserves ordinary prefix leases for unscoped
roles, and documents the cooperative threat boundary. I recommend
`building -> ready_to_fire` for this packet.
