# Semantic ear–mouth v1.5 revision 2 — durable launch-consumption addendum

*Proposed narrow preregistration repair, 2026-07-17. Packet
`LM-SEMANTIC-EAR-MOUTH`. This document is machinery law only. It is not a
result, calibration, rerun, vehicle verdict, language claim, or Living Mind
capability claim.*

## 0. Effective contract and conservation boundary

The effective revision-2 contract is the ordered composition of:

1. `docs/SEMANTIC_EAR_MOUTH_PREREG_V1_4.md`, 83,175 bytes, SHA-256
   `c7a017484e291e65a86e94012e338aa91581afa72132a7c7be9f04fafd6cb109`;
2. `docs/SEMANTIC_EAR_MOUTH_V1_4_FIXTURES.json`, 79,520 bytes, SHA-256
   `052b6efb38c305e67b912dac417c460369180eba974b5e26bb572c96587290f4`;
3. `docs/SEMANTIC_EAR_MOUTH_V1_5_AMENDMENT.md`, 12,315 bytes, SHA-256
   `5f28061d4908701f3996ed44d150384584b26c1d5c2954a28d29f2b432f0f610`;
4. `docs/SEMANTIC_EAR_MOUTH_V1_5_LIFECYCLE_FIXTURES.json`, 4,789 bytes,
   SHA-256
   `8fec0e21321e9cf605add52e4da819843d236d8224fdff005cf6be47bf8335d0`;
5. this addendum; and
6. `docs/SEMANTIC_EAR_MOUTH_V1_5_R2_LAUNCH_FIXTURES.json`.

Items 1–4 remain byte-for-byte unchanged. This addendum overrides v1.5 only
where it names launch authorization, preflight meaning, shared coordination
storage, claim acquisition, crash/retry semantics, hostile mutations, and
post-run claim evidence. Every scientific object and every other v1.4/v1.5
clause remains controlling.

Revision 2 changes no graph, data, generator, arm, baseline, candidate, seed,
split, RNG byte, optimizer, epoch, threshold, statistic, Holm family, geometry,
settle rule, checkpoint rule, compute cap, selection rule, scientific token, or
claim. No scientific attempt or output exists from v1.4. A builder that changes
an unlisted scientific object is not implementing this contract and must fail
`P` with `RIG-INVALID-PROVENANCE` before scientific state exists.

## 1. Cardinality: invocation, accepted launch, and attempt

The failed v1.4 operating-system invocation remains counted exactly once. It
began zero scientific attempts and created zero scientific state. Revision 2
permits at most one **accepted v1.5 calibration launch**.

An accepted launch is defined by successful acquisition and durable
verification of the unique production claim in §2–§4. Merely starting the
Python entry process is an invocation attempt, not authorization. An invocation
that cannot acquire the claim must terminate at predicate `P`, emit only
`RIG-INVALID-PROVENANCE`, and construct no RNG, cursor, raw store, scientific
array, candidate, checkpoint, calibration record, result, or scientific token.

Exactly zero or one v1.5 invocation may acquire the claim. An acquired claim
consumes the sole authorization even if the process dies before the first
scientific instruction. There is no retry, stale-lock timeout, owner-death
recovery, manual unlock, or successful-claim replacement. This deliberately
prefers a permanent honest VOID/block to an unobservable rerun.

Preflight is not an authorization token. Any number of identical read-only
preflight observations cannot increase the cardinality above one; only the
atomic claim decides it. Operationally the executor still runs the recorded
preflight once.

## 2. One worktree-invariant production namespace

Let `G` be the strict real path of:

```text
git rev-parse --path-format=absolute --git-common-dir
```

evaluated in the exact Foundation repository named by the execution manifest.
The production claim is the literal path:

```text
G/semantic-ear-mouth-launch-claims-v1/
  LM-SEMANTIC-EAR-MOUTH/launch-0001.json
```

The path is derived from no current-worktree directory and ignores
`FOUNDATION_COORD_HOME`, `TMPDIR`, current working directory, output directory,
actor-supplied path, or environment alias. Every linked Foundation worktree
must resolve the same `G`, device, parent directory, and final claim path. This
contract covers one cooperative local Git repository on one host filesystem;
it is not a distributed lock across clones or hostile administrators.

Before built-rig review, the distinct builder performs a machinery-only
initialization that creates the two fixed parent directories with mode `0700`,
rejects symlinks or non-directories at every component, and fsyncs each created
directory and its parent. The production `launch-0001.json` must remain absent.
The initialization command, resolved `G`, `st_dev` values, directory modes, and
real-path digest are frozen in the execution manifest. Preflight never creates
these directories.

The builder must demonstrate `O_CREAT|O_EXCL` behavior through the ordinary
launcher path in a disposable temporary Git repository with two linked
worktrees. Smoke must never acquire the production claim.

## 3. Canonical claim object

The launch claim uses a third typed canonical domain, `C_lc`:

```text
C_lc(x) = UTF8(json.dumps(x,
                indent=2,
                sort_keys=true,
                ensure_ascii=false,
                allow_nan=false) + "\n")
```

