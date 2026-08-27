# Researchctl Exact Publication Bootstrap G2 — SOFTWARE Review

Date: 2026-08-27  
Work: `lmw2-c3495e6849d01624a3915e3097c03092`  
WorkSpec: `70379a3edcc9367b3491fd9d41363c0f1b09bc84a94a1780f5456e1197ff5642`  
Candidate: `3e1d11dda84cc62d16df02d10ef42c338f524fbabb489f5b9498de13fb92df95`  
Review kind: SOFTWARE  
Verdict: **PASS**

## Scope and method

This is a generation-2, credit-false engineering Review. I inspected immutable Git
objects, the committed focused receipt, and the preserved coordinator receipt and
streams. I did not rerun the qualification command, any test, a checker, publication,
recovery, or science. This Review does not activate source and does not mint or consume
the future publication-process entry. Those effects remain solely for a distinct
COMPLETE Decision after its own absence check.

## Object and correction lineage

The G2 WorkSpec file is 15,465 bytes with file SHA-256
`e7694683b6dcef5639d13d7651721ba79f083a762d8df87310c9f8b6347c7436`.
Recomputing the stable object digest after removing only `object_sha256` yields
`70379a3edcc9367b3491fd9d41363c0f1b09bc84a94a1780f5456e1197ff5642`.
It declares generation 2, predecessor
`5cbd63abdd9a0145228578ef064d2cf00469f2dbcf3a60a8ad9e13cdec0ac2a6`, and
authorizer `8d10a65f32af0485b30da545a28ad81f8294cd92c594158fbe7a9f61bba1cde1`.

The authorizing Decision is itself authentic: its 6,412-byte object file has SHA-256
`4d99fda8160a89618a5bd763f0caaf1660c87b04b427315bfdc2781ed99379d1`, and
its recomputed stable object digest is exactly `8d10a65f32af0485b30da545a28ad81f8294cd92c594158fbe7a9f61bba1cde1`.
It is a `corrected` generation-1 Decision over exactly the G1 WorkSpec, Candidate, and
FATAL Review; denies G1 qualification, activation, process entry, and credit; and
authorizes exactly one generation-2 successor with the test-only transaction and
separate frozen-`researchctl` pre/post assertions used here.

The red history remains present and non-authorizing:

- G0 WorkSpec `416d8a07c104882c7e36ffb75cb9e6dc0cab62d4f5f6e154da036d88addb95e4`,
  Candidate `cbffa960eb7257121fa87c9ecf84bdaaa89c370fe1237e454a880843f1f9d319`,
  2,159-byte failed receipt `e96b4343b91b4250122b2e3f12fa259f2b1377842b13649cda8ada4c9014660d`,
  FATAL Review `afa13e0b0ecac6b30dd495e6422cc1161ed0895b3abb8a0c5b6fb62680ba95ed`,
  and corrected Decision `f40327ca4b0b0145ce6d7ec7d649ab4103efc8d4160a35f1d87759c19f592b7b`
  all recompute to their named stable digests. The receipt remains `passed=false`,
  exit 1, stdout empty, and stderr 1,052 bytes at
  `0a921e54e196fa6901d143d57b352a8fae167f780c59275035ab6ac369f831c7`.
  The immutable FATAL report remains 10,302 bytes at
  `0476c78ff00f931b3a808cf977903c05f6e9d4cfb245ebfc8a2e6ac7e845dd49`.

- G1 WorkSpec `5cbd63abdd9a0145228578ef064d2cf00469f2dbcf3a60a8ad9e13cdec0ac2a6`,
  Candidate `7409c36d39917b0ec9af3da57f97d51923eedc68b881db32e5125f51b441c51e`,
  2,157-byte mixed-vector receipt
  `e3996d3d76f9984dd2e2d966e96c301b4c880413915d2913786d254048d21923`,
  FATAL Review `c267eb9c9ebac3a29b95a7a5fc4cecb8384b0a237553a0c131236b5f8be703fd`,
  and corrected Decision `8d10a65f32af0485b30da545a28ad81f8294cd92c594158fbe7a9f61bba1cde1`
  likewise recompute exactly. The G1 receipt remains `passed=false`, exit 1,
  stdout empty, and stderr 62 bytes at
  `5f8ee62285be5b3f1956981bf71db53e96dc8f60e47504b6071b8cfbe0883c58`.
  The immutable FATAL report remains 11,835 bytes at
  `38d9fa5a85f323195ac36bc5545a0fe173f86ee83c94dbbc8e994882d6d77073`.

