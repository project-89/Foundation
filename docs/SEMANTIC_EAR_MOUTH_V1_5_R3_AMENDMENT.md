# Semantic ear–mouth v1.5 revision 3 — repository-common launch consumption

*Proposed narrow preregistration repair, 2026-07-17. Packet
`LM-SEMANTIC-EAR-MOUTH`. This document changes launch-control machinery only.
It is not a build, smoke result, preflight, calibration, rerun, vehicle verdict,
language result, or Living Mind capability claim.*

## 0. Effective contract and conservation boundary

The effective revision-3 contract is the ordered composition of:

1. `docs/SEMANTIC_EAR_MOUTH_PREREG_V1_4.md`, 83,175 bytes, SHA-256
   `c7a017484e291e65a86e94012e338aa91581afa72132a7c7be9f04fafd6cb109`;
2. `docs/SEMANTIC_EAR_MOUTH_V1_4_FIXTURES.json`, 79,520 bytes, SHA-256
   `052b6efb38c305e67b912dac417c460369180eba974b5e26bb572c96587290f4`;
3. `docs/SEMANTIC_EAR_MOUTH_V1_5_AMENDMENT.md`, 12,315 bytes, SHA-256
   `5f28061d4908701f3996ed44d150384584b26c1d5c2954a28d29f2b432f0f610`;
4. `docs/SEMANTIC_EAR_MOUTH_V1_5_LIFECYCLE_FIXTURES.json`, 4,789 bytes,
   SHA-256
   `8fec0e21321e9cf605add52e4da819843d236d8224fdff005cf6be47bf8335d0`;
5. `docs/SEMANTIC_EAR_MOUTH_V1_5_R2_AMENDMENT.md`, 16,408 bytes,
   SHA-256
   `57bc52a1be84fb456f3c9ab9bdc49d6ba6361f91981c073005c5260b6060804c`;
6. `docs/SEMANTIC_EAR_MOUTH_V1_5_R2_LAUNCH_FIXTURES.json`, 5,451 bytes,
   SHA-256
   `c4768346b55666f7c764e62043ed0e1c96fd8aac8f2ff3d1a8f04566676424d6`;
7. this addendum; and
8. `docs/SEMANTIC_EAR_MOUTH_V1_5_R3_REF_CAS_FIXTURES.json`.

Items 1–6 remain byte-for-byte unchanged. This addendum overrides R2 only
where it names the authoritative consumption fact, claim schema, acquisition
operation, mirror status, crash law, evidence source, preflight, M143–M161,
smoke, and gate order. Every scientific object and every other v1.4/v1.5/R2
clause remains controlling.

Revision 3 changes no graph, data, generator, arm, baseline, candidate, seed,
split, RNG byte, optimizer, epoch, threshold, statistic, Holm family,
geometry, settle rule, checkpoint rule, compute cap, selection rule,
scientific token, or scientific/capability claim. Historical accounting remains one failed v1.4
operating-system invocation, zero scientific attempts begun, zero scientific
attempts completed, zero calibration/result artifacts, zero raw stores, zero
scientific tokens, and zero verdict launches. No production launch authority,
ref, mirror, manifest, preflight, or experiment is created by this proposal.

## 1. Exact invariant and honest threat boundary

The invariant is:

> Within one cooperative local Foundation Git repository and its linked
> worktrees, at most one process may successfully create and verify the fixed
> **direct** launch ref from the absent state. Successful create-only
> compare-and-swap that actually commits direct `R: Z -> B` consumes ordinal 1
> immediately and forever; item-9 final authority+mirror postverification
> determines whether that consumed process becomes an accepted calibration
> launch. Loss, mutation, or replacement of any derived JSON mirror
> cannot make that ref absent and cannot authorize another launch.

The authoritative consumption fact is the fixed Git ref and its exact target
blob defined below. The JSON pathname from R2 is demoted to a derived mirror;
it is never authorization.

In scope are sequential and concurrent processes, linked worktrees sharing one
Git common directory, read-only preflight races, ordinary process death at
every acquisition boundary, stale Git lock failure, and fixture-injected
deletion, mutation, or replacement of the derived mirror at the single
pre-final-revalidation boundary in §8. Every such fixed schedule must fail
closed before scientific state except the single unmutated winner.

