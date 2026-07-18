# EP Runtime Bridge Projected-Pair Adapter v3.3 — Fresh Foundation Referee

Date: 2026-07-18
Actor: `fresh-runtime-referee`
Role: `referee`
Session: `20260718T185048Z-fresh-runtime-referee-36220bb1`
Packet: `FND-LEAN-MIND-BRIDGES`
Review kind: `software`

Verdict: **PASS**

## Decision

The v3.3 checker-only recovery packet passes independent Foundation software
review. I found no surviving version of the four accepted runtime FATALs inside
the sealed evidence boundary, no contradiction between the v2 repair source and
the reconstructed v3.2 runtime candidate, and no break in the v3.3 checker,
cohort, receipt, or registration chain.

This is an evidence-only PASS. It does not apply the candidate to production,
promote a builder or built rig, transition the packet, rotate an artifact,
award BODY or LEARNING credit, validate settle or gradient science, or establish
continual learning, language, WIRE/N2 semantics, or a living mind. The packet
remains `proposed`.

The heap was opened and every relevant shard was reweighed. The author handoff
was treated as a map of the claimed boundary, never as proof of its contents.

## Reviewed lineage

The clean review baseline was:

- branch `codex/living-mind-grounded-operator`;
- commit `5e00d1cad490056fc405bada0bdb42948298a4c7`;
- tree `fdc30fd3819a90460b0db255caecd90a087a03c3`;
- no tracked or untracked changes.

The reviewed v3.3 chain is linear and separates source, execution output,
receipts, bindings, and handoff:

- final source seal:
  `5b719ab0a06256126abed62e5089dc6a94159fab`, tree
  `c3e4aca221131d2978a14cc11eb832d1400f5fca`;
- evidence candidate:
  `781144e052ccf8b2ba450319fe3f3bfde9422f4a`, tree
  `1a684654601c8ce26e4eb06fa9e436c192977aca`;
- eight append-only artifact events:
  `249efded8e7384826a3d2b0042f99e678bf37f31`, tree
  `9c558d47e513b29afe23e88a8f8c0db24e2dee76`;
- seven unique claim/packet bindings:
  `e46fefdb404a494c7b16c74c5132e6fbe66e685b`, tree
  `b74a94c7560fa3787e04010b113eb9fa2d5b6d59`;
- author handoff only:
  `5e00d1cad490056fc405bada0bdb42948298a4c7`, tree
  `fdc30fd3819a90460b0db255caecd90a087a03c3`.

Diff inspection confirms that descendants of the final source seal add only
the four v3.3 execution-output files, then artifact events, then claim/packet
bindings, then the author handoff. The checker, invocation, write-control
record, and pre-run plan at review HEAD are byte-identical to their blobs at
the source seal.

## Method and execution boundary

This review was static and read-only until this report was written. I read the
packet and all five packet claims; `AGENT.md`, `STATE.md`, governance policy,
schemas, and control-plane instructions; the original runtime FATAL; the v2
candidate and prior v2 referee report; the complete v2 patch, Rust harness,
Lean contract, and certificate; the complete v3.2 runner/checker package; the
complete v3.3 checker package; all retained cohort records and logs; all eight
v3.3 artifact events; the current claim/packet bindings; the author handoff;
and the quarantined production diff.

I did not execute the v3.3 checker, the v3.2 checker or runner, any test, Cargo,
Lean, `ci/check.sh`, or CI. No runtime materialization or production change was
made. Read-only Git and filesystem inspection, byte hashing, JSON inspection,
and governance-only `foundationctl check --strict` are the review tools used.

## Original FATAL challenge

### F1 — visible binary32 total could escape the rails

The reviewed v2 patch is exactly:

- SHA-256
  `084b6648a17282e3c161a9e0d5347c49eb1dc02410529f372a8d3759c3f8c7aa`;
- 43,889 bytes;
- based on runtime commit
  `8fead7f0ab1a9170225e3b14f7ad38b9bba31f72`, tree
  `dbb0c371259e40b00e7e48ab98c400bc6f7f0294`.

