# Semantic ear–mouth v1.5 revision-3 preregistration referee — 2026-07-18

**Verdict:** **PASS**

**Review kind:** preregistration

**Exact clean pre-report integrated HEAD attacked:**
`a2163b2e323a5d45b6c9dd4e5781b9ffd10625c9`

**Exact revision-3 author candidate shared by every reviewed receipt:**
`0e81d93c42bd7e49fbefe820984adcf7ca8ef4fc`

**Exact common receipt-introduction transaction:**
`eb408b4572c4e06a8f16777e9dbf6789bab6eebe`

**Exact eight-receipt revision-3 freeze cohort:**

1. `20260718T000103Z-LM-SEMANTIC-EAR-MOUTH-artifact-f7c4e6ea04aa`
2. `20260718T000103Z-LM-SEMANTIC-EAR-MOUTH-artifact-99805b577505`
3. `20260718T000103Z-LM-SEMANTIC-EAR-MOUTH-artifact-76100e800d79`
4. `20260718T000103Z-LM-SEMANTIC-EAR-MOUTH-artifact-2acb7738a172`
5. `20260718T000225Z-LM-SEMANTIC-EAR-MOUTH-artifact-e9ece7188716`
6. `20260718T000225Z-LM-SEMANTIC-EAR-MOUTH-artifact-e9021cc68795`
7. `20260718T000225Z-LM-SEMANTIC-EAR-MOUTH-artifact-57356d098289`
8. `20260718T000225Z-LM-SEMANTIC-EAR-MOUTH-artifact-bbc5e03aa6f5`

**Referee:** `fresh-ear-mouth-referee`, session
`20260718T011407Z-fresh-ear-mouth-referee-50a01b52`

## Scope and independence

This was a fresh hostile review in the dedicated branch
`codex/semantic-v15-r3-referee`, rooted at the exact clean HEAD above. I read
the complete ordered R3 contract: unchanged v1.4 preregistration and fixtures,
unchanged v1.5 amendment and lifecycle fixtures, unchanged R2 addendum and
launch fixtures, the R3 direct-ref-CAS addendum and fixtures, all eight current
receipt events, packet and policy law, and both prior v1.5/R2 FATAL reports.

I independently recomputed raw artifact bytes, scientific JSON bytes, artifact
SHA-256 values, Foundation `C_ctl` event bytes and core ids, Git blobs,
introductions, ancestry, packet status continuity, inherited-object
conservation, exact effective mutation composition, and zero-science
accounting. I attacked direct-ref consumption versus accepted launch, old-zero
CAS across linked worktrees, Git 2.44 symbolic-ref dereference behavior,
SHA-1/SHA-256 object-id width, crash and stale-lock schedules, mirror
deletion/mutation/replacement, evidence timing, manifest/claim temporal
self-reference, fsync/hooks/alternates/replacement/configuration surfaces,
authority erasure, M155/M161 testability, and the total gate order.

I did not edit an author artifact, rig, schema, requirements file, config,
adjudicator, execution manifest, experiment, or scientific artifact. I ran no
rig smoke, preflight, calibration, training, verdict, or other scientific
execution. Git feasibility probes used fresh disposable repositories only. I
did not create, delete, inspect, or mutate the production authority ref or
mirror.

## Decision

Revision 3 closes both blocking defects in the R2 FATAL.

First, launch consumption no longer lives in a deletable JSON pathname. The
authoritative bit is the fixed direct Git ref `R` and its exact deterministic
blob `B`. A successful zero-to-`B` direct-ref transaction consumes ordinal 1
immediately. The mirror is derived evidence: losing, mutating, or replacing it
can prevent the consumed winner from entering science, but cannot make `R`
absent or permit another compare-and-swap. Deletion-plus-retry and
deletion-plus-process-death are now separate, executable zero-science routes.