The rejected uncommitted G1 authoring object
`4424f6d6bb9cb8b9e51f9cd95e23e9d7e8f86aa3bbfee199649329fb33cf6c7c`
with raw context `ee75323e1f11007633972ce679261e13e21d9b6ea8612f771dee107c9cdfdd6e`,
mistaken commit/tree `3d925456cf5fa6373e85cca571403aad5dcebb88` /
`a84ecf422dacbe604c408116f557afc8fd721918`, revert commit/tree
`48e4e3667ecbea7a71784774ce4be9c0600286ea` /
`d8c492961578de1cee1155ffc9c8a4ccf682778e`, and the hash-only
`command_already_executed` prelaunch refusal remain bound only as scars in the
authenticated G1 FATAL Review and Decision. None is a WorkSpec, receipt, retry, or
qualification authority.

The earlier ambient `publish-result` failure remains a non-authorizing process scar:
exit 2, 0.027478666 seconds, 138 merged bytes at
`aa05c0c5ebc77f8d9cc640f31880f0c352e1404d39e3efe60acd0ee0bab64382`,
with no fence, journal, incident, evidence, or RunReceipt. The denied readiness run
`20260827T142000Z-3469137f-run-nursery-cue-associat-99de8180` also remains outside
the publication target. Nothing in G2 converts either scar into authority.

## Exact base, donor, and frozen source

The G2 transaction base is commit/tree
`20d7761f775998f98bde3d547a48490fab0a74dd` /
`bf079c5be872461036dde12532ea110a76de47c8`. The donor
`cfbd4f7b5606fc523b820a4899d5d0372f81ebd4` has that exact commit as its sole
parent, tree `032e37c3d571d8384655cfa495b400649c4f6f5e`, and changes only
`experiments/lm_core/tests/test_research_runtime.py`.

The base test is mode 100644, blob `8741cebb562e1242368a67979cf0f3c0c3de2ff7`,
48,441 bytes, SHA-256
`d34dce7794561eaea65f6c68abe504eec8bde2319287d102edc2ee9d48be290b`.
The donor postimage is mode 100644, blob
`e5c7d0d1d1f8f6031f1c27660b710594745a52e9`, 48,646 bytes, SHA-256
`b2005f2491420c1ad2f22ce8a238dd7e376f21850425883412d8b31db071b809`.
Its complete diff is eight additions and two deletions within the ambient-publication
probe. It obtains the live entrypoint namespace from `main.__globals__`, patches
`_runtime_process_state` and `_load_foundation_commands` in that live namespace,
and routes the `os.execv` intercept through it. This directly repairs the G0 mistake
where `runpy.run_path` returned a copied mapping. No production source is changed.

Canonical main at `39a14f602ea23947e74b670c8ba426b31c2e51ea` / tree
`36f6cee1beaf5745163231dbeda0f3e964eff2f0` descends from the base with only the
G2 WorkSpec and author handoff added between those points. It contains no source or
receipt change relative to the base.

At base, donor, canonical main, Candidate commit, Candidate publication, and closed
producer tip, `researchctl` is identically mode 100755 / blob
`fe43ee52e2b6ce8e07ca21fc2ff9cc44ed3749d1` / 3,761 bytes / SHA-256
`108401c338784679f26f0de0b02230584178bce0af36a5a38437d962a210bf6b`.
Static inspection confirms the frozen source performs standard-library-only command
selection before Foundation imports; re-execs only `publish-result` and
`recover-result`; requires exact CPython 3.12.11, isolated, no-user-site, and
no-bytecode flags plus the resolved shared executable; preserves argv; imports the
checkout under isolated mode; dispatches exact-runtime publication once; and leaves
ordinary command dispatch unchanged.

## Wrapper and focused evidence

The exact G2 command uses `/bin/sh -c` with `set -eu`. Its `verify_researchctl`
function checks, before and after the common transaction, all of the following:

- the index row is exactly mode 100755, blob
  `fe43ee52e2b6ce8e07ca21fc2ff9cc44ed3749d1`, stage 0, path `researchctl`;
- the checkout path is executable;
- `git hash-object` returns the same blob;
- byte count is exactly 3,761; and
- SHA-256 is exactly
  `108401c338784679f26f0de0b02230584178bce0af36a5a38437d962a210bf6b`.