`apply_projected_reciprocal_batch` now preflights the whole active batch before
the first coupling write. Each active pair must be a proper involution, and the
slow, fast, and delta words must be finite and bit-symmetric. It computes:

```text
updated_fast      = fast + delta
raw_total         = slow + updated_fast
projected_total   = clamp(raw_total, k_min, k_max)
planned_fast      = projected_total - slow
visible_post_total = slow + planned_fast
```

Acceptance separately requires the reconstructed visible total to lie on the
inclusive rails and to have the same binary32 word as the projected total.
Only after every pair passes does the commit loop write the same residual word
to both directed halves.

The original `slow=1e30`, `fast=-1e30`, `delta=0`, rails `[0.5,1.0]` fixture is
therefore rejected before either half-edge is written. Direct source tests also
cover a late unrepresentable pair, a late nonfinite pair, both inclusive rail
endpoints, and an in-rail but bit-inexact reconstruction. I found no remaining
partial-write or visible-rail survivor in the claimed active-pair boundary.

### F2 — early exits retained stale current-fire bits

`ep_window` now calls `ep_clear_current_fire` and clears the last disposition
before the first guard. Disabled, inactive-target, cold-phase, and coherence-
gate returns all occur after that common clear. The helper clears the aggregate
flag and the active edge prefix; all inspected consumers range over that active
prefix. Runtime and harness fixtures prime a previous fire before challenging
each named exit.

The Lean model clears its entire abstract `Edge` map. That refinement is sound
only when the abstract edge carrier denotes the current active edges, which is
the stated and tested boundary; it is not a theorem about unused capacity-tail
bytes.

### F3 — unchecked counters could panic or wrap after mutation

All four EP counters use one total successor, `saturating_add(1)`. Update and
write-rejection successors are computed before the substrate transaction; the
phase and gate paths use the same helper. Static search of the repaired source
found no production `+= 1` survivor for these counters. The evidence exercises
`MAX-1` and `MAX` for update, rejection, phase-skip, and gate-skip paths in both
debug and release profiles.

Saturation is deliberately lossy after exhaustion and is documented as such.
The candidate makes no exact post-exhaustion cardinality claim.

### F4 — the full-library result was nondeterministic and lacked replayable raw evidence

The repair routes the historical no-default library entropy surface through a
site-labelled seeded test seam. Production builds keep ambient entropy through
the `cfg(not(test))` macro branch. The previously flaky
`test_alpha_inter_bypassed_in_noise_phase` uses `new_cubic_seeded`; remaining
direct `thread_rng()` occurrences are within the production macro branch,
excluded feature/binary surfaces, or comments. That is the declared no-default
library boundary, not a global determinism claim.

The repaired candidate pins `rust-toolchain.toml` at SHA-256
`9cbde07377abdce69bc9580adb0315d52e2a09d6494a2005550a7e6733d9688b`.
The retained evidence records Rust 1.90.0 commit
`1159e78c4747b02ef996e55082b704c09b970588` and Cargo 1.90.0 commit
`840b83a10fb0e039a83f4d70ad032892c287570a` from inside the reconstructed
candidate.

The historical 431/432 then 432/432 observation has no surviving raw stdout or
stderr. `historical_v1_observation.json` says exactly that, uses
`raw_log_present: false` and a null raw-log hash, and does not fabricate bytes.
The new v3.2 cohort replaces that missing replay boundary rather than rewriting
history.

## Exact patch/source correspondence

The v3.2 runner source is SHA-256
`cae4c9f06b9ab89ce5acf7ef0696395a6e618fc35907e78a84453c1369ce0995`
and 24,823 bytes. Its sealed two-argument contract reconstructs the exact base
tree, applies the exact 43,889-byte v2 patch, pins `Cargo.toml`, `Cargo.lock`,
and the toolchain, then runs only inside the reconstructed candidate.

