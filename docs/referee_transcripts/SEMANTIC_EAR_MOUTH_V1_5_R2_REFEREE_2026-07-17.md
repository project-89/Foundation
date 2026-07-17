# Semantic ear–mouth v1.5 revision-2 preregistration referee — 2026-07-17

**Verdict:** **FATAL**

**Review kind:** preregistration

**Exact pre-report integration candidate attacked:**
`434b5b4f7d095986ad8f798ca1585b5e3fb67380`

**Exact revision-2 author content commit:**
`58e019d6c39224ce4c2b705ce71fef08f52eccea`

**Exact six-receipt revision-2 freeze cohort:**

1. `20260717T185151Z-LM-SEMANTIC-EAR-MOUTH-artifact-a4e24d0c7166`
2. `20260717T185305Z-LM-SEMANTIC-EAR-MOUTH-artifact-b3a7e8d73165`
3. `20260717T185327Z-LM-SEMANTIC-EAR-MOUTH-artifact-c434038f34ec`
4. `20260717T185346Z-LM-SEMANTIC-EAR-MOUTH-artifact-e3f2e1958510`
5. `20260717T185406Z-LM-SEMANTIC-EAR-MOUTH-artifact-48d8d80da2db`
6. `20260717T185427Z-LM-SEMANTIC-EAR-MOUTH-artifact-0e2e9c85e245`

**Referee:** `fresh-ear-mouth-referee`, session
`20260717T223340Z-fresh-ear-mouth-referee-3a1fa5a2`

## Scope and independence

This was a fresh hostile review in a dedicated worktree rooted at the exact integrated candidate above.
I reviewed the complete ordered revision-2 contract: unchanged v1.4 preregistration and fixtures, the
v1.5 amendment and lifecycle fixtures, the R2 launch-consumption addendum and launch fixtures, all six
new receipt events, packet/policy law, prior semantic preregistrations and fixtures, prior semantic FATAL
reports, and exact Git history.

I independently recomputed raw bytes, artifact SHA-256 values, control-event core hashes and ids, Git
blobs, introductions, ancestry, cohort membership, packet status continuity, inherited-object
conservation, mutation numbering, and zero-science accounting. I attacked the ordinary and hostile
launch schedules, linked worktrees, namespace derivation, environment/path aliases, directories,
symlinks, hard links, non-regular entries, mode and fsync order, partial writes and process death,
concurrency, deletion/replacement, evidence snapshotting, command/manifest binding, digest structure,
and the M143–M156 test boundary.

I did not edit any author preregistration, fixture, rig, schema, config, requirement, adjudicator,
execution manifest, experiment, or scientific artifact. I ran no smoke, preflight, calibration,
training, verdict, or other scientific execution.

## Decision

Revision 2 closes the ordinary concurrent-create race while its claim pathname remains present, but it
does not close the stronger law it preregisters. The external pathname is the only durable fact that
ordinal 1 was consumed. R2 then explicitly requires the system to survive deletion of that pathname
before the evidence snapshot. Deletion erases the only fact a fresh invocation can observe; the next
invocation sees the authorized absent state and can acquire ordinal 1 again with the same
`O_CREAT|O_EXCL` operation. The prose declaration that deletion is corruption cannot make an erased bit
observable.

Independently, the ordered build gate is impossible to execute as written. Section 2 requires the
production-parent initialization before built-rig review and requires its resolved facts to be frozen in
the execution manifest. Section 9 puts built-rig review at step 4, creation of that execution manifest at
step 6, and the same initialization at step 7. No implementation can obey both orders.

Each defect is prereg-blocking. The packet must not transition to `frozen`; the correct disposition is
`proposed -> referee_blocked`. None of the six reviewed freeze candidates may be promoted or rotate an
older receipt.

## F1 — deletion erases the sole launch-consumption fact

The addendum establishes these controlling facts:

- successful exclusive creation and verification consumes the only accepted launch (§§1 and 4);
- the claim's **existence** is the fail-closed consumption fact (§4);
- every later invocation must fail `P`, including after process death (§6);
- deletion, rename, or replacement never authorizes a rerun (§6);
- M154 must mutate, delete, or replace the external claim before its evidence snapshot and still make
  `P` the first false predicate with zero scientific state (§8); and
- the separate immutable evidence snapshot is created only later, before adjudication or after a crash
  (§7).

Those statements admit this schedule using only behavior the contract itself requires the fixture to
exercise:

1. Invocation A passes the immutable checks, exclusively creates the production pathname, completes
   acquisition item 8, and therefore consumes ordinal 1. Pause it before the first scientific
   instruction.
2. Inject the deletion branch of M154 before the evidence snapshot. There is now no external claim and
   no committed evidence snapshot. The original inode, core hash, and in-memory acquired flag are not
   discoverable by another process through the frozen namespace.
3. Invocation B starts from the same clean running commit and selected manifest, possibly in the other
   linked worktree. Preflight is required to pass while the final pathname is absent. Acquisition then
   validates the same absent final entry and calls `os.open(..., O_CREAT|O_EXCL, ...)` on that name.