It is neither a compact scientific artifact (`C_sci`) nor a Foundation event
(`C_ctl`). The complete claim has exactly these fields:

```text
schema_version                    = "semantic-ear-mouth-launch-claim-v1"
state                             = "claimed"
packet                            = "LM-SEMANTIC-EAR-MOUTH"
launch_ordinal                    = 1
running_commit                    = exact current clean HEAD
running_transition_event_id       = exact final ready_to_fire -> running event
ready_transition_event_id         = exact immediately preceding ready event
execution_manifest_receipt_id     = selected current receipt
execution_manifest_artifact_sha256 = selected manifest artifact SHA-256
executor_actor                    = "ear-mouth-executor"
frozen_argv                       = exact argv array from the selected manifest
frozen_command_sha256             = SHA-256(C_sci(frozen_argv))
git_common_dir_realpath_sha256    = SHA-256(UTF8(realpath(G) + "\n"))
claim_relative_path               = literal path below G from §2
claim_file_device                 = integer st_dev from fstat(created fd)
claim_file_inode                  = integer st_ino from fstat(created fd)
created_at                        = RFC3339 UTC audit metadata
claim_core_sha256                 = SHA-256(C_lc(object without this field))
```

`created_at`, device, and inode are audit metadata and may never enter a seed,
selection, threshold, branch, score, or retry decision. The running/ready
events, built cohort, manifest receipt, manifest artifact, actor, command, and
clean commit must first pass the unchanged v1.5 causal validation. Unknown,
missing, duplicate, nonfinite, or mistyped claim fields fail closed.

The selected execution manifest must freeze both the exact user-visible
calibration command and the exact launcher/entry implementation blob. A shell
alias, reordered argv, alternate Python, extra flag, environment-supplied path,
or command digest mismatch cannot acquire an accepted launch.

## 4. Atomic acquisition and scientific boundary

After repeating all frozen runtime, blob, contract, and causal-lifecycle checks,
but before constructing any scientific state, the calibration entry performs
this exact order:

1. resolve and validate `G` and every parent with `lstat`; reject symlinks,
   device drift, mode drift, missing parents, or a non-regular final entry;
2. construct all immutable claim fields except device, inode, timestamp, and
   core digest;
3. call `os.open` once on the final production path with
   `O_WRONLY|O_CREAT|O_EXCL|O_CLOEXEC|O_NOFOLLOW` and creation mode `0600`; no temporary
   file, rename, replace, link, or fallback lock is allowed;
4. on `EEXIST` or any open error, fail `P` immediately without reading an
   existing claim as permission and without creating scientific state;
5. `fstat` the open descriptor; require a regular file, link count one, and the
   expected device; call `fchmod(fd, 0400)`, re-`fstat`, and require exact mode
   `0400`; add device/inode and UTC audit time, compute `claim_core_sha256`, and
   serialize the complete `C_lc` bytes;
6. write all bytes through that exclusive descriptor with a short-write loop,
   call `fsync(fd)`, reread through a separate no-follow descriptor, and require
   byte identity plus a valid core digest;
7. close the descriptor and `fsync` the immediate claim directory and the
   namespace parent directory; and
8. re-`lstat` the final path and require unchanged device, inode, mode, link
   count, byte length, raw SHA-256, and parsed claim.

Only completion of item 8 sets the in-memory state
`launch_claim_acquired=true`. The first scientific instruction is after that
state. Imports or ordinary process setup that do not inspect data or construct
scientific state are outside the attempt; RNG, cursor, raw store, arrays,
candidate tables, model initialization, selection, and calibration are inside.

If the process dies or any item fails after the exclusive file appears, the
ordinal remains consumed. A zero-byte or partial claim is not permission to
repair or retry: existence is the fail-closed consumption fact, while malformed
bytes are an incident requiring preserved evidence and packet blocking.

## 5. Preflight semantics and race schedules

Preflight repeats the exact path derivation, immutable lifecycle validation,
manifest/command binding, parent `lstat`, and claim-schema construction, but it
does not call `open` with a creating flag, write, chmod, rename, link, unlink,
mkdir, fsync a new object, construct scientific state, or advance any RNG or
cursor. It passes only while the final claim path is absent.

Two preflights may both observe absence. Two later calibration invocations may
then race. This is safe: both resolve one final path and exactly one
`O_CREAT|O_EXCL` succeeds. The loser terminates at `P`. The same rule applies
to sequential repeats, concurrent invocations in one worktree, and concurrent
invocations from different linked worktrees.

A preflight PASS therefore means only “the immutable machinery appears ready.”
It cannot be replayed as authorization, and it is not an EAR, SEPARATION, MOUTH,
calibration, result, or capability token.

## 6. Crash persistence and forbidden recovery

The fixture injects process death at each boundary from successful exclusive
open through the first scientific instruction. The expected law is:

- death before exclusive creation leaves no claim and begins no accepted
  launch;
- death at or after exclusive creation leaves an extant claim path, consumes
  ordinal 1, begins no second launch, and may leave a partial control record;