The retained candidate directory still exists at the canonical path
`/private/tmp/foundation-pair-adapter-v3-2-run.SoBwkq/06_intelligence/coherence_lattice/lattice_engine`.
I independently hashed all fourteen derived candidate files. Every value
matches the `CANDIDATE_SHA256` map in the v2 certificate, including:

- `src/fields.rs`:
  `3791ef39497f37b047075e705f06023c0705ad1b794b7f79229a0e929c5ae780`;
- `src/parallel.rs`:
  `c8689a68506c1b07329fe9a8618318e579c898bf557ebab41c1b32277d5294b9`;
- `src/lib.rs`:
  `bd380d239eaa1aae40da10c47d5a9c453b3800d414ad38a7ed366001bf57226e`;
- `rust-toolchain.toml`:
  `9cbde07377abdce69bc9580adb0315d52e2a09d6494a2005550a7e6733d9688b`.

The base `Cargo.toml`, `Cargo.lock`, and source blob/SHA identities independently
resolve from commit `8fead7f...` to the values pinned by the certificate. The
v2 identity maps are not accepted as self-proving declarations; the exact base
tree plus patch reconstruction and retained derived-source hashes supply the
cross-check.

## Lean contract boundary

`Foundation/Rung0_Substrate/EngineProjectedPairAdapterV2.lean` is SHA-256
`6f951212071c7c4ad7ebe8b39a7dc3ab35596285726e1d7e1e1cabc04194bd3c`
and 10,297 bytes. It proves conditional statements for an abstract visible
arithmetic seam, a bounded saturating successor, and common-clear early exits.

It does not claim to derive IEEE-754 behavior. Accepted-plan evidence is an
explicit premise; the Rust side must discharge representability and visible-
rail checks. Endpoint reversal, a reverse-closed active prefix, scheduler-wide
competing writers, allocation failure, unused capacity, feature-gated/binary
determinism, settle/gradient science, and integration remain outside the proved
surface. The generated registry describes these nodes conditionally and does
not promote them into mind or learning credit.

## Immutable v3.2 cohort reconstruction

The literal cohort root
`/tmp/foundation-pair-adapter-v3-2-evidence-official.976becd` resolves to its
canonical `/private/tmp/...` alias. It currently contains exactly 35 regular
files, no symlinks, and the expected `raw`, `runs`, and `final/inventory`
layout.

The evidence manifest is:

- SHA-256
  `7466b99635371193d381b562ad6b97965bfe1b3d7e6d6128b8398438613f73a6`;
- 10,292 bytes;
- 34 file records, deliberately excluding itself.

Every one of those 34 path/SHA/byte records matches the retained file. Adding
the manifest record and re-encoding the declared cohort independently yields
cohort digest
`b251bf6a8dde2a7f3b6d1db4afcbbffb4653124ac1bb8f6109a04a3ced412737`.
Hashing the complete sorted 35-file snapshot independently yields
`6388475e8af34128767d4e2fcfe48da79a512e130c8c9c48323b7c288eff4d1b`,
the exact digest recorded for both the official before and after snapshots.

All nine status records have exit code zero and exact stream hashes:

- projected-pair filter: 8/8 in debug and 8/8 in release;
- early-exit filter: 1/1 in debug and 1/1 in release;
- counter-boundary filter: 1/1 in debug and 1/1 in release;
- strict list run: 438 grammar-clean test names;
- full no-default library run 1: 438 passed, 0 failed;
- full no-default library run 2: 438 passed, 0 failed.

The list inventory, both independently extracted full-run inventories, and the
canonical inventory are byte-identical: 438 lines, 438 unique names, SHA-256
`f5a60ec4a5c0f2f9aa61a994f9b1f3566534bb22609ec24f66997febbfbfd621`,
22,689 bytes. The two full-run stdout byte hashes differ because their elapsed
times differ; their named green outcomes and canonical inventories do not.