The authority namespace itself is cooperative and monotone from the final
preflight observation through every later disposition: no actor may create a
symbolic ref at `R`, delete, retarget, symbolically rewrite, pack away
incorrectly, replace, or directly edit the authoritative ref, its target
object, the Git object database, `packed-refs`, ref lock files, or the Git
executable. Filesystem
rollback, hostile administrators, independent clones, object-database
corruption, and host-power-loss durability are outside this local-CAS claim.
This is not hidden as a security guarantee: Git refs are mutable to a
sufficiently privileged same-user actor, and deleting a custom ref can delete
its reflog. If authoritative-ref deletion is placed inside the threat model,
an external append-only/WORM compare-and-swap authority is required; no
same-repository software marker can prove a bit after an authorized actor has
erased every carrier of it. Reflogs are diagnostic only.

Any observed authority mutation is protocol corruption and blocks the packet.
It never authorizes a repair, ref recreation, or rerun.

## 2. Repository-common authority and deterministic claim

Let `G` be the strict real path of:

```text
git rev-parse --path-format=absolute --git-common-dir
```

evaluated in the exact Foundation repository selected by the execution
manifest. Let the fixed authority ref be:

```text
R = refs/foundation/launch-consumption/v1/
    LM-SEMANTIC-EAR-MOUTH/launch-0001
```

with the displayed line break removed. `git check-ref-format R` must succeed.
Every linked Foundation worktree must resolve the same `G`, object format, ref
format, `R`, and `git rev-parse --git-path R` identity. `R` is derived from no
worktree directory, output directory, `FOUNDATION_COORD_HOME`, `TMPDIR`,
current working directory, environment alias, or actor input.

The derived mirror is the fixed direct child of `G`:

```text
M = G/semantic-ear-mouth-launch-claim-v1-
    LM-SEMANTIC-EAR-MOUTH-launch-0001.json
```

again with the displayed line break removed. No application directory is
initialized. `G` already exists; Git alone manages ref/object storage, and the
winner creates `M` only after authority consumption.

R2's canonical domain `C_lc` remains unchanged. The deterministic claim has
exactly these fields:

```text
schema_version                     = "semantic-ear-mouth-launch-claim-v2"
state                              = "claimed"
packet                             = "LM-SEMANTIC-EAR-MOUTH"
launch_ordinal                     = 1
running_commit                     = exact current clean HEAD
running_transition_event_id        = exact final ready_to_fire -> running event
ready_transition_event_id          = exact immediately preceding ready event
execution_manifest_receipt_id      = selected current receipt
execution_manifest_artifact_sha256 = selected manifest artifact SHA-256
executor_actor                     = "ear-mouth-executor"
frozen_argv                        = exact calibration argv from the manifest
frozen_command_sha256              = SHA-256(C_sci(frozen_argv))
launcher_blob_sha256               = exact frozen launcher implementation SHA-256
git_common_dir_realpath_sha256     = SHA-256(UTF8(realpath(G) + "\n"))
git_object_format                  = exact frozen storage format
git_ref_format                     = exact frozen ref storage format
authority_ref                      = literal R
mirror_relative_to_common_dir      = literal mirror basename above
claim_core_sha256                  = SHA-256(C_lc(object without this field))
```

Timestamp, PID, process nonce, device, inode, native Git object id, and reflog
metadata are excluded. The same lifecycle state therefore produces identical
claim bytes and the same native Git blob id in every contender. Those omitted
values may appear only in later audit metadata and may never enter a seed,
selection, threshold, score, branch, retry, or scientific carrier.

Let `B` be the native Git blob object id for the exact complete `C_lc` bytes,
computed with `git hash-object --stdin` without filters or path context. Let
`Z` be the all-zero object id of the same exact width as `B`: 40 hexadecimal
zeros for a frozen SHA-1 storage repository or 64 for a frozen SHA-256 storage
repository. The implementation must derive and type-check the width from the
frozen object format and returned object id; it may not silently hard-code 40.
The native object id is the ref target and concurrency primitive. Independent
SHA-256 over the raw claim bytes remains the content-integrity identity.

## 3. Frozen Git command surface

The selected execution manifest must freeze all of the following:

- absolute Git executable real path, executable byte SHA-256, and exact
  `git --version` output;
- strict `G`, its real-path digest and device, repository identity, Git object
  format, Git ref storage format, `R`, `M`, and the exact claim schema and
  instantiation algorithm;
