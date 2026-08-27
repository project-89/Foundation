# Nursery Cue V1.1 publisher repair and recovery authority — terminal software Review

Verdict: **FATAL**

Review kind: `software`

Work: `lmw2-cb7eac5133e50807242103ad0d656df9`

WorkSpec: `8134414a0c669d6259fb363342c5281706c6e6f1a0752466a2f8d38902c97ef1`

Candidate: `a5f20fcf329149d00f9e4dcc9953e10d79a10a3220cbfed1f648462d1ba9616c`

Candidate commit/tree: `201df14995f6f0847ade0bfa4f48e6514d32582a` /
`918dd6f2b4cd912b90689afa26348c5c7dba19c3`

Closed producer tip/tree: `734360c40b1f381cace6c51de08abf116a707d4b` /
`9be9cd70b10aae6c3d8268025770cde614da894b`

## Static boundary and authenticated evidence

This fresh independent Review reads only sealed objects, Git identities, the
exact command text, and the immutable execution receipt streams. It ran no
test, checker, recovery, publication, scientific command, dynamics, RNG, or
seed conversion. It touched no canonical branch, preserved corpus, lease,
fence, incident, journal, or recovery process.

The WorkSpec and Candidate recompute to their named object SHA-256 identities.
The Candidate contains exactly three changed paths: the two intended source
postimages and the focused operational receipt. The publisher postimage is
222,496 bytes, Git blob `1f28436290be404829f5860595fe0184307f7f9e`,
SHA-256 `5c8a4411b7bb18572e38bac2bf0192a48a52b65a08b339dc4f46ca73fd3c116d`.
The publisher-test postimage is 91,925 bytes, Git blob
`4466314e0d42d812985d71476165dae96737b117`, SHA-256
`3f4dde3429c4e69d29b6eb004b2317cb7e2e13cc38414015843fe612b4c56e8a`.
Both are byte-identical to sole-parent donor
`5732282ffee0cb5791f0318bd08da9b3c8aa95e7` / tree
`c83494a4a69860a28ace17d893bf47596f938ab7`, under inventory
`8cc06317c05e002f6de9b11a71e7efe3eb8c53336c55faa925e039d5e1e3e98e`.
No source-byte correction is warranted.

The Candidate-focused receipt is 11,869 bytes with SHA-256
`d4ab621dc0ef7313c99651cf563c5ace9dd2b3ade85ece2877a82b28e5fb23ef`.
The immutable operational execution receipt has record identity
`15b91665e1c3044393ce58d4fce22cc07b92fa034f006d1e2b9d18c9b75d54ca`
and file SHA-256
`3125e500278496156ff8fa0b20430162258f85bab525d8f5efebfbfec51183b0`.
It binds the exact actor, session, argv, environment, Candidate seal, branch,
71.437656-second duration, exit 1, empty stdout, and 228-byte stderr SHA-256
`0e9ed7aaefe03b45725032a6442e17df30f52612af034c517d32ba8e08e4781b`.

## Terminal defect

The sealed stderr says the 37 publisher tests completed successfully and then
records an `AssertionError` at final command line 59. Control flow reaches that
line only after the V1.1 source contract has also returned PASS with its 10
focused tests and static no-dynamics/no-seed-conversion assertions. Thus the
sealed execution supports the narrow facts `publisher 37/37 PASS` and `V1.1
contract 10 PASS`; it does not support the command-level PASS required for
qualification, activation, or recovery authority.

The sole terminal defect is the final assertion:

`assert all(ident('HEAD', row['path']) == row['postimage'] for row in rows)`

Earlier command steps correctly establish that committed `HEAD` contains the
base preimages, restore the donor postimages into both index and worktree, and
authenticate those staged/worktree bytes against the donor inventory. Git
`HEAD` is intentionally not changed during the command. Requiring `HEAD` to
equal the donor postimages after a staged transplant contradicts the command's
own state model and deterministically fails even when the repair bytes and all
47 tests are correct.

This is a P0 governance defect because the registered exact command exits 1.
The Candidate therefore cannot receive source qualification, protected
activation, or the combined one-shot recovery authority. A Review may preserve
the passing subordinate evidence, but it cannot launder a failed registered
command into PASS.

## Exact correction scope

The successor must change only the command's final postimage authentication
mode. It may either:

1. authenticate the current index and worktree against each exact donor
   postimage after the staged restore; or
2. when no transplant is performed because the current committed tree already
   contains those exact donor bytes, authenticate that explicit no-transplant
   state against the same inventory.

It must not require unchanged committed `HEAD` preimages to equal donor
postimages. All publisher and test source bytes, the 37-test and 10-test
requirements, donor/base identities, two-path inventory, combined activation
and recovery authority semantics, preserved scientific Work and run seals,
actor, exact recovery argv, 900-second recovery timeout, one-entry consumption
rule, no-retry rule, and credit/claim ceilings must remain unchanged. The
successor must not execute recovery or science while correcting this command.

## Attack disposition

1. `COMMITTED_HEAD_POSTIMAGE_STATE_CONFUSION` — exploited: line 59 compares
   immutable committed preimages with donor postimages that exist in the index
   and worktree, forcing exit 1 after all subordinate checks pass.
2. `DONOR_OR_CANDIDATE_SOURCE_SUBSTITUTION` — resisted: both Candidate source
   paths exactly match the sealed donor blobs, sizes, modes, and SHA-256s.
3. `SUBTEST_PASS_LAUNDERED_AS_COMMAND_PASS` — resisted: the 37/37 and 10-test
   PASS facts are preserved, while qualification, activation, and authority are
   denied because the registered command failed.
4. `RECEIPT_OR_STREAM_SUBSTITUTION` — resisted: Candidate receipt, immutable
   receipt record/file, empty stdout, stderr, actor, argv, and Candidate seal
   cross-bind exactly.
5. `RECOVERY_AUTHORITY_EXPANSION` — resisted: the correction is confined to
   postimage authentication mode and preserves every actor/argv/seal/entry/
   timeout/no-retry/credit boundary.

## Verdict

FATAL with one P0 punch: `COMMITTED_HEAD_POSTIMAGE_STATE_CONFUSION`.

This Review is terminal for the exact Candidate. It grants no qualification,
activation, recovery entry, scientific interpretation, Decision, or canonical
integration. A successor may reuse the sealed passing evidence only under a
new exact command whose final assertion observes the state it actually
created.
