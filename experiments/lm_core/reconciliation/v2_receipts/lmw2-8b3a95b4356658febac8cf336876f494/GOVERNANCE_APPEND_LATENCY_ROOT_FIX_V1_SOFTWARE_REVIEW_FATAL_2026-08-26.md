# Governance Append Latency Root Fix V1 — independent software Review

**Verdict:** `FATAL`

**Review mode:** static source, Git-object, receipt, and captured-output audit only. I did not rerun
the focused tests, invoke a checker or validator, execute science, inspect scientific seeds or
results, recover an execution, or mutate `main`.

## Bound authority and custody

- Work: `lmw2-8b3a95b4356658febac8cf336876f494`.
- WorkSpec: `926e432509a313ac4d04e44b68c765d75579d5b8efc3448a07cf8f9793a1e254`,
  generation `0`; its canonical object digest recomputes exactly.
- Candidate: `9071d98be352cf9d1625411ece7ddf641c067c7cf1a1933a60af27be1bfb24ea`;
  its canonical object digest recomputes exactly.
- Candidate commit/tree:
  `4950037b09de4fd57dc8a6a326ad3b1118f0c0a6` /
  `e8ac4bb006d8a00868fcef71c2d5148079f3c093`.
- Candidate has the sole parent `e0120ef1a632e724deba77ef6b5e931003ad3117` /
  tree `6ef5b937fd3dc2f4e945b2ef71985159bc7d64c5`, matching its clean-main seal.
- Candidate publication commit `46026c257bdfb223011ccdc9d8e95a8d71d8449d` is the sole-parent child of
  the Candidate commit and introduces only the named Candidate object.
- Producer custody is actor `codex-retention-builder-v1-4`, session
  `20260827T063543Z-codex-retention-builder-v1-4-e9ca5302`. This reviewer actor and session are
  distinct.
- Dependency Decision `5a71003be695afba95346d9fc0dee5517fcbc706ead64692c39be3d7efa28787`
  exists and is `complete` for dependency WorkSpec
  `48e3dfeb76dc3d6f2dd02b078c5ab50535e682a39964bf3d8ad2023e59cd54c8`.

No Review existed in this Work namespace at the reviewed publication commit.

## Exact donor and Candidate postimages

Donor `a4d7d82845d974328e6cb7f694e062edd5030169` has tree
`72a676101cee86986e10652f6680e54d9cec8d3c`. Its three-path stable patch-id is
`ab0bb70a6d85f85a0f4d7f6e31dffb6d39c93c9b`, exactly matching the patch-id of profiled donor
`250ca6314a19449ef1ab07845005321b197e714e`. Each Candidate postimage is byte-identical to the
composed donor:

| Path | Mode | Git blob | SHA-256 | Bytes |
|---|---:|---|---|---:|
| `experiments/lm_core/command_center/work_objects.py` | `100644` | `cc88d1eed4c26011875da9cb3cfef9a403df62a1` | `43fc4f2fb7466c9f793111bb36a2989ce16d71776d1a5cbb548e9985ef2b1b0e` | 166,982 |
| `experiments/lm_core/tests/test_work_objects.py` | `100644` | `ad8395843ecbf524b6beb630376b5eb3d7fa850a` | `c34d62329ad3c6ccdf13f60635b80191dc4bd7affcb641f111e537cc6482284d` | 73,239 |
| `foundationctl` | `100755` | `aef95e83423fc4f20c05b5f1d5338bff774ad5c6` | `19854d5382b27a5a854c3c2d91e8927fc81e60d44a2c99b5b8c77677906760a5` | 844,872 |

The Candidate inventory is exactly these three postimages plus its generation-and-WorkSpec-bound
focused operational receipt. There is no rename, deletion, or extra source path.

## Receipt and captured test evidence

The immutable outer operational receipt is a single-link regular `0444` file of 4,819 bytes. After
removing only its self-digest field, its canonical digest recomputes exactly as
`171565a938db96c05f2b8723e010cc07670e7694d089cd4e6e6eacd8d8846dce`. It binds the exact Work,
WorkSpec, authority commit/tree, argv, environment, branch, producer, Candidate seal, publication,
and clean source closure. It records `passed`, exit `0`, no signal, no truncation, no lifecycle
error, and no scientific credit.

Captured stdout is 528 bytes, SHA-256
`258bc94167eca7817bc2899dd4e69daa915c833e4c8ca7caa134cd5cdf77ef33`; it records
`staged_transplant`, exact base and donor, the exact three paths and two modules, cache census
`37517e5f3dc66819f61f5a7bb8ace1921282415f10551d2defa5c3eb0985b570`, and `passed: true`.
Captured stderr is 247 bytes, SHA-256
`48b467105635975bd16a2f1f69edc70240e6cdc3c51671240d74c571ff228f94`. Its two top-level
summaries are 16 and 33 tests, both `OK`, totaling **49**. The requested “45 tests” description is
therefore stale relative to the sealed composed donor; it is not what the immutable output says.
The Candidate source contains the same 16 and 33 top-level test methods.

