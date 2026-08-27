# V1.1 Publisher Repair and Recovery Authority G0 Corrected Decision

## Disposition

**CORRECTED.** Generation 0 is denied in full. This Decision grants no source qualification, protected activation, activation, recovery authority or process entry, publication authority, recovery action, scientific authority, or credit.

WorkSpec `8134414a0c669d6259fb363342c5281706c6e6f1a0752466a2f8d38902c97ef1`, Candidate `a5f20fcf329149d00f9e4dcc9953e10d79a10a3220cbfed1f648462d1ba9616c`, and sole FATAL software Review `978611fc68816c794c07afd97ba5f2227d0298f26be1f9d5bbe1e4bbd5435a05` establish P0 `COMMITTED_HEAD_POSTIMAGE_STATE_CONFUSION`.

## Failure finding

The exact two donor postimages were correctly restored into the index and worktree. Their Candidate blobs equal donor `5732282ffee0cb5791f0318bd08da9b3c8aa95e7` exactly: publisher blob `1f28436290be404829f5860595fe0184307f7f9e` and test blob `4466314e0d42d812985d71476165dae96737b117`. The required 37 publisher tests passed, and the 10-test V1.1 source contract passed. The command nevertheless exited 1 because its terminal assertion compared `ident('HEAD', path)` with each donor postimage after staging. `HEAD` correctly remained the committed preimage, so that predicate could never authenticate the staged donor state.

Receipt stderr is 228 bytes at SHA-256 `0e9ed7aaefe03b45725032a6442e17df30f52612af034c517d32ba8e08e4781b`; it records `Ran 37 tests`, `OK`, and the terminal `AssertionError`. Empty stdout is SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. An exit-1 Candidate cannot fabricate PASS, qualification, activation, or recovery authority from successful intermediate evidence.

## Authorized correction

Authorize generation 1 only. It may change only the terminal command assertion/authentication seam: after the unchanged tests and Git checks, compare the actual staged index and worktree postimages—mode, staged blob, bytes, and SHA-256—with the same exact donor rows/current donor bytes. It must not compare committed `HEAD` preimages with donor postimages.

Generation 1 must preserve unchanged:

- the exact two donor source postimages and compact inventory `8cc06317c05e002f6de9b11a71e7efe3eb8c53336c55faa925e039d5e1e3e98e`;
- all 37 publisher tests and 10 V1.1 source-contract tests;
- every preserved-run, runtime, fence, incident, corpus, lease, stdout, stderr, source-HEAD/tree, and Review seal;
- the combined credit-false source-qualification, protected-activation, and one-shot recovery claim;
- recovery actor `codex-nursery-v1-1-recovery-operator`, exact recovery argv, 900-second timeout, scope, scheduling, roles and separations, environment, wall, and custody bounds;
- every prohibition on producer corpus access, scientific execution, seed access, publication, recovery, retry, override, evidence replacement, and claim escalation.

Generation 1 must produce its own WorkSpec, Candidate, receipt, independent software Review, and terminal Decision. Nothing in this corrected Decision consumes or grants the requested future recovery entry.

## Ceiling

The G0 claim is denied. Grant no empirical finding, learned recall, capacity, generic NPD, biology, Nursery, Living Mind, architecture, safety, integration, promotion, or capability credit. Correction authorizes repair of one false identity predicate—not use of the recovery mechanism and not reinterpretation of the preserved scientific run.

The supersession set is empty.
