# Governance Append Latency Root Fix V1 G2 — independent software Review

**Verdict:** `FATAL`

**Review mode:** static source, Git-object, immutable-receipt, and captured-output audit only. I did
not rerun the focused command or any dynamics, invoke a checker or validator, execute science,
inspect scientific results, recover an execution, or mutate `main`.

## Generation and correction custody

- Work: `lmw2-8b3a95b4356658febac8cf336876f494`.
- Generation-2 WorkSpec:
  `27317e9d5c6e0190ad8f95077557d6b5d2fa062f25b9211192f8005a871e39bc`; its canonical object
  digest recomputes exactly.
- The WorkSpec names generation `2`, predecessor WorkSpec
  `5babf1ca868099d9283bd417ddd6770c2fa3b7b2ea9d7f422415dd8f7feec617`, and authorizing
  generation-1 corrected Decision
  `1190bbea317aa57769dc9d2306b23ac83146d0a0dfcc73eeeed88cb0f0d53aa1` exactly.
- That Decision's canonical digest recomputes exactly. It denies generation-1 activation and its
  sole correction edge authorizes the unbound-root sentinel repair for
  `INITIAL_BIND_FALLBACK_REOPENS_LIVE_GIT`, the required hostile tests, and a generation-2
  successor while preserving the frozen view and all other scope and ceilings.
- Candidate: `43be045dbeb5295e353883ef2838bd50c140a477e2aa7e0edf5ebc8ef377412d`; its canonical object
  digest recomputes exactly.
- Candidate commit/tree:
  `a0f244952ccec933bf81ce0ec0f88ec1e046af9d` /
  `0b45ded59581cffe9b92ada0c85db00d903c4d74`.
- Candidate sole parent `2c422ae705bda7cd643537844e967a8fd426e198` /
  tree `20f908e28fc0d0f0e124abf636c6077e1664c21b` matches its clean authority seal.
- Candidate publication commit `27e62262e52bd624c55d1305ce4bae9947422c9c` /
  tree `b969bb0d20ed242fa639f1056e44660a2ab9c1af` is its sole-parent child and adds only the named
  generation-2 Candidate object.
- The execution closed cleanly at `a7c09b7d52bf9fa90e6ff1028b50a6ac19934d77` /
  tree `39be997155830540b3ac26fff71589e67d144c27` after the failed command.
- Producer custody is actor `codex-retention-builder-v1-4`, session
  `20260827T074315Z-codex-retention-builder-v1-4-21808bf5`. This reviewer actor and session are
  distinct.

No generation-2 Review existed at the reviewed Candidate publication commit. The preserved
generation-0 and generation-1 FATAL Reviews are correction history, not applicable Reviews of this
Candidate.

## Exact authorized postimage surface

The two changed Candidate source/test blobs are byte-identical to generation-2 donor
`9b3cdfbc31c215756ea01f7032d761751bc03a7a` / tree
`9e19bdb81f93ce7d5da037bc251548938de2641a`:

| Path | Mode | Git blob | SHA-256 | Bytes |
|---|---:|---|---|---:|
| `experiments/lm_core/command_center/work_objects.py` | `100644` | `0a78a10202769c132265c754c2037f2eaef5a6d5` | `164885cc37a800f27cd00a9742abec24ebb148a39d09735e1d6120593aef4a7d` | 179,029 |
| `experiments/lm_core/tests/test_work_objects.py` | `100644` | `bdfff07f3dd16f1aebf2338915b85b4e15ae8068` | `69adc889c4432eb4db4c183d8c6ac946e19426acbd54ee653abac84046d7d7f4` | 85,457 |

`foundationctl` remains byte-identical across frozen base, donor, clean authority, and Candidate:
mode `100755`, blob `aef95e83423fc4f20c05b5f1d5338bff774ad5c6`, SHA-256
`19854d5382b27a5a854c3c2d91e8927fc81e60d44a2c99b5b8c77677906760a5`, 844,872 bytes.

The Candidate delta is exactly the two authorized modified postimages plus the generation-2,
full-WorkSpec-bound focused receipt. No foundationctl change, rename, deletion, or extra source path
is present. This complies with the correction edge's byte and path ceiling.

## Sealed failed receipt and captured test evidence

The immutable outer operational receipt is a single-link regular `0444` file of 4,801 bytes. After
removing only its self-digest field, its canonical digest recomputes exactly as
`589dfb3dfc5ab67d172b9aea8a74d5699b47bfeb00cef3ca9efbacde064c18e3`; the raw file SHA-256 is
`b8e4320caf201f8f4bf952095fcfd7e3da6a9a7e78376a623ea7e8ae7e6a045d`. It binds the generation-2
WorkSpec, clean authority commit/tree, exact base, donor, argv, environment, producer, Candidate
commit/tree/object, publication commit, closed tip/tree, and successful lifecycle cleanup. It
records `failed`, exit `1`, no signal, no truncation, no lifecycle error, and no scientific credit.

