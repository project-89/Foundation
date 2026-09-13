# RR01 cache and cooperative-process repair — 2026-09-13

Status: source preparation only. No engineering qualification or additional
formal attempt has run. This folder is explicitly unverified until its separate
registered command, independent SOFTWARE review, and distinct Decision complete.
Architecture assignment: unassigned; LMHYP-0043 instrument/verification only,
maximum rung 0, no hypothesis-state or scientific credit.

## Authority and immutable history

After the coordinator asked, “May I repair the dependency cache and cleanup
handling, then take one further memory-bounded verification pass?”, the user
answered “Yes please.” This authorizes this substantive local runtime repair,
engineering qualification and then one additional formal pass. It does not
reopen either failed Work or authorize any old experiment rerun/rescore.

Preserve all three previous formal attempts and both BLOCKED Works:

- `lmw2-5548f4d9331feeddb5b125c76a47ad6d`, runs `32f3c37d` and `471a5459`,
  terminal Decision `ee8a2f2a71399de22cfb7a68e93645a8e2236afb00ace7552c41f297620ca65e`.
- `lmw2-d471bd55eb201641491f8d6daaaa21a8`, run `1afedae8`, terminal Decision
  `e21c9b491463da403a48141445c2c64e2b64849a75d3ee22930b5aaedc60df4c`.
  Its dependency-build sample was 6,466,338,816 bytes, above the 6 GiB ceiling;
  the old helper then raised EPERM on a group-presence probe. No owned theorem
  compilation was reached. Later absence is not a contemporaneous cleanup proof.

The accepted RR01 engineering dependency remains Work
`lmw2-a00b760f290702cf0fc1a46b2ae14d21`, Spec
`5893307ac2efa76872acc9025cad87af03011321a2d2531dab4e3bb5164d02b5`, Decision
`3df4a66fc7c4ad36f8e910bd56de904446be81972bb12d519216c14fd064a9d7`.
The three failed attempts are contrary history, not COMPLETE dependencies.

No edits to old sources, benchmark outputs, model artifacts, or authority
helpers. In particular retain `reliable_readout_v1/Reliability.lean` SHA256
`e759a241ca2cdcee9d1a7037558902e11d402636a6667f120aaa2927efe3bf2a`, old
`formal_check.py` SHA256
`8fa4e658fb43f423e5536c0778329e196a18ff000edf80d3b0de2ca7553ecae4`, and
`sh06_translation/process_control.py` SHA256
`1e9ead86bc1ee86bee6e7079b6ac5fc34d70ca7d3722517e698f3b135b8bbd88`.
The new driver imports only the old source/axiom auditors, not its execution
path. All 21 owned declarations, all theorem premises and definition bodies,
imports, options and constants remain byte-identical. No proof-body edits.

## Closed repair

`cache_manifest.json` identifies one complete g0 donor cohort: the preserved
`20260913T043723Z-6a47ad6d-check-rr01-conditional-r-32f3c37d` run worktree.
Capture on 2026-09-13 authenticates its current bytes retrospectively; those
ordinary mutable cache files were **not originally sealed compiler outputs**.
The historical receipt/log records a successful inherited dependency build,
followed by RR01 proof errors. It is not a successful RR01 proof receipt.