- exact launcher implementation blob and SHA-256;
- exact typed argv/stdin **templates** for read-only ref inspection,
  `hash-object --stdin`, `hash-object -w --stdin`, `update-ref`, `cat-file`,
  and final verification, with named placeholders for the later claim bytes,
  `B`, `Z`, running event/commit, and manifest receipt;
- a minimal scrubbed environment template for each plumbing command,
  exact `core.fsync=loose-object,reference`, `core.fsyncMethod=fsync`, and a
  frozen empty `core.hooksPath` override for write plumbing; and
- the exact user-visible calibration argv and its `C_sci` digest.

The launcher uses no shell, alias, hook, text filter, path attribute, replace
object, alternate object database, ref-namespace override, trace injection, or
configuration-derived command. The repository configuration bytes are frozen.
It rejects `objects/info/alternates`, freezes an empty hooks path, sets
`GIT_NO_REPLACE_OBJECTS=1`, and clears all unlisted `GIT_*` variables,
including namespace, object-directory, alternate-object-directory, index,
work-tree, replace, config-count/key/value, and trace variables. It invokes
the frozen executable with explicit `--git-dir=G`. Any binary, version,
environment, object/ref format, template, instantiated input, or pre-invocation
digest mismatch fails `P` before a control write. A `hash-object` exit/output
mismatch occurs only after a claim-candidate object may have been written but
before authority. An `update-ref` exit/output/postcondition mismatch occurs
only after authority may have committed; it follows the absent/consumed/
ambiguous law in §6. Every mismatch is before scientific state.

No production execution manifest is authored until after preregistration
freeze, build, smoke, built-rig PASS, control-plane integration, and full CI.
Disposable smoke uses a fixture manifest marked non-production.

The manifest does **not** freeze the instantiated `running_commit`, running
transition id, its own later receipt id, complete claim bytes, `B`, raw claim
hash, or claim core hash. Those values cannot exist until the manifest has been
receipted and selected and the final running event has been committed. After
that event, preflight instantiates the frozen schema from those now-fixed
inputs and deterministically derives the bytes and hashes. It then instantiates
the frozen command/stdin templates, records the exact realized argv/stdin
digests in the preflight and launch evidence, and rejects any non-template
value. This one-way order prevents a manifest↔claim self-reference while still
freezing the complete command grammar before execution.

## 4. Read-only preflight

Preflight repeats the complete lifecycle, blob, executable, environment,
namespace, claim-byte, and command validation. It computes expected `B` with
`hash-object --stdin` **without** `-w`. It requires:

- `R` absent, with absence distinguished from every Git error;
- no symbolic or prefix-colliding ref and no stale ref lock;
- `M` absent;
- the exact expected object/ref formats and ref name; and
- no authority-corruption incident already recorded.

Preflight does not write a Git object, create/update/delete a ref, create a
reflog, create/delete/rename/chmod/fsync a mirror, construct scientific state,
or advance an RNG or cursor. Any number of preflights may simultaneously
observe absence. Their observations authorize nothing. The executor records
one operational preflight; only the create-only ref transaction decides the
winner.

## 5. Exact create-only transaction and science boundary

After repeating all preflight validations inside the calibration entry, but
before constructing scientific state, each contender performs this order:

1. construct exact deterministic `C_lc` bytes; recompute raw SHA-256, core
   SHA-256, `B`, `Z`, `G`, formats, `R`, `M`, lifecycle, manifest, command,
   launcher, and clean-commit bindings;
2. invoke the frozen no-filter equivalent of

   ```text
   git -c core.hooksPath=EMPTY \
     -c core.fsync=loose-object,reference \
     -c core.fsyncMethod=fsync --git-dir=G \
     hash-object -w --stdin
   ```

   supplying the exact claim bytes; require exit 0 and returned id exactly
   `B`;
3. read `B` back with the frozen `cat-file` command; require type `blob`, exact
   bytes, length, raw SHA-256, parsed schema, and core SHA-256;
4. invoke exactly once, with no timeout retry or fallback, the frozen
   create-only compare-and-swap equivalent of:

   ```text
   git -c core.hooksPath=EMPTY \
     -c core.fsync=loose-object,reference \
     -c core.fsyncMethod=fsync --git-dir=G \
     update-ref --create-reflog \
     -m semantic-ear-mouth-launch-0001 R B Z
   ```

