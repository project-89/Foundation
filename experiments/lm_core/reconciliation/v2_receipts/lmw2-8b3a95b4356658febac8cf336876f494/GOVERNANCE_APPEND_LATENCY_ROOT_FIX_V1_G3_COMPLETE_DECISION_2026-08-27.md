# Governance append latency root fix v1 G3 — COMPLETE Decision

Date: 2026-08-27 (America/Vancouver)

Disposition: **COMPLETE**, strictly inside the generation-3 WorkSpec's rung-0,
credit-false engineering ceiling.

This ruling binds Work `lmw2-8b3a95b4356658febac8cf336876f494`, generation-3
WorkSpec `c3b194e7062a8adfa5efc4eb6e5a35032fd48ecf672def69f7da11a6a4876670`,
Candidate `4cfd00de4f137c7dcc276ee11c9f1f3978256ef678528a6df3a050404d7fec29`,
and the complete causally visible generation-3 Review set: sole independent
software `PASS` Review
`eac9f8bf5ba25b9540a4eee4611bae295e440852ae573e1a25c17c6206f3af79`.
The Review has no punches.

The decision maker is distinct from the author, producer, and reviewer in actor
and session. No checker, test, command rerun, global validator, scientific
runner, seed or result access, result publisher, recovery path, preserved-run
path, lease, journal, incident, or publication fence was invoked for this
Decision.

## Correction custody and causal chain

The three causal objects rehash to their named digests and bind the same
generation-3 WorkSpec. The WorkSpec names predecessor generation-2 WorkSpec
`27317e9d5c6e0190ad8f95077557d6b5d2fa062f25b9211192f8005a871e39bc`
and its authorizing corrected Decision
`1328728e29734f777b2c0d201d3a077a0fe8665b80b593fa53f74b82b325d4fc`.
That Decision rehashes exactly and authorizes only the present test-harness
correction while freezing the production sentinel and `foundationctl`.

The WorkSpec was separately authored by actor
`codex-retention-sensitivity-v12-author`, session
`20260827T080228Z-codex-retention-sensitivity-v12-author-29b20a42`. Its common
controls, dependency, display ID, gate, question, roles, scope, and Work identity
remain byte-semantically equal to generation 2. Its publication and author-close
chain advanced clean canonical `main` from generation-2 Decision commit/tree
`6277e64bad4950799d21000fdca4862e97e3283e` /
`4c35da3ddfb67e72fca5e76ba0f96f8070fcc410` to authority commit/tree
`2ea33cf4bb9014cfd730741671ee9be54414ae1d` /
`2c3cd23b7473ea964da33d16a44a462fbe2005c1`.

The Candidate seals commit/tree
`2d44846ff82aaa325766d9967394c5971913c3dd` /
`a26d0f65d3cc91b66185387bbb8dcb1bfc416711`, whose sole parent is that clean
authority commit. Candidate publication commit/tree are
`e9c7833cf3d3b8ea3b7efa2368755f22946d6a58` /
`14eb62a071d6e232f01b7cadac744257b12d66d4`; producer close tip/tree are
`126d40b2135539859e15d3907481b7545f627f2e` /
`b084d2a1b5ca75efe38def04fb7db0e51d00f032`. Producer custody is actor
`codex-retention-builder-v1-4`, session
`20260827T080508Z-codex-retention-builder-v1-4-6f10e2f9`.

The sole Review was performed by distinct actor
`fresh-lm-core-software-referee`, session
`20260827T081009Z-fresh-lm-core-software-referee-a9f61163`. Its report rehashes
to `ab90937c88b5e0da96ef02559e1031c372ea7e24877bf15544ee6d72e8088a45`.
Review publication commit/tree are
`be6e79a06f963778f99cf289e38afac1b72e7fad` /
`854cbadd8b78670af47bcb15fffd766ae13030cb`; settled Review tip/tree are
`ec32736183454f3954404f7f25788dabb82140f7` /
`d14d2d0dc3bf04cde27c0d2f20801282ede8d11a`.

The preserved generation-0 through generation-2 FATAL Reviews and corrected
Decisions are correction history, not applicable generation-3 Reviews.

## Exact three-path postimage surface

This Decision jointly qualifies and protected-activates precisely these three
reviewed postimages from donor `3a2c4195c7e6bd21670dd430b3c7cf36f8e4b226`,
tree `1966ec245211f27d6b8dbce3b495054037cc6dce`:

- `experiments/lm_core/command_center/work_objects.py`: mode `100644`, blob
  `0a78a10202769c132265c754c2037f2eaef5a6d5`, SHA-256
  `164885cc37a800f27cd00a9742abec24ebb148a39d09735e1d6120593aef4a7d`,
  179,029 bytes;
