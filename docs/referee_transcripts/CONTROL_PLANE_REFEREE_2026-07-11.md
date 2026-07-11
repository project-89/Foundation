# Foundation Control Plane Built-System Referee — 2026-07-11

**Reviewed commit:** `686164d6f8d113e0fba992a347c1762a8bce82f0`

**Verdict:** **FATAL. Do not integrate the reviewed commit unchanged.**

**Independence:** fresh-context same-model procedural separation; not an
independent security audit. The reviewer used isolated temporary repositories
and modified no Foundation files.

The skeleton was strong: claim labels were unusually honest, N2 v3 was correctly
quarantined, normal-path locks used `flock` plus atomic replacement, and generated
views were deterministic. The machinery nevertheless recorded rigor more than
it enforced it.

## F1 — lifecycle and role separation were bypassable

The reviewer demonstrated that one actor could acquire simultaneous `author`
and `referee` write sessions for one packet. An unassigned actor with no session
or lease could transition `OPS-CONTROL-PLANE`, and the same actor could record a
PASS referee event with `reviewed_commit=deadbeef`. Strict program validation
still passed.

Mutating commands trusted free-form actor strings instead of binding changes to
an active, assigned, unexpired session, role, worktree, branch and write lease.

## F2 — lease aliases and shared worktrees defeated isolation

`program/claims`, `program//claims` and `program/./claims` compared as different
scopes even though they resolve to the same directory. Two writers could hold
disjoint leases in one worktree, allowing one commit to absorb another
provider's changes. A session created in worktree A could be handed off from
worktree B, writing the event on B while retaining A's session identity.

## F3 — frozen, verified and immutable were path labels

At review time there were thirteen packet-history entries but zero transition
events; five frozen/verified artifacts but zero packet artifact hashes. Frozen
artifacts were existence-checked only. Random UUID event names did not detect a
later edit, and stages were not cross-checked against referee, executor or
adjudicator evidence.

## F4 — schemas were not actually applied

The validator compared selected schema enums but never interpreted the schemas.
Nested types, nonempty strings, filename/ID identity, evidence structure,
cert paths and interfaces were largely unchecked. Specific failures included:

- claim cert paths were not validated or required to run in CI;
- empirical claims needed no executable verdict cert;
- proven claims could reference a non-proven registry node;
- malformed bus session JSON failed leases open;
- referee `reviewed_commit` did not have to exist.

## F5 — the architecture completeness claim was false

The critical path omitted RETENTION, ARCHIVE and HOMEOSTAT even though included
downstream organs depended on them. Several organs had no interfaces, clocks
were inconsistent, and no validator checked endpoints, clocks or dependency
closure. There was no external-world boundary, environment-to-perception path,
action-to-consequence path, or source for agency goals, novelty, uncertainty,
energy, viability and temporal modulation. Yet the V2 packet began at complete,
called a path-only artifact verified, and had no referee event.

The separate architecture referee gives the scientific version of this failure
in `LM_ARCH_V2_REFEREE_2026-07-11.md`.

## Additional punches

- Parent import recorded a coherence-lattice-relative source path while the
  commit belonged to the enclosing `wayfaring` repository. It lacked the
  git-root-relative path and blob identity and accepted Foundation itself as a
  parent source.
- The CI workflow was parked under `ci/`, explicitly not installed, assumed a
  parent-repository checkout layout, and did not install the pinned Python
  requirements.
- The bus was a cooperative local mailbox, not an automatic cross-provider
  harness: it had no wakeup adapter, renewal heartbeat, authenticated sender
  session or fail-closed corruption behavior.
- `fnmatch('*')` could cross path separators in packet scope patterns.

## Required repair

1. Require a live assigned session for every durable mutation and verify role,
   packet, worktree, branch and lease.
2. Canonicalize scopes, reject dot/empty/symlink escapes and allow one writer per
   worktree.
3. Make events content-addressed and stage transitions evidence-gated: prereg
   PASS before freeze, built-rig PASS before ready, clean executor before run,
   adjudicator evidence before a terminal outcome.
4. Put hashes, sizes, commits and receipt IDs on frozen/verified artifacts.
5. Apply typed schemas and validate cert execution, registry kinds and bus
   records fail-closed.
6. Repair the Living Mind map and explicit world boundary.
7. Record parent repository identity, git-root path, blob/worktree hashes and a
   snapshot for dirty sources; reject self-import.
8. Install Foundation-root CI and add integration tests reproducing every
   exploit above.

The reviewed commit passed its eight original unit tests and local graph gates.
Those tests omitted precisely the lifecycle, concurrency, worktree, freezing and
import surfaces on which the FATALs were reproduced.
