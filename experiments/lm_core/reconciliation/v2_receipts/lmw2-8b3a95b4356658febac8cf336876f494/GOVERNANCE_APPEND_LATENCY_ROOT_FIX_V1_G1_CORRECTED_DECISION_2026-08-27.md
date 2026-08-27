# Governance append latency root fix v1 G1 — corrected Decision

Date: 2026-08-27 (America/Vancouver)
Disposition: **CORRECTED**, generation 1 denied

## Ruling

Generation-1 Work `lmw2-8b3a95b4356658febac8cf336876f494` is
corrected. Its sealed Candidate passed the focused command and repairs the
generation-0 ref-ABA defect whenever an immutable Git view binds, but the sole
independent software Review is FATAL: initial repository-binding failure can
yield with no active snapshot and later reopen live Git. Generation 1 therefore
earns no exact-byte source qualification, protected activation, activation,
credit, or integration.

Exactly one correction edge authorizes a separately authored generation-2
WorkSpec. Generation 2 may repair only P0
`INITIAL_BIND_FALLBACK_REOPENS_LIVE_GIT`: initial binding failure must become an
explicit terminal/fail-closed state, never an unset context that can later
discover live Git. This Decision authorizes neither direct execution nor reuse
of the failed Candidate, and no activation sequel follows.

## Exact causal chain

- WorkSpec generation 1:
  `5babf1ca868099d9283bd417ddd6770c2fa3b7b2ea9d7f422415dd8f7feec617`
- Candidate:
  `a6c0329cbe534e714c0ade7fd25f444ed1ea0b503e319ee77f925abf81885049`
- Candidate commit/tree:
  `1ee85e4f9feb0388c819610c235006b8ed30b6aa` /
  `280f955aa892ea0557501d2b20477fd5bb888ed2`
- Candidate publication commit/tree:
  `d8681db7935bd065c87f7bb2a2302820d1c7a02b` /
  `15660d420df628f7eaa416180faefacae336e207`
- FATAL software Review:
  `3c46cbf2adcf3f456d3d7f6f48a6fd0bf2deeada0f430c2235b1b820784bddb3`
- Review publication commit/tree:
  `9ea87acf930167b091f0608d4b2502a80c19bdc9` /
  `55d2cd82150dcc8dcd3d4eb67e67f68b8430e48a`
- Settled Review tip/tree:
  `5bcb06531e4fda44d0a1b36bcbc45b08e1a853e3` /
  `0e21fb1dd3974058604cc8a8e1f536387877279f`

The WorkSpec, Candidate, and sole generation-1 Review bind the same generation
and rehash to their named digests. WorkSpec predecessor and authorizing Decision
bind generation 0 and corrected Decision
`14667a078e7d98f4bd8963c26c6366a2b04bdd0aac95833f3bae0f1756dc9c7d`
exactly. The preserved generation-0 FATAL Review is correction history, not an
applicable Review of the generation-1 Candidate.

## Authenticated surface and sealed evidence

The two changed source/test postimages exactly equal donor
`fc344a9ea6be52de3c3471e0cda3998b278cbf72`, tree
`0e20de7ab892ef4ff1d6e83689b51c9529c1e822`:

- `work_objects.py`:
  `fd399cfedbf36f9560a9daf81cc5bccf7377cdbcf9eeff48b507bbf653cc05d3`;
- `test_work_objects.py`:
  `845d89d8a98adad2794062455a8573abd884132df11ed80f5b7ef916f04d89f0`.

The frozen `foundationctl` postimage remains byte-identical across base, donor,
clean authority, and Candidate: mode `100755`, blob
`aef95e83423fc4f20c05b5f1d5338bff774ad5c6`, SHA-256
`19854d5382b27a5a854c3c2d91e8927fc81e60d44a2c99b5b8c77677906760a5`.
The Candidate delta is exactly the two modified postimages plus its generation-
1/full-WorkSpec-bound focused receipt.

The focused receipt rehashes to
`cf047b4b03765f825d4a3517841f4f57b369f8087a4b9e41d58aa9f429135fd1`.
Its immutable stdout and stderr identities are respectively
`8a56aa96e257b02c16535c5b3981e817352c3f11ce29202739345da59651474a`
and `5376de6e60860c610f1e6839f5680837523c07961fd0f244bd4aa22f9ac4b69d`.
The sealed output reports 16 plus 35 top-level tests, 51 total, both `OK`.
Those passing tests do not cover the terminal hostile transition and cannot be
laundered into qualification or activation.