- `experiments/lm_core/tests/test_work_objects.py`: mode `100644`, blob
  `88b78826922eb3111766036b94e5aee2081f0087`, SHA-256
  `5e5179702c1b288f1e1891203dd100adacf356cfdec3fa574e4cd06e99e2c2db`,
  86,285 bytes;
- `foundationctl`: mode `100755`, blob
  `aef95e83423fc4f20c05b5f1d5338bff774ad5c6`, SHA-256
  `19854d5382b27a5a854c3c2d91e8927fc81e60d44a2c99b5b8c77677906760a5`,
  844,872 bytes.

`work_objects.py` is byte-identical to the reviewed generation-2 source and
`foundationctl` is byte-identical across the frozen base, donor, authority, and
Candidate. The generation-3 Candidate delta is exactly the single authorized
`test_work_objects.py` postimage plus its generation-3/full-WorkSpec-bound
focused operational receipt. There is no production-source or router delta,
rename, deletion, or extra path.

## Static mechanism and hostile harness

The frozen production mechanism retains the complete generation-1 immutable Git
view and generation-2 unbound-root repair. Within one protected operation it
captures raw direct-or-symbolic HEAD plus the complete sorted ref/OID/symbolic-
target namespace twice, rejects unequal entry captures, constructs a private Git
namespace over the immutable object store, and reuses operation-local exact-query,
semantic, blob-worker, and ancestry state. It detects S-to-T-to-S ref ABA,
same-OID symbolic retargeting, attached-to-detached HEAD changes, persistent
drift, and terminal layout/ref changes, then discards private views, workers,
caches, and ContextVar state.

When initial repository discovery/binding fails with root-local `.git` absent,
the frozen generation-2 source installs an active unbound sentinel before the
protected body yields. It retains the no-follow root directory and identity,
blocks later query, blob, ancestry, root-bind, and nested-snapshot access before
any subprocess, `env=None`, or live-Git fallback, makes marker restoration and
directory-identity drift terminal, and cleans retained descriptors and all
operation state on every edge.

Generation 3 corrects only the hostile harness's former ambient-topology
dependency. The test asserts the root-local `.git` marker is absent and
deterministically injects failure at `_git_repository_layout`, the exact initial
discovery/binding seam. It then restores the hidden committed `.git`, attempts
query, blob, ancestry, and nested access, proves the bind seam ran once and no
live subprocess ran, and retains terminal marker rejection. Its clean-exit and
hostile-body-failure arms inject the same seam and retain descriptor, sentinel,
cache, view, worker, and ContextVar cleanup proofs. Temporary-directory placement
and ancestor repository discovery no longer decide whether the tested branch is
entered.

## Sealed PASS evidence

The committed focused receipt is 2,169 bytes and rehashes to
`2ff0e2186cb2440abaf4109b8aa36c4e8dc37958849d1e914a2fd0bd4cc17924`.
It records `passed: true`, exit `0`, exact environment
`42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`,
the exact one-path transplant, both required test modules, authority commit/tree,
WorkSpec, and producer.

Its 449-byte stdout hashes to
`8e372c5112c46f2584b2637e75eee53b3202600a8d0d750d43f137965916fae5`
and reports terminal PASS for only `test_work_objects.py` from the exact donor.
Its 251-byte stderr hashes to
`58eb58b85f5f5c12f377150560af8a1514efbf6c59b05c0ec0c4cba112205be9`
and records 16 `test_research_executor` tests plus 37 `test_work_objects` tests,
53 total, both modules `OK`.

The immutable external operational wrapper's semantic digest is
`8cdddd8c522b8cdc5a97bdf90cd584e1f518c4784dcc947b2378311471be453b`.
It records clean status, exit zero, no signal, truncation, lifecycle error, or
cleanup error, completed handoff, and `credit: false`. These are sealed facts;
this Decision did not rerun the command or tests.

The sole software Review is `PASS` with no punches. Its attacks against
generation substitution, production drift, ambient-directory dependence,
live-Git fallback, ref/HEAD ABA regression, cleanup failure, receipt fabrication,
and credit-ceiling widening all resisted.

## Exact grant and denials

This one COMPLETE Decision jointly grants credit-false exact-byte engineering
source qualification and immediate protected operational activation of only the
three postimages listed above. The focused receipt, Review report, and governance
objects remain evidence, not activated source. No receipt-only or activation-
only Work is required or authorized, and no activation sequel follows.

The grant authorizes no science or scientific retry; no seed, corpus, result, or
preserved-run access, reinterpretation, conversion, or mutation; no dynamics,
RunReceipt, empirical result, theorem result, result publication, or recovery;
no lease, journal, incident, recovery artifact, or publication-fence access or
mutation; and no Nursery, Living Mind, architecture, safety, promotion,
capability, or other credit.