The v3.2 manifest binds the base, patch, runner, toolchain, run statuses, logs,
and inventories. It intentionally does not bind the failed v3.2 checker source,
its failed execution logs, or its Foundation source seal. I confirmed that
separation rather than allowing the v3.2 manifest to impersonate a checker
receipt.

## v3.2 failure and v3.3 repair

The v3.2 checker itself did **not** pass. Its official stdout is empty, SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
Its 1,857-byte stderr has SHA-256
`42782f17b44ec613fe9c3367e8e1459992f94e29b06b3f5c2f81b71df6be939a`
and records Python 3.9 rejecting `Path.write_text(..., newline=...)` during the
first cloned mutant. Its older `mkdtemp` mutant helper also lacked structured
cleanup. No PASS is attributed to that checker.

The v3.3 source seal repairs the write boundary by routing all physical writes
through one exact `Path.write_bytes` site and using `TemporaryDirectory` for
mutant clones. Its AST audit identifies six logical write sites and rejects
direct `Path.write_text`. Final no-cohort controls passed under both host
CPython 3.9.6 and bundled CPython 3.12.13 with empty stderr.

The official interpreter boundary is exact, not merely a version string:

- CPython 3.9.6 executable:
  `6b24be8ba00c4abc8b3e7e2620bd710e2cf7a4312d00c147f8f05fbb6f3d297a`,
  102,352 bytes;
- Python framework:
  `f74249b0751a9b831c9109d8ebc1a7a80b002e485dcf31216e4e4bdf346a54f8`,
  5,831,984 bytes;
- stdlib `pathlib.py`:
  `6b33d2d55c09aa9c607a528003ed8fe154894afaa977ec554e0a858240412b72`,
  53,285 bytes.

The final v3.3 artifact identities are:

- checker:
  `80e8e1be300b9494275918716b1cd003ab48fce3a5ad18b78024ee14e7b68876`,
  99,205 bytes;
- invocation:
  `5f561a449390ab53a359580d1ff57ed989b43c958763a97994f576264bb626da`,
  8,664 bytes;
- write controls:
  `69393d82d422f4e6f9a80edacd696b6d1371b64acac53b96cc3f84839091f144`,
  8,846 bytes;
- validation:
  `3206e2fbf23387e1351f177f42faff7ab86ede935693eed63ff89901ffa3a691`,
  11,637 bytes;
- execution manifest:
  `32cf5b2c664112433ae0becf7f571f648da1bcab7b57ae4c3a03e03321fba3ac`,
  4,295 bytes;
- official stdout:
  `fb2265c0dfcc13eafa6b5784d109bb9701a59cd520b1c6aa3334c0b2af0e83f1`,
  20,093 bytes;
