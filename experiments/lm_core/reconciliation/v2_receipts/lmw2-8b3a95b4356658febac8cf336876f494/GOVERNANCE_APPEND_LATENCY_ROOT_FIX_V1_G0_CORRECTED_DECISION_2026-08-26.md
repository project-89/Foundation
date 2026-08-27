# Governance append latency root fix v1 G0 — corrected Decision

Date: 2026-08-26 (America/Vancouver)
Disposition: **CORRECTED**, generation 0 denied

## Ruling

Generation-0 Work `lmw2-8b3a95b4356658febac8cf336876f494` is
corrected. Its sealed Candidate passed its focused command, but the sole
independent software Review is FATAL: the proposed boundary comparison cannot
guarantee one complete-ref-stable Git authority view. Generation 0 therefore
earns no exact-byte source qualification, protected activation, activation,
credit, or integration.

Exactly one correction edge authorizes a separately authored generation-1
WorkSpec. Generation 1 may repair only P0
`REF_SNAPSHOT_ALLOWS_MIXED_VIEW`: it must bind direct and symbolic HEAD/ref
identity and make every authority read use one captured immutable ref/OID view,
or fail closed. This Decision does not authorize direct execution, reuse of the
failed Candidate, or an activation sequel.

## Exact causal chain

- WorkSpec generation 0:
  `926e432509a313ac4d04e44b68c765d75579d5b8efc3448a07cf8f9793a1e254`
- Candidate:
  `9071d98be352cf9d1625411ece7ddf641c067c7cf1a1933a60af27be1bfb24ea`
- Candidate commit/tree:
  `4950037b09de4fd57dc8a6a326ad3b1118f0c0a6` /
  `e8ac4bb006d8a00868fcef71c2d5148079f3c093`
- Candidate publication commit/tree:
  `46026c257bdfb223011ccdc9d8e95a8d71d8449d` /
  `dfd7b15fd4baa4a23362643d7c5671e0384589e8`
- FATAL software Review:
  `f8c88b574cdd81a3e32612fccaf56580dd84d1cdc3f466c46275d898ccaa9e7f`
- Review publication commit/tree:
  `04f21499f931ad602de0b89620a33c9f3cbcceca` /
  `7cee3c9c58b38b37f99d34e9975c8f3b8f89f54f`
- Settled Review tip/tree:
  `387badeda3cf0338d9a84ef783e0f3c7eea88f1b` /
  `20e24470e03422dd958186e4ef02780253113195`

The WorkSpec, Candidate, and sole Review bind the same generation and rehash to
their named digests. The author, producer, reviewer, and decision maker are
distinct where required in actor and session.

## Static finding

The Candidate's three source/test postimages exactly equal composed donor
`a4d7d82845d974328e6cb7f694e062edd5030169`, tree
`72a676101cee86986e10652f6680e54d9cec8d3c`, whose stable patch-id
`ab0bb70a6d85f85a0f4d7f6e31dffb6d39c93c9b` equals profiled donor
`250ca6314a19449ef1ab07845005321b197e714e`:

- `work_objects.py`:
  `43fc4f2fb7466c9f793111bb36a2989ce16d71776d1a5cbb548e9985ef2b1b0e`;
- `test_work_objects.py`:
  `c34d62329ad3c6ccdf13f60635b80191dc4bd7affcb641f111e537cc6482284d`;
- `foundationctl`:
  `19854d5382b27a5a854c3c2d91e8927fc81e60d44a2c99b5b8c77677906760a5`.

The focused receipt rehashes to
`6ceed7a26b17e93bd088b334111b873123a708066bac31d0ec3706448f72070c`.
Its immutable stdout and stderr identities are respectively
`258bc94167eca7817bc2899dd4e69daa915c833e4c8ca7caa134cd5cdf77ef33`
and `48b467105635975bd16a2f1f69edc70240e6cdc3c51671240d74c571ff228f94`.
The sealed output reports 16 plus 33 top-level tests, 49 total, both `OK`.
Those passing tests cannot launder a false central invariant into activation.

`git_validation_snapshot` records an entry tuple containing the resolved HEAD
OID and each ref name/OID, then allows first-seen queries to resolve live moving
names. Its terminal comparison detects a ref that moves and stays moved, but
not this admissible counterexample:

1. Entry captures state `S`.
2. A first authority query resolves and caches under `S`.
3. A ref moves to `T`.
4. A distinct first authority query resolves and caches under `T`.
5. The ref returns to `S` before exit.
6. Entry and exit tuples compare equal, so mixed `S`/`T` evidence is accepted.

The entry tuple also omits symbolic HEAD identity. Attached-to-detached HEAD
movement at one OID, or retargeting symbolic HEAD between two refs at that same
OID, remains invisible. The new test attacks only monotonic `S` to `T` drift,
so its PASS does not establish the frozen claim.

## Sole authorized correction

Generation 1 must replace boundary-only live-name comparison with one bounded
immutable authority view:

1. Capture the exact direct or symbolic identity of HEAD and the complete ref
   namespace at operation entry, including each symbolic target and resolved
   OID.
2. Resolve every moving authority root once against that captured view.
   History, ancestry, blob, tree, Candidate-custody, dependency, and semantic
   Git authority reads must use explicit immutable OIDs from that same view.
3. If any required read cannot be answered from the captured view, or if exact
   identity cannot be bound, fail closed before admission or publication. An
   entry/exit equality comparison alone is not sufficient.
4. Add hostile tests for `S -> T -> S` ABA between distinct first-seen reads,
   attached-to-detached HEAD at one OID, same-OID symbolic HEAD retargeting, and
   worker/cache cleanup on every failure edge.

No ref-drift window, mixed-view fallback, weakened ref census, mutable-name
authority query, cleanup leak, or test-only accommodation is authorized.

## Frozen generation-1 surface

Generation 1 must preserve the exact three-path source surface. Only the bytes
in `work_objects.py` and `test_work_objects.py` strictly necessary for the
authorized implementation and hostile tests may differ. The reviewed
`foundationctl` postimage must remain byte-for-byte unchanged. Every unaffected
byte and semantic of the three reviewed postimages remains frozen.

Generation 1 must also preserve the exact question and claim ceiling,
dependency Decision, read/write scope, scheduling, command identity and two
focused modules, environment binding, generation-bound receipt behavior,
no-replace publication, historical compatibility, roles and role separations,
and every no-science/no-recovery prohibition. Only generation-transition
metadata, a separately independent author, the narrowly repaired donor hashes,
and exact object/command hashes induced by that repair may differ. Any other
delta requires new authority.

## Boundary

This Decision has no integration target and no supersession edge. Its sole
credit effect denies the exact generation-0 rung-0 combined source-
qualification and protected-activation claim. It grants no qualification,
activation, execution, integration, science or scientific retry, seed/corpus/
result or preserved-run access, result publication or recovery, empirical or
theorem result, lease, journal, incident, publication-fence mutation, Nursery,
Living Mind, architecture, safety, promotion, or capability credit.

The adjudication was static. It ran no command, test, checker, global validator,
scientific runner, result publisher, or recovery path. A generation-1 WorkSpec
must be authored, registered, produced, independently reviewed, and decided in
its own custody.
