# State materialization repair: all unchanged tests pass

2026-09-10. **Repaired source compiles and diagnostics pass. Fresh owned-axiom
audit remains pending; controller slice and whole SH06 are not finally closed.**
This supersedes the runtime-timeout status in CONTINUATION_RESULT.md, preserving
all original contracts, amendments, failures, snapshots and timing evidence.

## Located slowdown and minimal repair

Call006 ran the unchanged diagnostic with reporting/PTY visibility and two host
stack samples. Import reported 46.8 seconds; 22 checks passed by about 60 seconds,
including the accepted full update. The run then remained in the interval
containing the eight-write series and its checks until the bounded 120-second
probe ended. The 75-second sample shows main in runtime interpreter calls,
whereas the 45-second sample shows import work. This localizes the slow interval,
not every lower-level cost. Raw profile hash:
bd7e9728952273574fce324f0baf2362012e436b8ead02d51852c8ab5903d5c2.

The repair materializes the two current integer coordinates into a pair between
series ticks, then expands that pair back into the same State. A safe noinline
boundary preserves explicit evaluation of the pair. New theorem
expand_materialize proves exact identity for every State. Existing theorem types,
sampler, training batches, tick/permission semantics, diagnostics and expected
values are unchanged. No inherited Foundation source was edited.

This prevents the series from carrying the previous function-valued computation
directly into its next state. The observed timing supports it as addressing this
case; do not report a general performance ratio, bounded heap or latency guarantee.

## Exact producing evidence

- Reviewed/result candidate: 1b59a870c454af9785782d8ae548ec2225be1364.
- Source SHA256: 6249a05570c3564bb97a29cb89ed4022a7b16361931fcd4087dddb8acaba9085.
- Olean SHA256: fe635985ffee242f34cd374df2b218cc0b9b10ecdb8254b106037aeb3ec12bdc.
- Diagnostic SHA256, unchanged: e0f15229fa02ece1d3330a23b12c3b52de1950ef2b4a60d3e010315cbec22aca.
- Call007: successful compilation, 31 named theorem declarations, 49.34 seconds.
- Call008: all 30 diagnostic checks pass, 53.14 seconds, exit zero.
- Call008 raw SHA256: 38832c536634a5f7294d6ebd3533981178d63fc3e6253c0620b7a91015a9920e.
- Independent patch and result reviews are preserved in PERFORMANCE_PATCH_REVIEW.md
  and PERFORMANCE_RESULT_REVIEW.md. No additional edits/tests were requested.

Eight of sixteen original call slots are consumed. The unchanged original
elapsed deadline is 2026-09-10 19:15:17 UTC. No ninth call was launched: the time
left after diagnostics was shorter than the preceding owned audit's measured
164.67 seconds. The earlier audit MUST NOT be presented as certifying the new
definitions. No timeout or call-count reset has been concealed.

## Remaining gate and authorization request

Request one final owned-axiom-audit window, at most five minutes from actual
launch, as explicit same-attempt call009 authorization after the original
elapsed window. Preserve the original begin.json, consumed calls, source and
compiled identities, diagnostics and failures. This is a proposed narrowly
bounded budget amendment, not permission or an automatic retry. No source or
test change is requested. Only an actual successful audit and final evidence
review can complete the source slice. No main merge or scientific promotion is
authorized by that audit alone.

All earlier scope limits remain, including cell-0 revision rather than complete
acquisition, conditional measurement validity, public constructors, trusted
inherited caches and no raw parser, OS/byte persistence, physical hardware,
transformer integration, memory-control experiment or general-intelligence claim.