Second, the impossible R2 initialization order is gone. There is no production
parent initialization. The builder and built-rig referee finish before the
production execution manifest exists; the executor then creates and receipts
that manifest while the packet is `ready_to_fire`; one committed transition
selects it; only afterward are the running commit, running event, manifest
receipt, deterministic claim bytes, `B`, and raw/core hashes instantiated.
The manifest freezes the grammar and implementation before execution without
claiming knowledge of values that do not yet exist. There is no temporal
self-reference.

The remaining limitation is explicit and testable rather than hidden: the
authority namespace is cooperative. Deleting the authoritative ref is outside
the claimed invariant, and the contract requires a disposable executable
counterexample showing that deletion permits a later old-zero CAS. That
limitation is scientifically honest. The R3 contract does not claim hostile
administrator, rollback, independent-clone, or power-loss safety.

No blocking ambiguity remains at preregistration. This PASS freezes machinery
law only. It is not evidence that a builder implemented the law, that smoke
passes, that a process acquired authority, or that any scientific gate, token,
claim, or Living Mind rung closed.

## Exact contract objects and conservation

| object | bytes | SHA-256 | reviewed receipt suffix |
|---|---:|---|---|
| `docs/SEMANTIC_EAR_MOUTH_PREREG_V1_4.md` | 83,175 | `c7a017484e291e65a86e94012e338aa91581afa72132a7c7be9f04fafd6cb109` | `f7c4e6ea04aa` |
| `docs/SEMANTIC_EAR_MOUTH_V1_4_FIXTURES.json` | 79,520 | `052b6efb38c305e67b912dac417c460369180eba974b5e26bb572c96587290f4` | `99805b577505` |
| `docs/SEMANTIC_EAR_MOUTH_V1_5_AMENDMENT.md` | 12,315 | `5f28061d4908701f3996ed44d150384584b26c1d5c2954a28d29f2b432f0f610` | `76100e800d79` |
| `docs/SEMANTIC_EAR_MOUTH_V1_5_LIFECYCLE_FIXTURES.json` | 4,789 | `8fec0e21321e9cf605add52e4da819843d236d8224fdff005cf6be47bf8335d0` | `2acb7738a172` |
| `docs/SEMANTIC_EAR_MOUTH_V1_5_R2_AMENDMENT.md` | 16,408 | `57bc52a1be84fb456f3c9ab9bdc49d6ba6361f91981c073005c5260b6060804c` | `e9ece7188716` |
| `docs/SEMANTIC_EAR_MOUTH_V1_5_R2_LAUNCH_FIXTURES.json` | 5,451 | `c4768346b55666f7c764e62043ed0e1c96fd8aac8f2ff3d1a8f04566676424d6` | `e9021cc68795` |
| `docs/SEMANTIC_EAR_MOUTH_V1_5_R3_AMENDMENT.md` | 27,845 | `a9d8ecb5215ab6c00418f3766013dc47b4be83a6387c27fc0972310592c02895` | `57356d098289` |
| `docs/SEMANTIC_EAR_MOUTH_V1_5_R3_REF_CAS_FIXTURES.json` | 7,994 | `c8d4fee062380b0134f6d26547ec36f2f71ebdc2ff7ab4bbe3ec38d21a4329c3` | `bbc5e03aa6f5` |

The first six objects are byte-identical to their historical author blobs at
`ae13f42086d535d2f4704967f00a41be01702467`,
`7176e5b47118b7dd357d84c263f503bd79bbadcb`, and
`58e019d6c39224ce4c2b705ce71fef08f52eccea`, respectively. All four fixture
files reproduce exact compact `C_sci` bytes with sorted keys, ASCII escaping,
no NaN, and one trailing LF. The R3 author delta from the integrated R2 FATAL
contains only the R3 amendment, R3 fixture, packet proposal/transition, and
durable handoff. No experiment file or scientific carrier changed.

The effective mutation list is exact and total:

- v1.4 contributes unchanged `M001–M132`;
- v1.5 contributes unchanged `M133–M142`;
- R3 overrides the R2 interpretation of `M143–M156`; and
- R3 appends `M157–M161`.