5. treat exit 0 from **this invocation** only as a candidate success pending
   item 6; nonzero exit, signal, timeout, lost subprocess status, existing ref,
   stale lock, prefix collision, or any Git error makes `P` false and
   terminates with `RIG-INVALID-PROVENANCE`;
6. verify through independent Git plumbing that `R` is a direct, non-symbolic
   ref resolving exactly to `B`, `B` is the exact unreplaced blob, the raw/core
   hashes agree, and the reflog is at most diagnostic; a symbolic ref, wrong
   target/type, replacement object, alternate object store, or other failed
   postcondition blocks the packet before science even when `update-ref`
   returned 0; never interpret an existing matching ref as permission for a
   loser;
7. materialize exact claim bytes at `M` using one
   `O_WRONLY|O_CREAT|O_EXCL|O_CLOEXEC|O_NOFOLLOW` open, creation mode `0600`, descriptor
   `fchmod(0400)`, a short-write loop, file fsync, no-follow reread, and common-
   directory fsync; then require exact inode, mode, link count, length, bytes,
   raw hash, and parsed core;
8. cross the single hostile-mirror fault-injection boundary in §8;
9. independently reverify `R -> B`, the blob bytes, and the exact unchanged
   mirror; and only then set both
   `launch_authorization_acquired=true` and
   `launch_mirror_verified=true`; and
10. place the first scientific instruction after both flags.

Actual zero-to-`B` **direct-ref** commit at item 4 consumes ordinal 1
immediately, even if the process dies before item 6. Item 6 recognizes that
consumption; item 9 makes this process an accepted calibration launch. A crash
after direct commit but before item 9 is consumed but not accepted and is never
retried. An unexpected
symbolic-ref transaction is an ambiguous authority incident that permanently
blocks the packet; it is never permission to retry. Items 7–9 decide whether the one consumed
launch may enter science; they never decide whether it may be retried. A
matching ref created by another process is proof that the ordinal is already
consumed, not a bearer token.

Writing deterministic `B` before the ref transaction is machinery, not
authorization or science. A preexisting or orphaned exact blob cannot
authorize anything because only successful creation of `R` from `Z` consumes.

## 6. Crash, retry, and corruption law

Every crash boundary has one fail-closed interpretation:

- death before item 4 leaves no accepted launch; an unreachable deterministic
  blob is harmless;
- death during `update-ref` leaves either no ref, the exact committed ref, or
  an ambiguous/stale Git lock. Exact committed `R -> B` consumes ordinal 1;
  an absent ref permits a new invocation only when Git reports no lock or
  incident; ambiguity or a stale lock blocks pending adjudication;
- death after ref commit, including before mirror creation, after mirror
  creation, or before science, leaves ordinal 1 permanently consumed;
- every fresh invocation that observes an extant `R` at validation fails `P`
  before an object write, mirror mutation, or scientific state. A contender
  already racing from a prior absent observation may have written the same
  deterministic claim-candidate blob, but its losing CAS still fails before
  mirror or scientific state; and
- there is no retry of the same or indeterminate compare-and-swap invocation,
  ref deletion, retarget, adoption, timeout recovery, owner-death recovery,
  stale-lock removal, manual unlock, mirror-as-permission, or successful-
  authority replacement. A fresh process invocation is permitted only after
  independent verification that `R` is absent, no ref lock or incident exists,
  and the prior process died before authority consumption.

Once exact `R -> B` has committed, the ref and target blob remain after
evidence snapshot and every later scientific or consumed-authority incident
outcome. A missing/wrong ref, missing/wrong blob, symbolic ref,
unexpected packed/ref-format state, or authority mutation blocks the packet
and requires incident review. It never restores absence.

## 7. Mirror and immutable evidence

`M` is an inspectable exact-byte mirror only. Its presence is required for the
ordinary winner to enter science, but its absence, mutation, or replacement
cannot erase or recreate `R` and cannot authorize a launch.

The zero-science mirror fault guarantee applies to the fixed §8 injection
boundary before final revalidation. Mirror drift occurring only after item 9
may be discovered after science has begun; it blocks every disposition and
still cannot reopen `R`, but R3 does not relabel that later schedule as a
zero-science fixture result.

Every calibration record, raw-array registry, checkpoint record, and result
must repeat `R`, native `B`, Git object format, raw claim byte length and
SHA-256, claim core SHA-256, ordinal, running transition, and selected manifest
receipt. R2 device/inode claim fields are superseded; mirror inode/stat data is
audit metadata only.