Captured stdout is empty with the standard empty-content SHA-256. Captured stderr is 3,452 bytes,
SHA-256 `0304205c57d466931c103b720db9788be1e244a485f8e90b3ba29695893b20f6`; both files are immutable
single-link `0444` files. It records 16 `test_research_executor` tests as `OK`, followed by 37
`test_work_objects` tests with one failure and two errors. All three casualties are the new
unbound-root hostile cases:

1. `test_git_validation_unbound_sentinel_blocks_restored_repository` expected no bound roots but
   found the enclosing Foundation repository in `snapshot["roots"]`.
2. Both arms of `test_git_validation_unbound_sentinel_cleans_success_and_body_failure` raised
   `KeyError` because the expected root was absent from `snapshot["unbound_roots"]`.

The committed focused receipt is authenticated at 2,241 bytes, SHA-256
`0d7ff102e9a60ac556de0fc1abde5744dec61a6aa7995013888f743845d7382b`. It records `passed: false`,
exit `1`, and binds the same exact command, generation-2 WorkSpec, environment, producer, and
stdout/stderr identities.

## The sentinel implementation is sound after an actual initial bind failure

Static inspection finds the authorized mechanism present and internally coherent:

- `_capture_unbound_git_root` resolves the protected root, opens and retains a no-follow directory
  descriptor, records directory identity and metadata, and requires the root-local `.git` marker
  to be absent without following it.
- An active snapshot carries `unbound_roots`; `_remember_git_root` rejects any later root binding
  while an unbound sentinel exists. Git query, blob, ancestry, and nested-snapshot paths therefore
  cannot quietly reopen live Git after that sentinel is installed.
- Normal exit requires `.git` to remain absent and the held directory identity to remain unchanged,
  detecting restoration as well as create-delete identity attacks.
- The common discard path removes private views, closes batch workers and sentinel descriptors,
  clears query/blob/semantic/ancestry caches, and resets the ContextVar after ordinary success or
  body failure.
- The generation-1 frozen ref/HEAD view remains intact. The change does not replace it with mutable
  filesystem caching, weaken schema or no-replace publication semantics, or alter `foundationctl`.

No independent defect in those sentinel mechanics was found. The captured failure occurs before
the sentinel branch is reached.

## Fatal blocker: the hostile rig rediscovered its enclosing repository

The producer set `TMPDIR` to the run-local temporary directory beneath the canonical repository's
central `.git/foundation-coordination-v1/research-runtime-v1/runs/.../tmp` hierarchy.
`tempfile.TemporaryDirectory()` consequently created each hostile test root below that central
`.git` directory.

For the restoration test, the test moved only its inner `.git` marker to `.git.hidden`; for both
cleanup arms, no inner `.git` marker existed. `_remember_git_root` nevertheless calls ordinary Git
repository discovery before any sentinel capture. Git walks upward from those test roots, finds the
enclosing Foundation repository, and successfully binds it. The expected initial bind failure does
not occur, so `snapshot["roots"]` is populated and `snapshot["unbound_roots"]` remains empty. That
single topology accident exactly explains the one failure and two errors; no other test or receipt
failure is present.

This result cannot activate: the exact frozen qualification command failed. It also exposes a
contract ambiguity. The WorkSpec says the sentinel is installed "when `.git` is absent," while the
implementation installs it when repository discovery fails *and* the root-local marker is absent.
Those predicates differ for a directory nested anywhere inside another repository.

The narrow generation-3 repair is one of:

1. Preferably freeze and reuse the exact `work_objects.py` source postimage, narrow the claim to an
   initial repository-discovery failure with a root-locally absent `.git`, and make the hostile
   tests deterministically inject that initial bind failure. This tests the intended state without
   depending on the producer's ambient temporary-directory topology.
2. If literal root-local `.git` absence must itself establish the sentinel even inside an enclosing
   repository, the source must impose and test a truthful discovery ceiling before upward Git
   discovery.

Merely moving the temporary directory outside the central `.git` would make this run pass in one
environment while retaining an invisible harness dependency. The successor should make the branch
precondition explicit and deterministic.

## Punch and ceiling

- `P0 FAILED_REPLAY_AND_UNBOUND_DISCOVERY_MISMATCH`: the exact generation-2 command failed because
  its hostile roots were nested under the outer Foundation repository, so upward discovery bound
  that repository instead of entering the asserted unbound-sentinel state. The Candidate cannot
  activate, and the successor must either inject the initial bind failure under a narrower truthful
  claim or implement a real discovery ceiling.

All other audited attacks resisted. This FATAL grants no exact-byte qualification, protected
activation, Decision, integration, scientific, empirical, theorem, architectural, safety, Nursery,
Living Mind, promotion, recovery, publication-fence, or capability credit.