The resulting list is exactly 161 unique contiguous ids, `M001–M161`. R2's
older `M143–M156` text remains immutable history, not a second active set.
Every effective R3 tail row has first false predicate `P`, token
`RIG-INVALID-PROVENANCE`, and a zero-science construction.

## Receipt and Git ledger

Each event raw file equals exact indented, sorted, UTF-8/non-ASCII `C_ctl` plus
one trailing LF. Removing exactly `id`, `content_sha256`, and internal `_path`
reproduces the recorded core digest; the first twelve digest hex characters
match both event-id and filename suffix. Artifact bytes and hashes match each
payload and the candidate Git blobs.

| suffix | event bytes | raw event SHA-256 | recomputed core SHA-256 |
|---|---:|---|---|
| `f7c4e6ea04aa` | 858 | `7f4a1c00f3748bf30d338827b710dfe8a48a9fc283922959936137cf5e2e5222` | `f7c4e6ea04aac617d1071ba9f59b6c3cc6950bc224c10822f971607660c9aea2` |
| `99805b577505` | 869 | `4d3728c1cdd4c6300b1c1333ffad614c76a2eb46fe122925d796e9fcc5d9fb2d` | `99805b577505dbd477abbf21b0d0694b90dac6b1770a656c51f0ea45c982baa4` |
| `76100e800d79` | 877 | `500c60bcb99fdbbb1f635f23a5826a42c6b30b21c094806e8300a3c6cc5bb295` | `76100e800d79fe68f63c6a2062ad990af219a9c552d801a0ad2c94bf558ad396` |
| `2acb7738a172` | 887 | `2adf0a85ec213838ec84f772366547966b09de7599c9d717db7f7ef07bd65384` | `2acb7738a172c6bdf6081e7d6e6bdd05beafbcbfda6dbfa4d256eabce7c2a210` |
| `e9ece7188716` | 918 | `32ec32b935945b4276f05f31b4dc6523220b4000ccba6c4b39f15fb7e09fc5c9` | `e9ece7188716c26fb3d3034f4f6cbfc53d66dc0263b37ebfd5c6f288d0b13b90` |
| `e9021cc68795` | 916 | `ac0c71364911bef11a4633286afd137cdc67ce92058bca2da49839d3f196aa29` | `e9021cc68795ddb54b73cdbdf59c4473461c90a53f3a9c2c3230216d6ad90b66` |
| `57356d098289` | 893 | `dfe997480569ca1770086622c513c2457f3810938fa617dadd64a17cc8589548` | `57356d098289b0d502d9df5b2f786eee15a26a5c0f46109e1b782382340cba8d` |
| `bbc5e03aa6f5` | 889 | `51656cabf8ec2bcdbb11b38978484a3d0654ca4959de32990c85cb0f316a8f9e` | `bbc5e03aa6f525b569ad70e796d01b529880c2eb20e33445c4ffc6a40881f282` |

All eight events have exactly one introduction on the reviewed ancestry:
`eb408b4572c4e06a8f16777e9dbf6789bab6eebe`. That transaction's sole parent is
the shared candidate `0e81d93c42bd7e49fbefe820984adcf7ca8ef4fc` and it adds exactly the eight
events plus their eight `present` packet entries and the next-action update.
Every introduction blob equals the current raw bytes. Candidate, introduction,
and reviewed HEAD satisfy the strict chain

```text
0e81d93c42bd7e49fbefe820984adcf7ca8ef4fc
  -> eb408b4572c4e06a8f16777e9dbf6789bab6eebe
  -> a2163b2e323a5d45b6c9dd4e5781b9ffd10625c9.
```

Before disposition the packet is `proposed`; artifact status census is exactly
2 `frozen`, 18 `present`, 10 `superseded`, and 7 `verified`. The eight R3
receipts are exactly the newest `present` freeze cohort. A PASS transition must
freeze exactly those eight, supersede all fourteen older active
freeze-candidate receipts (the two v1.4 frozen rows, four v1.5 present rows,
and six R2 present rows), and leave the ten already-superseded and seven
verified non-freeze artifacts unchanged.