Before calibration adjudication—or immediately after a consumed-authority
crash or mirror incident—a distinct recovery/adjudication actor resolves
authoritative `R`,
reads `B` through the frozen Git plumbing, and commits those exact bytes as:

```text
experiments/ep_kuramoto/
  semantic_ear_mouth_launch_claim_ordinal_0001.json
```

A pre-CAS crash for which `R` is absent and no stale lock/incident remains has
no authoritative launch evidence to snapshot and follows the explicit retry
law in §6. An orphan claim-candidate blob is not snapshotted as consumption.

The actor records `R`, `B`, object/ref formats, byte length, independent raw
SHA-256, core SHA-256, Git/common-dir identity, and observed mirror state. A
present valid mirror must be byte-identical. A missing mirror is recorded as
missing; a malformed or replaced mirror is preserved byte-for-byte with a
`.mirror.partial` suffix plus an incident report. It is never repaired into
authority. The authoritative snapshot is content-addressed with
`foundationctl record-artifact` kind `launch-claim-evidence` and committed
before any calibration disposition.

Adjudication requires exact agreement among the still-extant ref/blob, the
committed authoritative snapshot, the selected manifest, and every scientific
carrier. Mirror drift blocks adjudication; authority drift is a protocol-
corruption FATAL. Neither permits another launch.

## 8. Deterministic hostile routes M143–M161

M001–M142 remain unchanged. R3 overrides the launch interpretation of
M143–M156 and appends M157–M161. Each route begins from a fresh disposable
repository state and must make `P` the first false predicate, emit only
`RIG-INVALID-PROVENANCE`, and create zero scientific state unless the row
explicitly describes the sole unmutated winner used to reach its injection
boundary.

| id | sole mutation or fixed schedule |
|---|---|
| M143 | precreate the exact authoritative `R -> B` before invocation; invocation must not adopt it |
| M144 | leave `R` absent but precreate a zero-byte or partial `M` |
| M145 | alter one claim-schema or fixed identity field, changing expected bytes/B |
| M146 | alter frozen calibration argv, command digest, Git argv, executable, environment, or launcher digest |
| M147 | alter running/ready transition, manifest receipt, or manifest artifact hash |
| M148 | make `M` a symlink, hard link, non-regular entry, or wrong-mode existing entry |
| M149 | derive `G`, `R`, or `M` from a worktree, output path, or `FOUNDATION_COORD_HOME` |
| M150 | invoke create-only CAS sequentially twice; the second must fail even though `R` points to its expected `B` |
| M151 | race two same-worktree CAS invocations |
| M152 | race invocations from two linked worktrees sharing one `G` |
| M153 | kill the winner after durable ref creation but before mirror/science, then retry from the other worktree |
| M154 | after winner CAS and valid mirror verification but before final revalidation/science, unlink only `M`; the winner's revalidation and a linked-worktree retry both fail while `R -> B` remains exact |
| M155 | after materializing authoritative evidence in a disposable zero-science fixture, alter its bytes or ref/blob/hash metadata before validation |
| M156 | construct RNG, cursor, raw store, scientific array, candidate, checkpoint, or model state before both final flags |
| M157 | at the exact M154 boundary, mutate one fixed byte of `M`; winner and linked retry fail while `R -> B` remains exact |
| M158 | at the exact M154 boundary, atomically replace `M` with a new inode containing byte-identical claim bytes, mode `0400`, and link count one; inode identity is the sole failing property and linked retry fails on `R` |
| M159 | at the exact M154 boundary, unlink `M`, kill the winner before its revalidation, then retry from the other worktree; retry fails on `R` and recovery reads exact `B` |
| M160 | before preflight, create `R` as a symbolic ref; preflight rejects it and never invokes `update-ref` |
| M161 | validate a synthetic in-memory scientific-carrier schema fixture, produced without scientific execution or output, after altering exactly one echoed ref/blob/hash field |

