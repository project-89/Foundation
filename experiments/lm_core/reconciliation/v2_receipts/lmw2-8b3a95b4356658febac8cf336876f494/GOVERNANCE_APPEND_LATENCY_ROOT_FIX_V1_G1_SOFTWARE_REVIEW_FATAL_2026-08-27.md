# Governance Append Latency Root Fix V1 G1 — independent software Review

**Verdict:** `FATAL`

**Review mode:** static source, Git-object, receipt, and captured-output audit only. I did not rerun
the focused tests, invoke a checker or validator, execute science, inspect scientific seeds or
results, recover an execution, or mutate `main`.

## Generation and correction custody

- Work: `lmw2-8b3a95b4356658febac8cf336876f494`.
- Generation-1 WorkSpec:
  `5babf1ca868099d9283bd417ddd6770c2fa3b7b2ea9d7f422415dd8f7feec617`; its canonical object
  digest recomputes exactly.
- The WorkSpec names generation `1`, predecessor WorkSpec
  `926e432509a313ac4d04e44b68c765d75579d5b8efc3448a07cf8f9793a1e254`, and authorizing
  corrected Decision `14667a078e7d98f4bd8963c26c6366a2b04bdd0aac95833f3bae0f1756dc9c7d` exactly.
- That Decision's canonical digest recomputes exactly. It denies generation-0 activation and its
  sole correction edge authorizes only repair of `REF_SNAPSHOT_ALLOWS_MIXED_VIEW`, the required
  hostile tests, and a generation-1 successor while preserving all other scope and ceilings.
- Candidate: `a6c0329cbe534e714c0ade7fd25f444ed1ea0b503e319ee77f925abf81885049`; its canonical object
  digest recomputes exactly.
- Candidate commit/tree:
  `1ee85e4f9feb0388c819610c235006b8ed30b6aa` /
  `280f955aa892ea0557501d2b20477fd5bb888ed2`.
- Candidate sole parent `c9dcd6cac4c58d0e1a0da21250c906b625405c13` /
  tree `ef46c898a974cbeb21bee35fe4271c7dc45c1a41` matches its clean-main seal.
- Candidate publication commit `d8681db7935bd065c87f7bb2a2302820d1c7a02b` /
  tree `15660d420df628f7eaa416180faefacae336e207` is its sole-parent child and adds only the named
  generation-1 Candidate object.
- Producer custody is actor `codex-retention-builder-v1-4`, session
  `20260827T071704Z-codex-retention-builder-v1-4-6a9ccb92`. This reviewer actor and session are
  distinct.

No generation-1 Review existed at the reviewed Candidate publication commit. The preserved
generation-0 FATAL Review is correction history, not an applicable Review of this Candidate.

## Exact authorized postimage surface

The two changed Candidate source/test blobs are byte-identical to donor
`fc344a9ea6be52de3c3471e0cda3998b278cbf72` / tree
`0e20de7ab892ef4ff1d6e83689b51c9529c1e822`:

| Path | Mode | Git blob | SHA-256 | Bytes |
|---|---:|---|---|---:|
| `experiments/lm_core/command_center/work_objects.py` | `100644` | `97ff4ca9bae477e39a61678a7a34a445db66b201` | `fd399cfedbf36f9560a9daf81cc5bccf7377cdbcf9eeff48b507bbf653cc05d3` | 176,083 |
| `experiments/lm_core/tests/test_work_objects.py` | `100644` | `30002b3273de77d954c07d575dc1c6617dfa7d09` | `845d89d8a98adad2794062455a8573abd884132df11ed80f5b7ef916f04d89f0` | 80,603 |

`foundationctl` remains byte-identical across frozen base, donor, clean authority, and Candidate:
mode `100755`, blob `aef95e83423fc4f20c05b5f1d5338bff774ad5c6`, SHA-256
`19854d5382b27a5a854c3c2d91e8927fc81e60d44a2c99b5b8c77677906760a5`, 844,872 bytes.

The Candidate delta is exactly the two authorized modified postimages plus the generation-1,
full-WorkSpec-bound focused receipt. No foundationctl change, rename, deletion, or extra source path
is present. This complies with the correction edge's byte and path ceiling.

## Sealed receipt and captured 51-test evidence

The immutable outer operational receipt is a single-link regular `0444` file of 4,800 bytes. After
removing only its self-digest field, its canonical digest recomputes exactly as
`069ae9c1c0e20ece8a61fb803cdbe1120633c25f0f895afd8feb84605e4ad27f`. It binds generation-1
WorkSpec, clean authority commit/tree, exact base, donor, argv, environment, producer, Candidate
commit/tree/object, publication commit, clean closed tip/tree, and lifecycle cleanup. It records
`passed`, exit `0`, no signal, no truncation, no lifecycle error, and no scientific credit.