4. Because the name is absent, B succeeds and completes item 8 with a new inode. The composed contract
   has now accepted ordinal 1 twice.

Killing A after step 1 yields the same result: its process-local memory disappears, M154 removes the
path, and no pre-snapshot durable carrier remains. Leaving A alive is already enough, so this finding
does not depend on host crash semantics, PID reuse, stale-lock policy, or scientific output.

The cooperative-host threat statement does not rescue the contract. M154 expressly places external
mutation, deletion, and replacement inside the required hostile fixture surface. Deletion is therefore
an in-scope injected event, not an excluded hostile-administrator conjecture. Nor can an implementation
silently add a second marker: R2 freezes one production claim path, an exact acquisition sequence, and
forbids fallback locks, while the fixture and claim schema name no pre-snapshot append-only consumption
carrier.

M154 is also not testable as one closed route. A byte mutation or replacement leaves an entry that a
later invocation rejects at `O_EXCL`; deletion leaves absence, which preflight defines as PASS and
`O_EXCL` defines as acquirable. One row therefore combines observably different states while demanding
the same first-false `P`. In addition, §7 permits the snapshot only before calibration adjudication,
which can be after scientific state exists, while §8 requires every negative M143–M156 route to have
zero scientific state. The JSON fixture gives M154 no injection boundary that resolves either conflict.

### Required closure for F1

A new preregistration must make consumption remain observable to every later invocation after any
in-scope M154 branch, including deletion before snapshot, and must give M154 a deterministic injection
boundary and expected state. The replacement must demonstrate the combined deletion-plus-retry and
deletion-plus-process-death schedules across linked worktrees. This report identifies the invariant; it
does not author the mechanism.

## F2 — initialization is ordered on both sides of built-rig review

Section 2 says the distinct builder performs the fixed-parent initialization **before built-rig
review**. It also says the initialization command, resolved `G`, device values, modes, and real-path
digest are frozen in the execution manifest.

Section 9 instead requires this order:

1. builder implementation;
2. machinery smoke and built-rig review (step 4);
3. control-plane integration (step 5);
4. executor creation and receipting of the new execution manifest (step 6); and
5. machinery initialization bound by that manifest (step 7).

Thus initialization must occur both before step 4 and after step 6. If it occurs before review, the
executor's step-6 manifest does not yet exist to bind the command and resolved filesystem facts. If it
occurs at step 7, the explicit before-built-rig-review requirement is false. Performing two
initializations is not specified and cannot cure the contradiction: the second encounters preexisting
parents and the first remains unbound to the later exact manifest.

This is not a future implementation detail. The gate order decides what tree and filesystem state the
built-rig referee is reviewing and what historical act the execution manifest attests. The prereg must
choose one total order and state whether review tests a disposable namespace, production initialization,
or both, with the manifest facts available at the step where they are claimed.

## Checks that passed

### Exact six-object cohort

| object | bytes | SHA-256 | receipt suffix |
|---|---:|---|---|
| `docs/SEMANTIC_EAR_MOUTH_PREREG_V1_4.md` | 83,175 | `c7a017484e291e65a86e94012e338aa91581afa72132a7c7be9f04fafd6cb109` | `a4e24d0c7166` |
| `docs/SEMANTIC_EAR_MOUTH_V1_4_FIXTURES.json` | 79,520 | `052b6efb38c305e67b912dac417c460369180eba974b5e26bb572c96587290f4` | `b3a7e8d73165` |
| `docs/SEMANTIC_EAR_MOUTH_V1_5_AMENDMENT.md` | 12,315 | `5f28061d4908701f3996ed44d150384584b26c1d5c2954a28d29f2b432f0f610` | `c434038f34ec` |
| `docs/SEMANTIC_EAR_MOUTH_V1_5_LIFECYCLE_FIXTURES.json` | 4,789 | `8fec0e21321e9cf605add52e4da819843d236d8224fdff005cf6be47bf8335d0` | `e3f2e1958510` |
| `docs/SEMANTIC_EAR_MOUTH_V1_5_R2_AMENDMENT.md` | 16,408 | `57bc52a1be84fb456f3c9ab9bdc49d6ba6361f91981c073005c5260b6060804c` | `48d8d80da2db` |
| `docs/SEMANTIC_EAR_MOUTH_V1_5_R2_LAUNCH_FIXTURES.json` | 5,451 | `c4768346b55666f7c764e62043ed0e1c96fd8aac8f2ff3d1a8f04566676424d6` | `0e2e9c85e245` |

The four inherited objects are byte-identical to the prior v1.5 cohort. The only author-content changes
from `7176e5b47118b7dd357d84c263f503bd79bbadcb` to
`58e019d6c39224ce4c2b705ce71fef08f52eccea` are the two R2 documents. No semantic rig, schema,
requirements, config, adjudicator, execution manifest, calibration artifact, result, raw-array
directory, scientific token, or production launch claim was added or changed.

### Receipt and Git ledger

Each of the six events passed independent raw-byte and core-identity checks:

| suffix | event bytes | raw event SHA-256 | recomputed core SHA-256 |
|---|---:|---|---|
| `a4e24d0c7166` | 858 | `2090b7241aac4e72ad78c8d8ccf393357c9e328d87040de93d986c43bfe37b78` | `a4e24d0c7166e8d91357eb699b70918044d593f0d6351e0032850a41969657ac` |
| `b3a7e8d73165` | 869 | `ffc2ecd61a4381e9817f9ff8d3b27d37570f53d39bf5dc3822d2deb2f5204800` | `b3a7e8d731657c78fef551e692114407c0c1fc1485a187289d08efd6b13ff706` |
| `c434038f34ec` | 881 | `aee1f7506f7ab817ac95fefdecb091c1eddc2aac5d254fb2c9ab98046cf5ddf0` | `c434038f34ec2a01a8467d8bbf1e1266a0744e0f3d9101b205ee02b9f5fb8342` |
| `e3f2e1958510` | 887 | `e3f1cbb0a830c7ba7c275adc4d1ee58a1d78cb2275a679c6b91ce7776bf7fd55` | `e3f2e195851072effe64de0f9bcf35e2b5f7f50cb5576544fda37f5d026e069b` |
| `48d8d80da2db` | 883 | `f1f9f00d913f1c1aa043d6c482d8145f06e0a0c0c05c595be61fd8de7734641f` | `48d8d80da2dbbbb841ffc25d45ee4cf02a70c630f10776154385f75392b10b86` |
| `0e2e9c85e245` | 885 | `2069ff697ffdeeaf110c150540973367130100b72fd4ed60056c5080f2e97455` | `0e2e9c85e245f4573c961868f94bd0232c1702eb3670369965ea538e736938b3` |

For every event, canonical `C_ctl` reserialization equals its raw bytes; deleting exactly `id`,
`content_sha256`, and internal `_path` reproduces the recorded core; the first twelve core hex digits
equal the id and filename suffix. All six events were introduced together and only once at
`d13b8aba5e608b895be27f47e27e86b3c4873bb2`. Their common candidate is the strict ancestor
`58e019d6c39224ce4c2b705ce71fef08f52eccea`; candidate, introduction, and reviewed HEAD blobs agree.
That introduction transaction adds exactly the six events and packet entries.

All six packet entries have `gate_role=freeze_candidate`, `status=present`, their exact receipt ids,
paths, sizes, hashes, and candidate commit. The packet remains `proposed`. Before disposition its status
census is two `frozen`, ten `present`, ten `superseded`, and seven `verified`; FATAL must leave every
artifact status unchanged.

### Machinery attacks that otherwise close

- Resolving the strict real `git-common-dir` makes the namespace common to linked worktrees and ignores
  working-directory, output-directory, `TMPDIR`, and `FOUNDATION_COORD_HOME` aliases.
- With an extant pathname and unmodified parents, one `O_CREAT|O_EXCL` call gives exactly one winner for
  sequential, same-worktree, and linked-worktree contenders. `O_NOFOLLOW`, `fstat`, link-count, device,
  mode, byte, core-hash, and final `lstat` checks reject the named static symlink/non-regular/hard-link
  cases inside the stated cooperative-local threat scope.
- `0600` creation followed by descriptor `fchmod(0400)`, a short-write loop, file fsync, independent
  no-follow reread, directory fsync, and final identity checks provide a coherent fail-closed process-
  death protocol while the pathname survives. A zero-byte or partial extant claim blocks retry.
- The claim core digest is not circular: it excludes exactly its own field. Raw evidence SHA-256 is
  computed outside the claim. Device, inode, and timestamp are explicitly forbidden from scientific
  selection.
- The selected manifest binds exact argv, command digest, launcher blob, receipt, artifact SHA, running
  transition, ready transition, actor, and clean commit. No path/environment escape is authorized.
- M143–M153 and M155–M156 are uniquely numbered after unchanged M001–M142 and have the declared
  first-false `P`/`RIG-INVALID-PROVENANCE` route. F1 is specifically why M154 does not close.

### Scientific and capability boundary

The historical accounting remains one failed v1.4 operating-system invocation, zero scientific
attempts begun or completed, zero semantic calibration/result artifacts, zero raw stores, zero
scientific tokens, and zero verdict launches. R2 authorizes at most one future accepted calibration
launch and no verdict launch, but this FATAL authorizes neither. No reviewed object changes a graph,
data, generator, arm, baseline, candidate, seed, split, RNG byte, optimizer, epoch, threshold,
statistic, Holm family, geometry, settle/checkpoint law, compute cap, selection rule, result token, or
capability claim. All broader Living Mind rungs remain open.

## Required disposition

Record this FATAL against the clean commit containing this immutable report and bind exactly the six
listed receipts. Transition `LM-SEMANTIC-EAR-MOUTH` atomically from `proposed` to `referee_blocked`.
Leave all six R2 freeze candidates `present`, the prior v1.5 candidates `present`, the older v1.4 pair
`frozen`, and unrelated statuses untouched.

The next action is a narrow author repair closing both the erased-consumption schedule and the impossible
initialization/manifest/review order, with a newly receipted complete composed cohort and fresh
preregistration review. No rig build, production initialization, execution manifest, preflight,
calibration, verdict, result, claim promotion, or rung closure is authorized.