- every later invocation fails at `P` with zero scientific side effects; and
- no timeout, PID liveness test, timestamp age, operator assertion, worktree
  change, branch change, or empty output directory may revive the ordinal.

Deleting, truncating, rewriting, renaming, hard-linking, or replacing the claim
is protocol corruption. It never authorizes a rerun. Recovery is evidence-only:
preserve the observed raw bytes and metadata, block the packet, and obtain a
fresh incident adjudication.

## 7. Immutable evidence after acquisition

Every calibration record, raw-array registry, checkpoint record, and result
that exists after acquisition must repeat the claim relative path, raw byte
length, raw SHA-256, core SHA-256, device, inode, ordinal, running transition,
and execution-manifest receipt. Any mismatch fails provenance.

Before calibration adjudication—or immediately after any crash—a distinct
recovery/adjudication actor copies the exact no-follow raw claim bytes and stat
metadata into the packet's leased Foundation evidence path. A valid claim is
stored byte-for-byte as
`experiments/ep_kuramoto/semantic_ear_mouth_launch_claim_ordinal_0001.json`.
A partial or malformed claim is stored byte-for-byte with a `.partial` suffix
and an incident report; it is never repaired into valid JSON. The snapshot is
content-addressed by `foundationctl record-artifact` with kind
`launch-claim-evidence` and committed before any calibration disposition.

The external claim path is never deleted or mutated after snapshot. Adjudication
requires exact agreement among external bytes/stat, the committed evidence
snapshot, the selected execution manifest, and every scientific carrier that
exists. Missing evidence, path replacement, inode drift, or byte drift blocks
adjudication and cannot authorize another launch.

## 8. Hostile fixture extension M143–M156

The v1.4 M001–M132 and v1.5 M133–M142 routes remain unchanged. Revision 2
appends exactly fourteen isolated mutations, in order. Each negative route must
make `P` the first false predicate and emit `RIG-INVALID-PROVENANCE` with zero
scientific state:

| id | sole mutation |
|---|---|
| M143 | place a previously valid claim at ordinal 1 before invocation |
| M144 | place a zero-byte or partial claim at ordinal 1 before invocation |
| M145 | alter packet, ordinal, actor, state, or claim-schema field |
| M146 | alter frozen argv or its command digest |
| M147 | alter running/ready transition, manifest receipt, or manifest artifact hash |
| M148 | introduce a symlink, hard link, non-regular final entry, or wrong parent mode |
| M149 | derive the claim from a worktree, output path, or `FOUNDATION_COORD_HOME` instead of `G` |
| M150 | invoke acquisition sequentially twice; the second must fail |
| M151 | race two same-worktree acquisition invocations |
| M152 | race invocations from two linked worktrees sharing one `G` |
| M153 | kill the winner after durable claim and before scientific state, then retry |
| M154 | mutate/delete/replace the external claim before evidence snapshot |
| M155 | omit or alter the committed launch-claim evidence or a carrier's echoed claim fields |
| M156 | construct RNG, cursor, raw store, arrays, candidates, or model state before verified acquisition |

Positive machinery smoke must exercise the ordinary launcher in a disposable
Git repository with two linked worktrees, not a detached mock of `O_EXCL`. It
must show: repeated preflight has no side effects; exactly one of at least 32
mixed-worktree contenders acquires one path; all losers fail before science;
the winner's claim parses and rehashes; injected post-claim death blocks every
retry; and the evidence snapshot is byte-identical. Machinery smoke is now
156/156 routes. It never touches the production claim and produces no
scientific token.

## 9. Revised gate order

No step may be combined with its reviewer:

1. receipt items 1–6 in §0 as one complete revision-2 freeze cohort at one
   candidate commit;
2. fresh preregistration referee attacks conservation, namespace identity,
   atomicity, crash schedules, claim bytes, evidence preservation, and
   M143–M156; only PASS may freeze revision 2;
3. a distinct builder implements only the frozen typed-event and launch-claim
   machinery and produces a new complete five-blob built cohort;
4. machinery smoke exercises 156/156 routes, including the ordinary two-
   worktree race, followed by a fresh built-rig referee;
5. the separately reviewed control-plane execution-manifest rotation must be
   integrated and exact full CI must pass;
6. the executor creates and receipts one new execution manifest, and the exact
   transition atomically selects it and supersedes older active manifests;
7. machinery initialization creates only the fixed empty claim parents and is
   bound by the manifest; the production claim remains absent;
8. the executor runs the read-only preflight once from the exact clean running
   commit; and
9. only successful atomic acquisition may cross into the single calibration
   attempt. The claim survives every outcome and is preserved as evidence.

Verdict remains separately gated. A calibration PASS selects frozen
hyperparameters only. No outcome in this lifecycle closes a Living Mind rung by
itself.

## 10. Capability boundary

Even a later composite verdict PASS would establish only the exact finite
synthetic simultaneous three-symbol, two-object, externally requested one-step
task in v1.4. It would not establish natural language, continual learning,
autonomous thought, agency, consciousness, scale invariance, thermodynamic
negentropy, or Raspberry Pi superintelligence. All broader claims and all 54
Living Mind rungs remain open until their own independent contracts close.