## Static finding

When a Git view binds, generation 1 substantively repairs the original P0. It
captures raw direct-or-symbolic HEAD and sorted ref/OID/symbolic-target tuples,
requires two equal entry captures, materializes a private operation-local Git
namespace over the immutable object store, routes authority queries and the
`cat-file` worker through that namespace, rejects terminal layout/ref/HEAD
drift, and discards workers, caches, and temporary names. Its hostile tests
exercise bound-view `S -> T -> S`, same-OID symbolic retargeting,
attached-to-detached HEAD, persistent drift, and cleanup.

The outer `git_validation_snapshot` nevertheless contains one fail-open branch:

1. Initial `_remember_git_root` fails to bind a view.
2. The handler observes `(root / ".git")` absent.
3. It yields with `_GIT_VALIDATION_SNAPSHOT` unset and returns without a
   terminal repository-marker check.
4. The `.git` marker is restored while the protected body is active.
5. Subsequent `_run_git_query`, blob, and ancestry reads see no snapshot and
   execute live Git, reopening mixed-view `S -> T -> S` authority.

The WorkSpec promises that an unbindable repository fails closed and that
nested calls never fall back to live names. The absent-then-restored transition
therefore defeats the central generation-1 claim even though every bound-view
attack resisted.

## Sole authorized correction

Generation 2 must make the initial failure state explicit and terminal:

1. Before any yielded body, either require successful immutable-view binding or
   install an active operation-local unbound sentinel. Never yield with the
   ContextVar unset after an initial bind failure.
2. A sentinel may preserve historical filesystem-only precondition errors, but
   every Git authority query, blob read, ancestry read, root bind, or nested
   context under it must raise `ForensicRequired`; it must never use live Git or
   `env=None` fallback.
3. Context exit must require the repository marker to remain identically absent
   throughout the sentinel operation. Absent-then-restored `.git` is terminal.
   Authoritative public operations may instead reject initial bind failure
   before yielding.
4. Add a hostile absent-then-restored `.git` test that attempts an authority
   read after restoration and proves fail-closed behavior. Prove sentinel,
   worker, cache, temporary-view, and ContextVar cleanup on success and every
   failure edge.

No live-Git escape, unset-context yield, marker-restoration window, weakened
bound-view check, cleanup leak, or test-only accommodation is authorized.

## Frozen generation-2 surface

Generation 2 must preserve the exact three-path source surface. Only bytes in
`work_objects.py` and `test_work_objects.py` strictly necessary for the initial-
bind sentinel and hostile test may differ. The reviewed `foundationctl`
postimage remains byte-for-byte frozen. Every unaffected byte and semantic of
the generation-1 ref/OID namespace repair, bound-view ABA protection, direct/
symbolic HEAD binding, Git query/cache/worker mechanism, terminal ref checks,
and existing hostile tests remains unchanged.

Generation 2 must also preserve the exact question and claim ceiling,
dependency, read/write scope, scheduling, command identity and two focused
modules, environment binding, generation-bound receipt behavior, no-replace
publication, historical compatibility, roles and role separations, and every
no-science/no-recovery prohibition. Only generation-transition metadata, a
separately independent author, narrowly repaired donor/test hashes, captured
test count, and exact object/command hashes induced by the repair may differ.
Any other delta requires new authority.

## Boundary

This Decision has no integration target and no supersession edge. Its sole
credit effect denies the exact generation-1 rung-0 combined source-
qualification and protected-activation claim. It grants no qualification,
activation, execution, integration, science or scientific retry, seed/corpus/
result or preserved-run access, result publication or recovery, empirical or
theorem result, lease, journal, incident, publication-fence mutation, Nursery,
Living Mind, architecture, safety, promotion, or capability credit.

The adjudication was static. It ran no command, test, checker, global validator,
scientific runner, result publisher, or recovery path. A generation-2 WorkSpec
must be authored, registered, produced, independently reviewed, and decided in
its own custody.
