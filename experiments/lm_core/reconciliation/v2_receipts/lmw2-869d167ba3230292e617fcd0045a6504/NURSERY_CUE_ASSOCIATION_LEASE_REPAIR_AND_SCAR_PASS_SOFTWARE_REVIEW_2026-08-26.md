# Nursery cue-association lease-repair and failed-publication scar — independent software Review

Verdict: **PASS**, within the WorkSpec's rung-0, credit-false engineering
ceiling. This is a static Review of Candidate
`796e97cb121230544bc1ab1f5a800b83b1edb8a55f0ad7abb2d15f4911741480`
for Work `lmw2-869d167ba3230292e617fcd0045a6504` / WorkSpec
`2e01e7788b9b64bc64c12b326d99955e3da23b2d4e588ec5997e1d39f06fc3b9`.
No command, checker, test, runner, publisher, recovery path, seed conversion,
scientific execution, or result computation was invoked by this Review.

## Exact Candidate and donor boundary

The Candidate object recomputes to its named digest. Its sealed source commit
is `a1f8476a33908a805eb3cd577a8054aa5a653d93`, tree
`157b5a718bd54791097c32f9bffc3f54bdf20316`, with direct parent
`049971a20fa38748fd7a2f3f9bc8867f063d3cc7`. Relative to that clean parent,
the commit changes only the four reviewed donor paths plus the focused
operational receipt. The four source/scar postimages exactly equal donor
`e4987bf0bdf5c77848c0cabf56d6792ad9c031d1`, tree
`fea612facec52be3fef672a1e2cf46a6ef0d6acf`, atop frozen authority
`ab94d3bf6a1990fdc86fec213768c0c554822091`, tree
`1ac4413477444fddf3a12e128bde5b00a18b66ab`. The independently reconstructed
compact preimage/postimage inventory is
`79b199bb5fc1c3bba677c57aef645ad67ebd8486b1ef0bc1625ea8e57cbe1081`.

The four exact postimages are:

- added failed-run custody scar: `06130128774e3de4e8bb8a5c9f996cc232353f3442425690f33e056eda97a963`;
- repaired `runner.py`: `d2b118dd3ee1e734df8bdcd85a60a6499981378ea51cde6286edc8a019b35bd5`;
- strengthened source contract: `273dede2032921cf6abfa6ed15fa78a4d2a0ba59d201d11fe43c2c179c0b7f01`;
- focused custody tests: `5743bb232d5a2f0258e2eb452e8a2d2c832b3250e9f7d584e0b4a0a3acbf17a3`.

The fifth and only non-donor Candidate change is the focused operational
receipt, SHA-256
`203fd831f38a4efb08ca0f74536b9ca51cff8e41dc8816add17f3e924a1ab9da`.
It binds exit zero after 123.946201 seconds, empty stderr
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`,
and complete 832-byte stdout
`1b451429424b60617306480e1f80576d283a553c3d84c2d846ee78f52283bb14`.
The sealed stdout reports 14 focused synthetic/mocked source tests and six
direct route tests passing, synthetic seed `990307` only, with scientific seed
instantiation, scientific execution, recovery, post-hoc claim, seed reuse, and
credit all false. These are receipt facts; this Review did not rerun them.

## Lease repair and ordering audit

The repaired governed path first validates the exact output and claim paths,
then obtains the single packet-assigned `foundation-ci` scientific activity.
It next checks the exact CPython and NumPy versions, loads the frozen
preregistration, and validates protocol identity, scientific seed text custody,
and synthetic-seed identity. It also requires the governed output to be absent.
Only then does it call `write_governed_claim`; only after that call returns does
it invoke `scientific_seed_values(executor_custody=True)`; only later does it
enter `build_result`. The source order is therefore custody, preregistration
load and guards, claim, seed conversion, dynamics.

`write_governed_claim` derives Work and WorkSpec identities from the selected
activity, validates both identities and the preregistration digest, refuses an
existing file or symlink, and writes through `O_CREAT | O_EXCL` with read-only
mode. It immediately re-inspects the artifact as a regular, singly linked,
non-writable file. Its value is exactly the publisher's eight-field schema:
credit false, experiment, output directory, preregistration digest, protocol,
schema, Work, and WorkSpec. Static comparison against the publisher adapter
shows exact key and value correspondence.

The synthetic branch rejects any lease-claim argument and never calls the
claim writer. A governed custody refusal occurs before claim creation. The
Candidate's focused tests additionally mock the seed gate and assert that the
sealed claim already exists while `build_result` has not been called; they also
cover exclusivity and side-effect-free readiness/synthetic refusal. The source
contract's AST guard binds the same unique order. Again, this Review inspected
those controls and their sealed PASS receipt; it did not execute them.

## Failed-publication scar audit

The preserved failed run is
`20260826T222007Z-cc341031-run-nursery-cue-associat-c87d7b3b`, under scientific
Work `lmw2-6873a115814c6658c318b59dcc341031`. Independent read-only hashing
reproduced these identities:

- runtime receipt file `842dee53c2235a1ef323d55b1523622dc6d95a60513dfd9a37323935d205ddd5`;
- publication incident `72a8ec60110e92e43fd5a18b51917f7649552991405a286e8216798f0552ac28`;
- publication fence `caf2aefc534b3501e93dab1a3ea38f756b477c8b65c57df4c64831ea72f5ebe4`;
- committed handoff blob `34fd0dc270612338e9fea528009b5abc76b8182a95482353ccf9c28744cebf33`;
- result, journal, output manifest, and completion files respectively
  `66037d807bd7e91427638307cb3addd6e22248483b755f13930cb82006a453bb`,
  `b0be0346d1dbca37169307b04f0fe98164ed4254a32d1028e995790bbd31f3f5`,
  `de9820f6104e5e7807e1b1669944c3ce1899adad1def67fec0d10f95e57fff23`,
  and `97ba061dd27e4b8befe58e0359c468d53c69da04b557db718faca78e4a2942e2`.

The preserved worktree still has only the result directory untracked; the
execution claim is absent. The publication journal contains only its
credit-false fence. Thus the documented defect is exact: the original runner
did not create the lease, and publication stopped at the first claim artifact
with `artifact parent is unavailable`. A post-hoc lease would falsely attest
pre-seed custody. The scar correctly forbids that write, recovery, RunReceipt,
evidence commit, reuse of the spent seed cohort, retry of this Work, and
scientific credit.

## Claim ceiling and terminal judgment

The WorkSpec deliberately combines source qualification with protected
activation so governance does not require a second receipt-only activation
Work. PASS here does not activate anything. One later independent COMPLETE
Decision may qualify and activate only these exact four donor postimages.
Nothing authorizes other source, the focused receipt, the preserved corpus, or
any result bytes as operational source.

The scar may carry forward only a provisional mechanism diagnosis: stable
memory wells and explicit target-specific transport worked in the preserved
corpus, while the tested learned association did not learn cue-to-basin entry.
It is not a governed scientific finding or learned recall. A fresh successor
requires a new Work and fresh seeds after this repair is activated.

No P0--P3 punch remains inside this narrow ceiling. The exact four-byte-set
repair is fit for a distinct Decision to grant source qualification and
protected activation, and nothing more.