The wrapper temporarily disables `-e` only to capture the transaction status, then
reenables it, performs the post-check, and exits with the captured status. Thus a
transaction failure is preserved, while a post-transaction `researchctl` drift also
fails closed.

The nested common qualification transaction is exactly base `20d7761f`, donor
`cfbd4f7b`, and path
`experiments/lm_core/tests/test_research_runtime.py` only. It selects only
`experiments.lm_core.tests.test_research_runtime.ResearchCtlEntrypointTests`, which
contains exactly six methods, and censes only
`experiments/lm_core/command_center` and `experiments/lm_core/tests`. `researchctl`
is never requested, restored, transplanted, rewritten, or requalified as a
base-to-donor path.

The committed G2 focused receipt is 2,851 bytes at SHA-256
`22cce31899aac4891ce2cb106ff18b6b7cf938d600f86364d37f9ba736bd4900`.
It binds the exact WorkSpec, authority `39a14f60`, environment
`42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`,
argv, producer, and command; records `passed=true` and exit 0; and binds stdout
428 bytes at `00bad0ac57a2a9df650cbc6a8c13c9e38f4d529c726aff8ae562396068d9406f`
and stderr 104 bytes at
`75c78c8b1d8c1e389132169f717d52c7602cbaee558797180d814829b10786c4`.

The preserved coordinator receipt independently matches those fields. Its stable
receipt digest is `e6649af7eab6788694fca53c72f0ef0688bde3967d80548eef46f519c313bcd7`;
its 5,400-byte file SHA-256 is
`9109328b4b5073f5fb53f9c1086373ff1fdb163546ac5c1c4ae6bf58a6a3c035`.
It records exit 0, no signal, no truncation, clean Git status, no lifecycle or cleanup
errors, 18.311599 wall seconds, and closed source tip/tree
`2013a00bd5a6e3d0475297fa8cd449673f3310dc` /
`4a5e010cbc71b28b2ceea56216105018c7313117`.

The preserved stdout is the transaction JSON: staged-transplant mode, exact base,
donor, sole path, sole test selector, `passed: true`, and cache-census SHA-256
`37517e5f3dc66819f61f5a7bb8ace1921282415f10551d2defa5c3eb0985b570`.
The preserved stderr is six dots followed by `Ran 6 tests in 0.179s` and `OK`.
These streams match the receipt hashes. This is a fresh G2 receipt; neither red receipt
was reused.

## Candidate confinement

Candidate commit `e3548b74d394971ff70728abe094f1307a9da00d` / tree
`0c32ca33eef6a0ad534ed1b0c7fa7f2606364471` is the direct child of clean canonical
main `39a14f60`. Relative to that parent it contains exactly two paths:

1. the corrected 48,646-byte test postimage above; and
2. the fresh 2,851-byte G2 focused receipt above.

The Candidate object is 3,511 bytes with file SHA-256
`546c61a7ded9f51c5b15be579f31b6246e87e73a0d770de70b27066a8e27cf82`;
its stable object digest recomputes exactly to
`3e1d11dda84cc62d16df02d10ef42c338f524fbabb489f5b9498de13fb92df95`.
Publication commit `119f65099218f23f6feb27c5869b06eace4d0067` is its direct child and adds only
that Candidate object. Closed tip `2013a00bd5a6e3d0475297fa8cd449673f3310dc` is the direct child of the
publication and adds only the clean handoff. No Candidate diff contains
`researchctl`, preserved science, publication, recovery, fence, journal, incident,
evidence, or RunReceipt material.

## Verdict and boundary

**PASS.** Generation 2 satisfies the exact test-only transaction, frozen-source
pre/post witness, six-of-six focused receipt, fresh-generation receipt, and
Candidate-confinement requirements authorized by Decision `8d10a65f`.

This verdict supports only the WorkSpec's credit-false rung-0 engineering claim. It
does not itself qualify or activate source, mint or consume the one-shot process
entry, publish or recover a result, interpret the V1.2 result, or grant scientific,
empirical, learned-recall, frontier, Nursery, Living Mind, architecture, safety,
promotion, integration, capability, or other credit. A distinct Decision must bind
this Review, recheck the frozen absence and exact future envelope, and explicitly
grant any permitted effect.
