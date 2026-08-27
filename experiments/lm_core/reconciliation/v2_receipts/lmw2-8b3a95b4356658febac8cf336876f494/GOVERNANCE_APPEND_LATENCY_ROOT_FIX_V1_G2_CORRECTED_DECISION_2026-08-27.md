# Governance append latency root fix v1 G2 — corrected Decision

Date: 2026-08-27 (America/Vancouver)
Disposition: **CORRECTED**, generation 2 denied

## Ruling

Generation-2 Work `lmw2-8b3a95b4356658febac8cf336876f494` is
corrected. Its Candidate implements a sound terminal unbound-root sentinel once
initial repository discovery actually fails, but its exact frozen qualification
command exited `1`. The hostile test roots were created below the enclosing
Foundation repository's central `.git`; ordinary upward Git discovery therefore
bound that repository instead of entering the intended unbound state. The sole
independent software Review is consequently `FATAL`.

Generation 2 earns no exact-byte source qualification, protected activation,
activation, credit, execution, or integration. Exactly one correction edge
authorizes a separately authored generation-3 WorkSpec, confined to a truthful
and deterministic **test-harness correction**. Generation 3 must freeze the
sound generation-2 `work_objects.py` source bytes and the unchanged
`foundationctl` bytes. It may minimally change only `test_work_objects.py` to
inject the initial repository-bind failure at the exact binding seam, or to
establish a precise test-local Git discovery ceiling that makes the same
precondition deterministic. Merely relocating temporary files outside the
enclosing repository is not a correction and is not authorized.

This Decision authorizes neither direct execution nor reuse of the failed
Candidate, and no activation sequel follows.

## Exact causal chain

- WorkSpec generation 2:
  `27317e9d5c6e0190ad8f95077557d6b5d2fa062f25b9211192f8005a871e39bc`
- Authorizing generation-1 corrected Decision:
  `1190bbea317aa57769dc9d2306b23ac83146d0a0dfcc73eeeed88cb0f0d53aa1`
- Candidate:
  `43be045dbeb5295e353883ef2838bd50c140a477e2aa7e0edf5ebc8ef377412d`
- Candidate commit/tree:
  `a0f244952ccec933bf81ce0ec0f88ec1e046af9d` /
  `0b45ded59581cffe9b92ada0c85db00d903c4d74`
- Candidate publication commit/tree:
  `27e62262e52bd624c55d1305ce4bae9947422c9c` /
  `b969bb0d20ed242fa639f1056e44660a2ab9c1af`
- Producer close tip/tree:
  `a7c09b7d52bf9fa90e6ff1028b50a6ac19934d77` /
  `39be997155830540b3ac26fff71589e67d144c27`
- Sole FATAL software Review:
  `a95940d4d48d1000818910c30ef137867c8aa06d9f76220e69891daba4e8048a`
- Review publication commit/tree:
  `0ea2e806282797cb0ad173755490f048433fa93f` /
  `2f251178e8436b8c962b9e4486d38070645aa9fd`
- Settled Review tip/tree:
  `c45ac6632d71c4aa4468e5edda98a19a2a23934c` /
  `df5bf4f6eb8abc914268c66ddd990e63d21a474a`

The WorkSpec, Candidate, and sole generation-2 Review bind the same generation
and rehash to their named digests. The WorkSpec binds predecessor generation 1
and its corrected Decision exactly. The preserved generation-0 and generation-1
FATAL Reviews are correction history, not applicable Reviews of this Candidate.

Custody is separated. The author is actor
`codex-retention-sensitivity-v12-author`, session
`20260827T074130Z-codex-retention-sensitivity-v12-author-2a810e90`; the producer
is actor `codex-retention-builder-v1-4`, session
`20260827T074315Z-codex-retention-builder-v1-4-21808bf5`; the reviewer is actor
`fresh-lm-core-software-referee`, session
`20260827T074950Z-fresh-lm-core-software-referee-f2930c15`. This Decision maker
is distinct from each actor and session.

## Authenticated surface and sealed evidence

The Candidate's two source/test postimages exactly equal generation-2 donor
`9b3cdfbc31c215756ea01f7032d761751bc03a7a`, tree
`9e19bdb81f93ce7d5da037bc251548938de2641a`:

- `experiments/lm_core/command_center/work_objects.py`: mode `100644`, blob
  `0a78a10202769c132265c754c2037f2eaef5a6d5`, SHA-256
  `164885cc37a800f27cd00a9742abec24ebb148a39d09735e1d6120593aef4a7d`,
  179,029 bytes;
- `experiments/lm_core/tests/test_work_objects.py`: mode `100644`, blob
  `bdfff07f3dd16f1aebf2338915b85b4e15ae8068`, SHA-256
  `69adc889c4432eb4db4c183d8c6ac946e19426acbd54ee653abac84046d7d7f4`,
  85,457 bytes.

The frozen `foundationctl` postimage remains byte-identical across base, donor,
clean authority, and Candidate: mode `100755`, blob
`aef95e83423fc4f20c05b5f1d5338bff774ad5c6`, SHA-256
`19854d5382b27a5a854c3c2d91e8927fc81e60d44a2c99b5b8c77677906760a5`,
844,872 bytes. The Candidate delta is exactly those two modified postimages plus
the generation-2/full-WorkSpec-bound focused receipt.