Captured stdout is 507 bytes, SHA-256
`8a56aa96e257b02c16535c5b3981e817352c3f11ce29202739345da59651474a`; it records the exact
two-path staged transplant, two test modules, cache census
`37517e5f3dc66819f61f5a7bb8ace1921282415f10551d2defa5c3eb0985b570`, and `passed: true`.
Captured stderr is 249 bytes, SHA-256
`5376de6e60860c610f1e6839f5680837523c07961fd0f244bd4aa22f9ac4b69d`. Its two top-level
summaries are 16 and 35 tests, both `OK`, totaling exactly **51**. Static source counts agree.

The committed focused receipt is authenticated at 2,241 bytes, SHA-256
`cf047b4b03765f825d4a3517841f4f57b369f8087a4b9e41d58aa9f429135fd1`. It binds the same exact
command, generation-1 WorkSpec, environment, producer, stdout, and stderr identities.

## The original P0 is substantively repaired when a view binds

Generation 1 does not merely compare live endpoints. It reads raw `HEAD` through a no-follow,
single-link bounded file descriptor; captures sorted `(refname, resolved OID, symbolic target)`
tuples; requires two equal entry captures; and materializes direct and symbolic names in a private
operation-local Git directory over the captured repository object store. Ambient repository,
configuration, object, namespace, shallow, replacement, worktree, and index redirects named by the
implementation are removed before repository discovery, then the private `GIT_DIR`, bound object
directory, original worktree, and bound index are supplied explicitly.

Every cached authority query and persistent `git cat-file --batch` worker under an active snapshot
uses that private environment. The all-ref-plus-HEAD parent graph, ancestry checks, history walks,
tree reads, blob reads, Candidate custody, dependency validation, and semantic memos therefore
resolve the captured names rather than live refs. Nested contexts reuse the same state and no longer
catch a binding failure to continue live. Terminal layout, complete ref tuples, and raw direct or
symbolic HEAD are recaptured and compared; workers and private directories are closed on ordinary
success and failure.

The new hostile tests exercise distinct first-seen reads across live `S -> T -> S`, same-OID
symbolic-HEAD retargeting, attached-to-detached HEAD at one OID, persistent ref movement, query
deduplication, worker closure, view removal, and ContextVar reset. Under a successfully bound view,
these mechanisms close the generation-0 ABA and symbolic-identity defect while preserving the
operation-local performance caches and uncached mutable-filesystem census.

## Fatal blocker: initial non-repository fallback can become live Git

The outer `git_validation_snapshot` still has a fail-open temporal branch:

1. `_remember_git_root(snapshot, root)` fails to bind a view.
2. The exception handler performs only `(root / ".git").lstat()`.
3. If `.git` is absent at that instant, it yields to the protected operation and returns without
   setting `_GIT_VALIDATION_SNAPSHOT`, without installing an unbound sentinel, and without any
   terminal repository-marker or layout check.

That preserves a genuinely non-repository precondition error, but it does not bind that state. The
exact hostile sequence is consequently:

1. Begin with a real Foundation worktree and temporarily move its `.git` marker away.
2. Enter `git_validation_snapshot`; repository discovery fails and `.git` is observed absent, so
   the context yields with no active snapshot.
3. Restore `.git` while the yielded operation is running.
4. `_run_git_query` now sees `snapshot is None` and invokes live Git with `env=None` and no query
   cache; `_git_blob_bytes` uses live `git show`, `_is_ancestor` uses live `merge-base`, and no
   private namespace protects distinct reads.
5. Live refs can again move `S -> T -> S` between those reads. The early-return fallback performs
   no terminal comparison, so the operation can complete without detecting either repository
   reappearance or the mixed authority view.

This is precisely the state transition the generation-1 correction was required to forbid. The
WorkSpec says a repository whose immutable view cannot be bound fails closed and that calls cannot
fall back to live names. The captured tests cover bound-view ABA and bound-view cleanup, but none
covers absent-then-restored `.git` across the fallback yield.

The narrow repair is to make non-repository fallback an explicit active sentinel: filesystem-only
precondition checks may retain their historical errors, but any Git authority query under that
sentinel must raise `ForensicRequired`; context exit must also require the repository marker to
remain identically absent. Authoritative public operations can instead require a bound view
unconditionally. No path should yield with `ContextVar` unset and later permit Git discovery.

## Punch and ceiling

- `P0 INITIAL_BIND_FALLBACK_REOPENS_LIVE_GIT`: an absent-then-restored `.git` marker converts the
  supposedly frozen operation into an untracked live-Git operation, reopening the exact ABA/mixed
  view class that generation 1 is authorized to repair.

All other audited attacks resisted. This FATAL grants no exact-byte qualification, protected
activation, Decision, integration, scientific, empirical, theorem, architectural, safety, Nursery,
Living Mind, promotion, recovery, publication-fence, or capability credit.