The committed focused receipt is authenticated at 2,276 bytes, SHA-256
`6ceed7a26b17e93bd088b334111b873123a708066bac31d0ec3706448f72070c`, and binds the same exact
command, environment, WorkSpec, producer, stdout, and stderr identities.

## What the implementation gets right

The operation-local `ContextVar` scopes exact-query, semantic-validation, blob, worker, ancestry,
and parent-graph caches to one outer operation; nested callers reuse it and outer exit clears it.
Exact query keys bind resolved root, argv, input, stream mode, text mode, and checking mode.
Canonical record bytes bind semantic-validation memo keys. Reused lists are defensively copied.

Mutable filesystem authority is not cached. Schemas and Work objects continue to be read through
the no-follow filesystem readers for every load, and the index/worktree mutation census deliberately
bypasses `_run_git_query`. The changed cached queries are commit/tree/blob/history reads whose moving
names are intended to be protected by the Git snapshot. No schema file changed, and the no-replace
publication primitive is untouched.

The operation-local `git cat-file --batch` worker rejects control characters, checks object id,
type, decimal size, exact body length, and framing, caches missing objects explicitly, closes on both
success and exception, and fails closed on a bad worker exit. The ancestry graph includes `--all`
plus `HEAD`, traverses exact parent edges, and falls back to `merge-base --is-ancestor` when either
endpoint is outside the captured graph.

These mechanisms resist donor substitution, mutable-filesystem caching, malformed batch framing,
detached-HEAD omission from the ancestry graph, schema widening, and no-replace weakening. They do
not cure the terminal blocker below.

## Fatal blocker: boundary comparison is not a ref-stable snapshot

`git_validation_snapshot` records, at entry, the bytes of:

1. `git rev-parse --verify HEAD`; and
2. `git for-each-ref --format=%(refname) %(objectname)`.

The implementation then runs each first-seen Git query against live moving names. Only after all
validation and any publication have completed does it repeat those two commands and compare the
terminal tuple with the initial tuple. That detects a ref which moves and remains moved. It cannot
detect an ABA transition, and therefore cannot support the frozen claim that the operation is
complete-ref-stable or that ref drift cannot mix authority views.

The exact counterexample is temporal and follows directly from the implementation:

1. Entry captures ref state `S`.
2. One first-seen query, for example the addition-history census, resolves under `S` and is cached.
3. A ref moves to state `T` while the operation remains open.
4. A different first-seen query, for example deletion history, the all-ref parent graph, `HEAD`
   ancestry, or a `HEAD:path` blob read, resolves under `T` and is cached.
5. The ref returns to `S` before context exit.
6. The terminal tuple equals the initial tuple, so no `ForensicRequired` is raised and semantic
   validation may complete from the mixed `S`/`T` view.

The new test covers only monotonic `S -> T` advancement that remains visible at context exit. It
does not attack `S -> T -> S`, so all 49 captured tests can pass while the advertised property is
false.

HEAD identity is also incomplete. `rev-parse --verify HEAD` records only the resolved commit id;
`for-each-ref` does not enumerate the `HEAD` pseudoref, and the selected format omits `%(symref)` for
other symbolic refs. Switching between attached and detached HEAD, or retargeting symbolic HEAD
between two refs at the same commit, leaves the captured tuple unchanged. This directly contradicts
the helper's own promise to capture “detached/symbolic HEAD” and the WorkSpec's complete HEAD/ref
drift clause.

The corrective design must make queries use the frozen identity rather than merely compare live
state twice: capture exact direct/symbolic ref identities, resolve all moving roots at operation
entry, and feed explicit frozen object ids to every history, ancestry, and blob query (or hold an
equivalent repository-wide ref transaction fence). Add adversarial tests for ref ABA, attached to
detached HEAD at one oid, same-oid symbolic retarget, and cleanup on each failure edge.

## Punch and ceiling

- `P0 REF_SNAPSHOT_ALLOWS_MIXED_VIEW`: boundary-only ref comparison admits ABA-mixed Git authority
  views and omits symbolic HEAD identity. This defeats the Candidate's central complete-ref-stable,
  ref-drift-fail-closed claim and blocks activation of all three source postimages.

All other audited attacks resisted. This FATAL grants no activation, Decision, integration,
scientific, empirical, theorem, architectural, safety, Nursery, Living Mind, or capability credit.