The committed focused receipt is 2,241 bytes and rehashes to
`0d7ff102e9a60ac556de0fc1abde5744dec61a6aa7995013888f743845d7382b`.
It binds the exact command, environment
`42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`,
generation-2 WorkSpec, producer, and captured streams. It records `passed:
false` and exit `1`. Captured stdout is empty with SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`;
captured stderr is 3,452 bytes with SHA-256
`0304205c57d466931c103b720db9788be1e244a485f8e90b3ba29695893b20f6`.

The sealed output reports all 16 `test_research_executor` tests `OK`, followed
by 37 `test_work_objects` tests with exactly one failure and two errors. All
three casualties belong to the newly added unbound-root sentinel cases: the
restoration case found a bound enclosing repository in `snapshot["roots"]`,
and both cleanup arms lacked the expected entry in
`snapshot["unbound_roots"]`. No other captured test failed. Passing unaffected
tests and a sound static mechanism cannot override the failed exact command.

## Static finding: sound source, false harness premise

The generation-2 implementation correctly closes the generation-1 live-Git
fallback once initial binding fails:

1. `_capture_unbound_git_root` resolves the protected root, opens and retains a
   no-follow directory descriptor, records directory identity, and verifies the
   root-local `.git` marker is absent without following it.
2. The active snapshot records `unbound_roots`; `_remember_git_root` rejects all
   later root binds under that sentinel. Git authority queries, blob and
   ancestry reads, and nested snapshot access fail before any subprocess or
   live-Git fallback.
3. Exit requires the `.git` marker to remain absent and the directory identity
   to remain equal, making marker restoration and create-delete ABA terminal.
4. Common discard closes private views, workers, retained descriptors, caches,
   and the ContextVar on success and failure.
5. The generation-1 complete-ref, raw direct-or-symbolic HEAD, private namespace,
   immutable object-store, ABA, and cleanup repairs remain intact.

The exact run's `TMPDIR` was below the central
`.git/foundation-coordination-v1/.../tmp` hierarchy of the enclosing Foundation
repository. Each `tempfile.TemporaryDirectory()` hostile fixture was therefore
nested inside that repository. Hiding or omitting only the fixture's inner
`.git` did not make ordinary repository discovery fail: Git walked upward and
bound the enclosing Foundation repository. The tests asserted an unbound
sentinel without establishing the implementation's actual precondition.

The claim wording also conflated two different predicates: a root-local `.git`
marker being absent, and repository discovery from that root failing. They are
not equivalent when the root is nested inside another repository. The Review
found no independent source defect after an actual initial bind failure, but
the exact frozen command did not prove the claimed hostile behavior and cannot
qualify or activate generation 2.

## Sole authorized generation-3 correction

Generation 3 is a test-harness correction only:

1. Freeze `experiments/lm_core/command_center/work_objects.py` exactly at
   SHA-256
   `164885cc37a800f27cd00a9742abec24ebb148a39d09735e1d6120593aef4a7d`,
   blob `0a78a10202769c132265c754c2037f2eaef5a6d5`, 179,029 bytes, mode
   `100644`. No production-source delta is authorized.
2. Freeze `foundationctl` exactly at SHA-256
   `19854d5382b27a5a854c3c2d91e8927fc81e60d44a2c99b5b8c77677906760a5`,
   blob `aef95e83423fc4f20c05b5f1d5338bff774ad5c6`, 844,872 bytes, mode
   `100755`.
3. Change only `experiments/lm_core/tests/test_work_objects.py`, and only as
   strictly necessary to make the initial discovery/bind-failure premise
   deterministic. Prefer injecting failure at the exact initial repository
   binding seam. A precise test-local Git discovery ceiling that guarantees no
   ancestor repository is discovered is also authorized.
4. Merely choosing or relocating a temporary directory outside the enclosing
   repository is forbidden. That would preserve a hidden ambient-topology
   dependency rather than test the state transition.
5. Narrow the claim and test wording to the true predicate: after **initial
   repository discovery/binding failure**, with the root-local `.git` absent,
   the active sentinel forbids all later live authority access. Do not claim
   that local marker absence alone implies an unbound root when upward discovery
   succeeds.
6. Retain hostile absent-to-restored `.git` and cleanup coverage. After the
   injected initial failure, restoration must be followed by query, blob,
   ancestry, attempted root-bind, and nested-snapshot access proving no
   subprocess, `env=None`, or live-Git fallback. Success and hostile body-failure
   arms must prove sentinel, worker, cache, descriptor, temporary-view, and
   ContextVar cleanup; terminal marker and directory-identity checks must remain
   exercised.

The generation-2 production sentinel, the complete generation-1 frozen ref/OID
view, all existing bound-view ABA and direct/symbolic HEAD protections and tests,
the exact three-path claim surface, historical and no-replace behavior, exact
question, claim ceiling, dependency, read/write scope, scheduling, two-module
command, environment binding, generation-bound receipt behavior, roles and role
separations, and all no-science/no-recovery/no-preserved-run prohibitions remain
frozen. Only generation-transition metadata, independent author custody, the
narrow test postimage and its truthful wording, resulting test count and hashes,
and exact object/receipt identities induced by that test-only correction may
differ. Any production-source change or wider delta requires new authority.

## Boundary

This Decision has no integration target and no supersession edge. Its sole
credit effect denies the exact generation-2 rung-0 combined exact-byte source-
qualification and protected-activation claim. It grants no qualification,
activation, execution, integration, science or scientific retry, seed/corpus/
result or preserved-run access, result publication or recovery, empirical or
theorem result, lease, journal, incident, publication-fence mutation, Nursery,
Living Mind, architecture, safety, promotion, capability, or other credit.

The adjudication was static. It ran no command, test, checker, global validator,
scientific runner, result publisher, or recovery path. A generation-3 WorkSpec
must be separately authored, registered, produced, independently reviewed, and
decided in its own custody.