M154 is now one operation at one boundary: mirror unlink after durable
authority+mirror and before any science. Mutation and replacement are separate
fresh-state routes. M154 and M159 jointly exercise deletion-plus-retry and
deletion-plus-process-death without treating observably different states as
one mutation. M160 is necessary because Git 2.44's old-zero `update-ref`
operation is not, by itself, an all-ref-kind absence test: `--no-deref` can
replace a preexisting symbolic ref, while the chosen default-dereference form
can create the symbolic ref's target. R3 chooses the latter because its
mandatory direct-ref postcondition detects the trap without erasing the
symbolic ref. Static symbolic refs are rejected before the transaction, and
concurrent authority-namespace mutation after preflight is expressly outside
the cooperative-local invariant in §1.

Positive smoke also proves:

- repeated preflight has no object/ref/mirror/scientific side effect;
- read-only `hash-object --stdin` returns frozen `B` without writing it;
- exactly one of at least 32 mixed-worktree contenders reports CAS success and
  all losers report failure before science;
- a loser whose expected `B` equals the extant target is still rejected;
- a preexisting direct, packed, symbolic, wrong-type, dangling, or prefix-
  colliding authority state is rejected before science;
- replacement-object, external-object-directory, alternates, config-injection,
  and reference-transaction-hook trapdoors are rejected or neutralized by the
  frozen command surface;
- direct ref target type and bytes survive ordinary `git gc --prune=now` and,
  where the frozen ref backend permits it, ref packing;
- SHA-1 and SHA-256 zero-id width handling are exercised when the installed Git
  supports both, with production format mandatory and the other clearly
  labeled portability smoke;
- crashes before object write, after object write/before CAS, during CAS,
  after CAS/before mirror, and after mirror/before science obey §6; and
- evidence is recoverable from `R -> B` after mirror deletion.

M155 and M161 are validation fixtures, not post-hoc mutations of a real
scientific run. They materialize only disposable authority/evidence and a
synthetic carrier-shaped record, respectively, so `P` remains the first false
predicate and scientific state remains zero.

One clearly labeled **outside-scope diagnostic** deletes the authoritative ref
in a disposable repository and confirms that a later old-zero CAS can succeed.
Its expected token is `OUTSIDE-SCOPE-AUTHORITY-ERASURE`, not PASS or a
scientific result. This executable counterexample prevents the cooperative
boundary from being inflated into hostile-admin or rollback safety.

Machinery smoke is 161/161 negative routes plus the declared positive routes.
It uses the ordinary launcher in disposable Git repositories with two linked
worktrees and never creates the production `R`, `M`, manifest, claim, output,
or scientific token.

## 9. Satisfiable gate order

No step may be combined with its reviewer:

1. receipt items 1–8 in §0 as one complete revision-3 freeze cohort at one
   candidate commit;
2. a fresh preregistration referee attacks conservation, threat boundary,
   deterministic bytes, Git command surface, create-only CAS, crash schedules,
   mirror loss, evidence recovery, and M143–M161; only PASS may freeze R3;
3. a distinct builder implements only the frozen typed-event/ref-CAS/mirror
   machinery and produces a new complete built cohort;
4. machinery smoke exercises 161/161 negative routes and all declared positive
   routes in disposable repositories, followed by a fresh built-rig referee;
5. the separately reviewed control-plane execution-manifest rotation is
   integrated and exact full CI passes;
6. while the packet remains `ready_to_fire`, the executor creates and receipts
   one new production execution manifest freezing §3;
7. one final `ready_to_fire -> running` transition atomically selects that
   receipt, supersedes older active manifests, is committed, and—together with
   the exact clean running commit—is then bound into the deterministic claim;
8. the executor runs the read-only preflight once; and
9. at most one accepted calibration launch may cross the final verification
   boundary into scientific work. Process invocations before authority
   consumption obey the fresh-invocation law in §6; no invocation after
   consumption may be adopted or retried.

There is no production-parent initialization before or after built-rig review.
Git owns ref/object storage; the derived mirror is a post-CAS file in already-
existing `G`. Thus no historical operation is claimed by a manifest that did
not yet exist, and the R2 ordering contradiction is removed.

Verdict remains separately gated. Calibration PASS selects frozen
hyperparameters only. No outcome in this lifecycle closes a Living Mind rung
by itself.

## 10. Capability boundary

Even a later composite verdict PASS would establish only the exact finite
synthetic simultaneous three-symbol, two-object, externally requested one-step
task in v1.4. It would not establish natural language, continual learning,
autonomous thought, agency, consciousness, scale invariance, thermodynamic
negentropy, or Raspberry Pi superintelligence. All broader claims and all open
Living Mind rungs require their own independent contracts and evidence.