The supplement is exactly 77 files, 15,877,223 logical bytes, for 11 missing
Foundation modules. Bind SHA256/size/path for every artifact, every module's
source, all three actual root build controls (`lakefile.toml`, not the old
manifest's mistaken `lakefile.lean` spelling), the complete Foundation Git tree,
the Mathlib marker, and original receipt/stdout. `lake-manifest.json` binds all
package revisions and `lean-toolchain` binds the Lean version; the native formal
broker separately checks the installed Elan environment, actual package
checkouts and Mathlib cache before/after COW preparation. The manifest additionally
pins the current actual Lean and Lake executables and all five bundled dynamic
libraries they use (seven files, 180,386,304 bytes). These are also retrospective
current-byte identities, not originally sealed donor toolchain evidence. Invoke
the absolute pinned executables; no PATH-based toolchain selection. Reject
Lean/Lake/loader environment overrides. Operating-system libraries and installed
standard-library artifacts remain part of the trusted toolchain/platform, not
a hermetic fresh reconstruction claim.

Each module contributes `.olean`, `.olean.hash`, `.ilean`, `.ilean.hash`,
`.trace`, `.c`, and `.c.hash`. Omit `.setup.json`: it contains absolute donor
import paths and is not a trace output. This selected inventory does not claim
that unrelated donor files are absent. The selected input/output inventory is
closed: duplicates, extras, omissions, path traversal, linked/nonregular paths,
mutations, multiply-linked regular files and target conflicts are rejected before
restoration. Clone only
missing files into the distinct broker-created run-local COW cache, validate
before/after, and never overwrite conflicts. There is no physical-copy fallback,
network acquisition, canonical-cache mutation or automatic metadata patch.

Synthetic wrapper tests also cover the production root, donor, Foundation tree,
dirty source, module/build-control/marker/receipt and executable identity gates.

The old g0/g1 EAK `.olean` files differ at 12 bytes despite equal sizes, matching
source, `.ilean` and dependency hashes. Both exact SHA256s and zero-based byte
offsets remain in the manifest. The cause is unknown; no bitwise equivalence is
claimed and no mixing of cohorts is allowed.

Historical trace paths may not relocate. The formal driver must run exactly:

```
<pinned-toolchain>/bin/lake --rehash --no-build --no-cache build Foundation.Rung0_Substrate.ExecutableAssociationKernel
```

Failure is terminal for the new formal pass, before RR01; do not rebuild,
modify metadata, choose another donor, or retry. Success is a trusted-cache
precondition, not a fresh reconstruction of all inherited proofs.

The new RR01-local supervisor owns only a `Popen(start_new_session=True)` group.
It requires a reaped leader and two complete, validated `/bin/ps` censuses,
separated by at least 0.1 seconds, with no captured-group members, including
zombies. Validation rejects empty/duplicate/malformed inventories, missing
checker identity, failed ps, ps stderr, and accepted ps output over 8 MiB.
The fixed trusted ps command has a two-second timeout; its stdout is captured
before the acceptance-size check, not a streaming kernel allocation bound.
Check UID ownership before signaling. SIGTERM has a one-second grace then
SIGKILL, within a ten-second cleanup allowance. Actual signal EPERM is fatal;
ESRCH still requires subsequent empty censuses. Never call `killpg(pgid, 0)`.
This is observed cooperative-process quiescence, not hostile-process isolation,
an atomic process-table snapshot, or protection against escaping descendants.
Original failures and cleanup failures are separately retained.

## Two bounded registrations, no review mill

1. Engineering: `engineering_manifest.json`, experiment_light. Freeze this
   entire source inventory on clean main; run `test_runtime.main()` once through
   `researchctl`, with a 180-second outer timeout, 16 MiB per stream and 20 GiB
   free-disk floor. Unit tests use synthetic cache bytes and real tiny COW
   clones only. Six real child tests cover normal input/output, nonzero exit,
   timeout, ignored SIGTERM, output cap, and surviving grandchild after leader
   exit. Mocked denial/malformed-census tests must not be presented as actual
   host permission failures. No actual donor restore, Lake, Lean, sampler,
   transformer or benchmark. One independent SOFTWARE attack and one distinct
   Decision; at most one explicitly adjudicated engineering correction/recheck.
   No automatic retries, separate receipt-only activation Work or full CI.
2. Only after accepted engineering, register a new formal Work depending on that
   Decision and the accepted RR01 engineering Decision above. Exact same source
   and cache-manifest hashes. Resource class formalization, one Lake user, native
   canonical verification/COW/clone verification. One top-level new
   `formal_check.main()`: authenticate/restore supplement, exact no-build EAK
   preflight, then one complete owned Lean stdin audit with `--memory=4096`
   and `--threads=1`. One shared 1,800-second checker budget, a 1,830-second
   broker ceiling allowing bounded final cleanup/diagnostics; 20 GiB disk floor,
   sampled checker-plus-group RSS <= 6 GiB, aggregate 16 MiB per stream.
   Sampling about every 0.25 seconds is not an instantaneous OS peak limit.
   Require exit zero and all 21 unique owned axiom results, only `propext`,
   `Classical.choice`, `Quot.sound`. No recovery axioms or partial-audit success.
   One independent SOFTWARE review and distinct terminal Decision. **Exactly
   one formal attempt, zero correction/recheck/compiler probes/retries.**

Snapshot or metadata checks are not fresh empirical runs. Source AST parsing
and read-only fingerprinting during preparation are not qualification. At
preparation time disk was about 12 GiB free. No execution is permitted below
20 GiB; additional deletion needs the user's separate cleanup authorization.

## Claim ceiling even if both stages pass

The formal statement is the unchanged conditional bias/readout/error/gate/
noninterference/eight-event bound. Independent centered subGaussian errors,
truth-aligned mean margin and actual per-event probability bounds remain
premises. Deterministic SHAKE seeds and saved finite margins do not establish
them for all reachable/adaptive histories. No adaptive first-failure theorem,
Python/OS/device proof, registry promotion, architecture assignment, hypothesis
credit, rung closure, universal/infinite learning, real-time or oscillator
advantage follows. Preserve the treatment's tie with strong lookup/recurrent
controls and the old transformer relay-only negative. No old RR01/SH06 rerun,
rescore, new seed/threshold/control/model selection, or RR02 scientific launch.
RR02 needs its own later preregistered compositional transformer study.
