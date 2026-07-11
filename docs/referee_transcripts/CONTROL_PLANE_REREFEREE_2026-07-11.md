# Foundation control plane re-referee — 2026-07-11

**Reviewed commit:** `22fed8b61aec289b23b93537590e3c2832a87d77`  
**Referee:** fresh adversarial context (`fresh-control-plane-referee`)  
**Verdict:** **FATAL** — keep `OPS-CONTROL-PLANE` at `building`.

This verdict concerns enforcement only. It does not adjudicate the Living Mind
thesis or Architecture V3.

## Repairs independently confirmed

The exact commit passed strict validation, deterministic rendering, all 13
tests, and the supplied full Lean/certificate gate. The referee independently
confirmed that the first-round exploits now fail: unassigned and colliding
roles, same-worktree double writers, path aliases/traversal/symlink escape,
cross-worktree handoff, mutation without a session, nonexistent reviewed
commits, transition without evidence, event and frozen-artifact tampering,
malformed bus records, missing/malformed certs, Foundation self-import, and
dirty parent import without an exact archived snapshot.

## Reproduced fatal bypasses

1. **Newer FATAL lost to older PASS.** Two normal post-cutover referee events
   were recorded for the same packet/role/kind. `building -> ready_to_fire`
   filtered out the newer FATAL before selecting evidence, reused the older
   PASS, and strict validation passed.
2. **Stale review reuse.** A PASS reviewed `22fed8b`; `foundationctl` then
   changed in a later commit. The later tree still transitioned to
   `ready_to_fire` using the stale PASS.
3. **Leases did not bind actual writes.** A session leasing only `program`
   changed and committed `foundationctl`, then handed off successfully. A
   referee leasing only its report could also mutate the packet and event
   ledger through `transition`.
4. **Legacy backdating.** A new post-cutover packet with a self-reported year
   2000 `legacy_import` history and no events passed strict validation.
5. **Artifact-free freeze.** A design PASS allowed `proposed -> frozen` with
   zero frozen or verified artifacts.
6. **Deletable event set.** Deleting the sole durable referee event and
   rerendering left strict validation green. Content hashes caught edits but
   not removal.
7. **Advisory prerequisites.** `LM-N2-V3-CYCLE` advanced
   `referee_blocked -> proposed` while its prerequisite remained `building`.
   The global terminal-stage rule also failed to express whether a downstream
   packet requires `complete`, `void`, `refuted`, or `retired` specifically.

## Required repair gates

- select the latest applicable review before evaluating its verdict;
- bind a review to the exact candidate commit and exact artifact receipts;
- require punch-closure evidence before a `PASS-WITH-PUNCHES` can promote;
- compare committed, staged, unstaged, untracked, renamed, deleted, and
  mode-changed paths since session base against the actual lease at every
  durable mutation and handoff;
- replace timestamp-trusted legacy flags with an exact committed allowlist;
- require hashed stage-specific artifacts at freeze, ready, run, and terminal
  gates;
- enforce the event ledger append-only and validate transition links in both
  directions;
- type every prerequisite with explicit acceptable predecessor outcomes and
  enforce it both in `next` and forward transitions;
- add one regression fixture for every bypass above.

## Nonfatal punches

- `numeric` claims should require CI-executed certs like `empirical` claims.
- A mere cert-path substring in a CI comment must not count as execution.
- Scouts should be visible in the machine queue.
- External artifact display paths must not be revalidated as Foundation-local.
- A transition must validate the resulting program before it persists.

No reviewed-worktree files were modified by the referee.