## F1 closure — authority survives mirror erasure

### Direct-ref consumption and accepted launch

The contract cleanly distinguishes two facts:

1. successful direct `R: Z -> B` commit consumes ordinal 1 immediately; and
2. final authority-plus-mirror postverification decides whether that already
   consumed process becomes an accepted calibration launch.

This distinction closes crash-before-mirror and mirror-failure schedules
without inventing a retry. A consumed-but-unaccepted process leaves the packet
blocked forever. A matching ref created by another contender is evidence of
prior consumption, never a bearer credential. No existing matching target can
be adopted.

The claim bytes are deterministic because timestamp, PID, nonce, device,
inode, native object id, and reflog metadata are excluded. `B` is computed from
exact `C_lc` bytes without filters; independent raw/core SHA-256 remains the
content identity. `Z` is derived from the frozen native object format and the
returned id width rather than hard-coded.

### Disposable Git 2.44 feasibility attacks

Fresh temporary repositories under Git `2.44.0` reproduced the controlling
semantics for both SHA-1 and SHA-256 storage:

- read-only `hash-object --stdin` returned the deterministic id without
  writing it; `-w` later returned the same id and exact blob bytes;
- ids and zero values were 40 hex characters for SHA-1 and 64 for SHA-256;
- linked worktrees resolved one common directory and a two-contender old-zero
  race produced exactly one success (`0`) and one failure (`128`);
- a later contender failed even though its expected `B` equaled the extant
  target;
- the direct ref and blob survived `pack-refs --all` and
  `git gc --prune=now`;
- a stale loose-ref lock made the transaction fail while `R` remained absent;
- default dereference against a preexisting symbolic `R` returned success by
  creating the referent while leaving `R` symbolic, so R3's mandatory direct
  postcondition catches exactly the stated trap;
- `--no-deref` with old zero replaced the symbolic ref itself, confirming why
  R3 does not use it; and
- deleting the authoritative ref in the disposable repository allowed a later
  old-zero CAS to succeed, confirming the required
  `OUTSIDE-SCOPE-AUTHORITY-ERASURE` counterexample.

No production ref, mirror, object, or lock participated in these probes.

### Crash, lock, and fresh-invocation schedules

Before CAS, an orphan deterministic blob is non-authoritative. During CAS,
the only admissible observations are absent with no lock/incident, exact
direct `R -> B`, or ambiguous/stale-lock state. Only the first permits a fresh
invocation after independently established pre-consumption death; exact ref
means consumed and ambiguity blocks. After CAS, every death point is consumed
with no retry. Nonzero, signal, timeout, or lost subprocess status never grants
permission. This is a total fail-closed schedule under the declared monotone
authority assumption.

### Mirror and evidence attacks

The winner creates the mirror only after CAS and independently revalidates ref,
blob, and mirror before setting both final flags. `M154`, `M157`, and `M158`
separate unlink, one-byte mutation, and byte-identical inode replacement at
one fixed pre-science boundary. `M159` composes unlink, winner death, and
linked-worktree retry. In every route, `R -> B` remains exact, the winner or
retry fails `P`, and scientific state remains zero.

Recovery derives evidence from `R -> B`, never from the mirror. The committed
snapshot is exact authoritative blob bytes; missing or malformed mirror state
is separately recorded and blocks disposition. Later mirror drift may occur
after science and is therefore not mislabeled zero-science, but it still
cannot reopen authority.

`M155` is testable without a scientific run because it mutates disposable
authoritative evidence before validation. `M161` is testable without a
scientific artifact because it validates a synthetic in-memory carrier-shaped
record after changing one echoed authority field. Both remain `P` routes with
no RNG, cursor, raw store, candidate, checkpoint, output, or token.

## F2 closure — one satisfiable temporal order

