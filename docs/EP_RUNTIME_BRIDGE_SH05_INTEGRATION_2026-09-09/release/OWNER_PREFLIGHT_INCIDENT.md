# Preserved SH05 pre-fuse cache-copy refusal

Owner incident record, not controller attestation or an authenticated raw
controller transcript. No release result is claimed.

Candidate: 4f35598782a9d91ab7cc6c374d45631b6955b3a1.
Tree: 7105ada608453d52e244c92524c4d3f23ff4ff0e.
Expected main: f4e438ebc43559c512b3bdf192ec1d302c982838.
Review ID: sh05-continual-memory-integration-20260909-v1.
Exact readiness SHA256:
e7a7e9511a539ca711c28e3c9a95958756bc44d5b7397654c2fb87059c7719f7.

The first controller invocation returned exit 86 with observed output:

> REVIEW GATE ERROR: COW cache clone path/type/size census differs

This happened in clone_cache before preflight commands, fuse consumption,
or any certification suite. Review-status afterwards returned null fuse,
attestation and cutover. The retained positive worktree/cache is not deleted,
edited, repaired or reused as an accepted clone.

The unchanged controller's _tree_entries helper was invoked read-only for
diagnosis: source 156286 entries, copy 156285 entries; exactly one difference:

- config/.DS_Store: source regular file, 6148 bytes; absent in the copy.
- Source SHA256:
  998972dac3f110892312cfc3126930e2622a0acfe15bd25eac8ca9c91be6b36e.
- The file utility identifies Apple Desktop Services Store.
- Birth/mtime/ctime: 2026-09-09 02:31:08 -0700.
- Copy-root birth: 2026-09-09 02:31:05 -0700.
- Copy .lake/config birth: 2026-09-09 02:31:08 -0700.

These observations support metadata creation during copying; its creator
and the precise race are not established. This census compares names, types,
sizes and symlink targets, not all regular-file contents. The controller's
complete byte/inode checks were not reached and remain required.

Original diagnostic-only .active.json coordinates: acquired_at
2026-09-09T09:31:05.027244+00:00, controller PID 62144,
nonce 341d912ab7147cdf3c9115a36c028328432b9d9b5f5c7fe42a80b235c4700f7a.
That record's observed SHA256:
3bae52f5ab02f467c8ff48fc48061ab66f6436bc02b89619aa0679355e3fcb68.
The controller has exited; the record is diagnostic, not a live kernel lock.

Candidate and main are clean and unchanged. Source cache, proof sources,
controller, copy filters, thresholds and fuses have not been modified by the
owner. No deletion or retry has occurred at this checkpoint. Independent
FATAL-capable review of any bounded pre-fuse continuation is pending.
This new owner note is outside the positive worktree and source cache.