- official stderr: empty SHA-256
  `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

The committed stdout is byte-identical to the external redirected stdout and
contains one JSON certificate followed by the exact PASS token. The external
and committed stderr are both empty. The execution manifest has 15 exact file
records and deliberately excludes itself; all records match the current
package.

Exactly one official v3.3 checker execution is recorded and zero v3.3/heavy
runner executions are recorded. The checker consumes the inherited cohort
read-only, takes full before/after snapshots, and confines all twenty evidence-
boundary mutations to fresh temporary clones. All 20/20 mutants are killed by
their expected error classes, and the official cohort is byte-identical before
and after.

Two dormant v3.2-era helper definitions remain in the v3.3 source with stale
names. Static call-site inspection shows that neither is reachable from
`main`, control mode, or official full mode; the sealed execution path never
evaluates those names. This is removable code debris, not a failure of the
reviewed execution boundary and not a closure-bearing punch.

## Artifact receipts and duplicate disclosure

Receipt commit `249efded...` adds exactly eight artifact events. I independently
recomputed every event content hash and matched every payload path, SHA, byte
count, claim, candidate commit, and command to the current artifact and the
blob at evidence commit `781144e...`.

The seven unique packet-bound receipts are:

1. `20260718T180746Z-FND-LEAN-MIND-BRIDGES-artifact-31da0c621d80`
2. `20260718T180947Z-FND-LEAN-MIND-BRIDGES-artifact-e9db867eb322`
3. `20260718T181050Z-FND-LEAN-MIND-BRIDGES-artifact-3ec964491f05`
4. `20260718T181149Z-FND-LEAN-MIND-BRIDGES-artifact-69dfd8763edb`
5. `20260718T181248Z-FND-LEAN-MIND-BRIDGES-artifact-1d41d4a2aa2d`
6. `20260718T181337Z-FND-LEAN-MIND-BRIDGES-artifact-d24a499f2978`
7. `20260718T181438Z-FND-LEAN-MIND-BRIDGES-artifact-7b331f7fed3d`

The extra event
`20260718T180835Z-FND-LEAN-MIND-BRIDGES-artifact-78703ca18dc9` is a duplicate
checker receipt. Its payload is byte-for-byte semantically equal to the first
checker receipt payload; it names the same artifact, candidate commit, command,
SHA, and byte count. It has zero packet artifact bindings and appears only in
disclosure prose.

Verdict effect: **none**. The duplicate is preserved as append-only history,
is not counted as an eighth evidentiary artifact, creates no conflicting
identity, and is not bound into this referee event. Suppressing its existence
would be misleading; double-counting it would also be misleading.

## Production quarantine

The production-integration worktree remains a negative control:

- path
  `/Users/parzival/workspace/oneirocom/project89/wt-runtime-pair-adapter-integration`;
- branch `codex/runtime-pair-adapter-integration`;
- HEAD `8fead7f0ab1a9170225e3b14f7ad38b9bba31f72`;
- tree `dbb0c371259e40b00e7e48ab98c400bc6f7f0294`;
- dirty exactly `src/fields.rs` and `src/parallel.rs` under the runtime crate;
- binary diff SHA-256
  `840ece853baefee75e16f0c084604f3be9a5b5e83003a39dd3e7156f5de23b22`.

Static inspection confirms that dirty diff is the older v1 candidate: it lacks
the visible reconstructed-total guard and uses unchecked counter increments.
The v2 repair has not been applied there. This PASS therefore cannot be cited
as production integration or as approval to merge those quarantined bytes.

## Residual boundaries and nonfatal disclosures

- The raw 35-file v3.2 cohort is retained under `/tmp`, not stored wholesale in
  Git. Its current bytes are completely sealed by the manifest, v3.3 before/
  after snapshots, committed stdout, validation, execution manifest, and
  receipts. Future absence of those external bytes would reduce replay
  availability; it does not alter the exact bytes reviewed today.
- The v3.2 checker failure is part of the evidence and must never be restated as
  a v3.2 checker PASS. The PASS belongs to the sealed v3.3 checker-only recovery.
- The v3.2 manifest proves the runner cohort, not its checker identity. V3.3
  supplies the missing source-seal, failed-log, interpreter, write-site, clone-
  confinement, and execution-accounting bindings externally.
- The Lean proof is abstract visible arithmetic over active edges. It does not
  certify IEEE-754 evaluation, allocation totality, unused capacity bytes,
  scheduler-wide writer exclusivity, production application, or science.
- The no-default library entropy audit does not cover feature-gated/native
  binaries. Those surfaces remain outside this packet.

None of these disclosed boundaries is a mandatory punch hidden behind the
PASS. Each is already an explicit limit of the candidate and the packet.

## Final disposition

**PASS** the v3.3 checker-only software evidence for the projected-pair adapter
candidate, binding exactly the seven unique receipts listed above.

Keep `FND-LEAN-MIND-BRIDGES` at `proposed`. This review removes only the fresh-
referee blocker on the evidence amendment. Any builder promotion, built-rig
review, production application, integration, transition, artifact rotation,
BODY/LEARNING credit, settle experiment, or broader mind claim requires a
separate authorized packet step and fresh evidence appropriate to that step.