The manifest freezes executable identity, repository/common-dir identity,
object/ref formats, claim schema and instantiation algorithm, launcher blob,
calibration argv, command templates, stdin templates, scrubbed environments,
fsync configuration, and empty hooks path before execution. It deliberately
does not freeze its own later receipt, the later running event/commit,
instantiated claim bytes, `B`, or claim hashes. Those values are derived only
after the manifest receipt is selected and the running event is committed.

The exact order is therefore acyclic:

1. freeze this eight-object preregistration cohort;
2. fresh preregistration PASS;
3. distinct builder creates a complete built cohort;
4. disposable 161-route smoke followed by fresh built-rig review;
5. separately reviewed manifest-rotation control repair plus exact full CI;
6. executor creates and receipts the production manifest while still ready;
7. one committed transition selects it and supplies the clean running state;
8. one read-only preflight instantiates and validates the future claim; and
9. at most one CAS winner may pass final ref/blob/mirror verification into
   scientific work.

There is no production-parent initialization on either side of built-rig
review. The R2 ordering contradiction is removed rather than moved.

After final authority and mirror verification, the unchanged v1.4 scientific
gate precedence remains the single total order
`P -> G0A -> GSETTLE -> GB -> G0B -> G1 -> G2R -> G2N -> G3`.
Lifecycle provenance failure cannot be overwritten by a later scientific
token.

## Command-surface and threat-boundary findings

The future launcher must freeze and verify the absolute Git executable and
bytes, exact version output, argv/stdin templates, repository configuration,
formats, strict real common directory, and minimal environment. It must use
explicit `--git-dir=G`, no shell or aliases, no-filter hashing, an empty hooks
path, `core.fsync=loose-object,reference`, `core.fsyncMethod=fsync`,
`GIT_NO_REPLACE_OBJECTS=1`, no object alternates, and no unlisted `GIT_*`
variables. The required positive smoke expressly attacks config injection,
reference-transaction hooks, replacement objects, external object stores,
alternates, and ref namespaces. A mismatch may consume or orphan control bytes
but can never authorize science. These are build obligations, not presumed
implementation facts; built-rig review must kill any shortcut.

The authority-erasure limitation is explicit: same-user deletion or retarget
of `R`, target-object deletion, object-database corruption, rollback,
independent clones, hostile administration, and power-loss durability are not
claimed. The mandated deletion diagnostic demonstrates the exact failure
rather than hiding it behind prose. Extending the threat model would require
an external append-only/WORM authority and a new preregistration.

## Zero-science and capability boundary

The historical ledger and current tree agree on exactly one failed v1.4
operating-system invocation and zero scientific attempts begun or completed.
There is no semantic calibration JSON, result JSON, calibration raw directory,
verdict raw directory, launch evidence snapshot, production manifest for R3,
production authority ref, derived mirror, or scientific token in this proposal.
No observed metric could select any R3 machinery choice.

R3 changes no graph, data, generator, arm, baseline, candidate, seed, split,
RNG byte, optimizer, epoch, threshold, statistic, Holm family, geometry,
settle/checkpoint law, compute cap, scientific selection, terminal token, or
claim. Even a future composite verdict PASS would remain scoped to the frozen
finite synthetic simultaneous three-symbol, two-object, externally requested
one-step task. It would not establish natural language, continual learning,
thought, agency, consciousness, scale invariance, resource advantage, or a
complete mind.

## Required disposition

Record this PASS against the clean commit containing this exact immutable
report and bind exactly the eight receipts listed above. Transition
`LM-SEMANTIC-EAR-MOUTH` atomically from `proposed` to `frozen`. Freeze exactly
the eight R3 receipts, supersede every strictly older active freeze-candidate
generation, and leave unrelated built/manifest artifacts unchanged.

The next lawful action is a distinct builder implementation of the exact
typed-event/direct-ref-CAS/mirror machinery. Only machinery smoke in disposable
repositories is authorized after freeze. No production manifest, preflight,
authority claim, calibration, verdict, scientific result, claim promotion, or
rung closure is authorized by this review.
