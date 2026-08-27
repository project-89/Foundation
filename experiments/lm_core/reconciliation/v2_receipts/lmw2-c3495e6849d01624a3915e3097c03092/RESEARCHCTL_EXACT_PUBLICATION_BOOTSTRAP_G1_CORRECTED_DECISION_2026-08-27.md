# RESEARCHCTL exact-publication bootstrap G1 — corrected Decision

**Disposition:** `corrected`

**Decision ceiling:** generation 1 is denied qualification, activation of either
source postimage, the frozen one-shot publication-process entry, and every form
of credit. Exactly one causally new generation 2 is authorized, solely to
qualify the corrected test postimage from a canonical base that already contains
the exact frozen `researchctl` postimage. This Decision runs no test or checker,
changes no source, invokes no publisher or recovery route, executes no science,
and touches no preserved Nursery artifact.

## Guarded reviewed-lineage integration

Clean canonical `main` at
`19d5c1e7150d57b8a7de4d2793fb861a79c436c2` /
`0d4c79713d8563b73821c6a79ca4f4e0dfea61e3` was the exact ancestor of the
closed reviewed tip
`c8cdd0fb8c1775468919a20b6dfed2642fa1ffd4` /
`d5d48864c67b4f9689b9e8f0ac9aa9da9eeb1d8a`. The sole-parent range adds only
the G1 failed receipt, Candidate object, producer handoff, FATAL report, Review
object, and reviewer handoff. It was fast-forwarded onto clean `main` before
this report was authored. There was no merge, source mutation, or unrelated
path change.

The controlling generation-1 closure is exact:

- Work `lmw2-c3495e6849d01624a3915e3097c03092`;
- WorkSpec
  `5cbd63abdd9a0145228578ef064d2cf00469f2dbcf3a60a8ad9e13cdec0ac2a6`,
  14,954 bytes, file SHA-256
  `8468a9b5dfefacc4c66099bff0c3c7ac92903eaa8e90b1559253ae471eb8da44`;
- Candidate
  `7409c36d39917b0ec9af3da57f97d51923eedc68b881db32e5125f51b441c51e`,
  3,151 bytes, file SHA-256
  `12f4841233f20f06b573785e8c17efb903e0acc286cc6e3dc53a192e1aea0684`;
- Candidate source commit/tree
  `e25157529cedd65c4f4b6b805b50df7bdac76919` /
  `c4a825dc60a097f5574018ea3af68e1cfda0fcb4`;
- Candidate publication
  `bdfb00173c903c3e1c9c0d254301529226ea02f2` and closed producer tip/tree
  `67de951005a65907b03b9cb0ddac3b2734021e45` /
  `bbe2e35ca2213d215f86b29a5bcfb5a727745f7d`;
- sole applicable SOFTWARE Review
  `c267eb9c9ebac3a29b95a7a5fc4cecb8384b0a237553a0c131236b5f8be703fd`,
  verdict `FATAL`, 4,504 bytes, file SHA-256
  `8c1b5b2743ff9732407df10a9e1a937978058b17ed7b8c264e2f210f5ffb126f`;
- Review publication
  `ef0d548f7b174cbfded17b298a70df4dc4767b1f` and closed reviewed tip/tree
  `c8cdd0fb8c1775468919a20b6dfed2642fa1ffd4` /
  `d5d48864c67b4f9689b9e8f0ac9aa9da9eeb1d8a`.

Removing only `object_sha256` and applying Foundation stable JSON recomputes
each named WorkSpec, Candidate, and Review digest. The decision maker is
distinct in actor and session from the author, producer, and reviewer.

## Exact failed receipt and mixed-vector cause

The sole G1 focused receipt is
`QUALIFY_RESEARCHCTL_EXACT_PUBLISH_BOOTSTRAP_V1.g1.5cbd63abdd9a0145228578ef064d2cf00469f2dbcf3a60a8ad9e13cdec0ac2a6.operational.json`.
It is 2,157 bytes with SHA-256
`e3996d3d76f9984dd2e2d966e96c301b4c880413915d2913786d254048d21923`.
It binds clean authority `19d5c1e7150d57b8a7de4d2793fb861a79c436c2` /
`0d4c79713d8563b73821c6a79ca4f4e0dfea61e3`, the registered environment,
`passed=false`, and exit 1. Stdout is exactly empty. Stderr is exactly 62 bytes
with SHA-256
`5f8ee62285be5b3f1956981bf71db53e96dc8f60e47504b6071b8cfbe0883c58`
and exact content, including its final LF:

```text
QUALIFICATION_FAILED: HEAD is a mixed or foreign source state
```

The common transaction compared two requested paths against pre-G0 base
`25e22efb5bbb3eafd9329afef0e1c3d577ef6db6` and corrected donor
`7c1c3a7f8bb5c79733a28639eef0001238717d75`. At authority `19d5c1e7`,
`researchctl` was already the donor/G0 postimage—mode `100755`, 3,761 bytes,
Git blob `fe43ee52e2b6ce8e07ca21fc2ff9cc44ed3749d1`, SHA-256
`108401c338784679f26f0de0b02230584178bce0af36a5a38437d962a210bf6b`—while
`experiments/lm_core/tests/test_research_runtime.py` was still the G0 test
postimage—mode `100644`, 48,441 bytes, Git blob
`8741cebb562e1242368a67979cf0f3c0c3de2ff7`, SHA-256
`d34dce7794561eaea65f6c68abe504eec8bde2319287d102edc2ee9d48be290b`.
That vector matched neither the complete pre-G0 base nor the complete donor.
The transaction therefore failed closed before transplant, restore, or unittest
execution. The Candidate adds only the failed receipt. No focused test ran.

The guard is sound. The command map is wrong. Weakening the guard, laundering
the mixed state as an already-active donor, or treating the receipt as partial
success is forbidden.

## Authenticated non-authorizing scars

The mistaken authoring commit
`3d925456cf5fa6373e85cca571403aad5dcebb88` changed only the test. Its explicit
revert `48e4e3667ecbea7a71784774ce4be9c0600286ea` /
`d8c492961578de1cee1155ffc9c8a4ccf682778e` restored the byte-identical parent
tree and is the clean G1 authoring boundary. The rejected, uncommitted WorkSpec
scar remains outside repository authority at
`/private/tmp/researchctl-g1-authoring-scar-20260827/4424f6d6bb9cb8b9e51f9cd95e23e9d7e8f86aa3bbfee199649329fb33cf6c7c.json`;
it is 13,542 bytes with raw SHA-256
`ee75323e1f11007633972ce679261e13e21d9b6ea8612f771dee107c9cdfdd6e`,
and its stable object digest recomputes to its filename. Neither temporary
commit nor uncommitted object grants authority.

The separately reported prelaunch `command_already_executed` refusal remains
hash-only evidence: exit 2, 96 output bytes, SHA-256
`e6fd938b3853fd6a3f6a57ea102eb4bc5317e023734780784fe29b8b7c9e517b`,
with no authenticated timestamp or exact JSON/text bytes and zero durable run,
session, receipt, or Candidate. It is not execution, qualification, or retry
authority. The sole actual G1 execution is the immutable failed receipt above;
the preserved external execution record named by the Review is
`f60eef75fbe61be339e5459d5e7f8676364f3b5bb6d6a49341fe1c14e06892b7`.

## Generation-1 judgment

The claim
`researchctl-exact-publication-bootstrap-after-packet-v1-source-and-one-shot-publish-entry`
is denied in full. This Decision denies G1 qualification, protected activation,
activation of `researchctl` or the corrected test, source integration, and
creation, minting, consumption, or exercise of the one-shot publication entry.
It denies receipt reuse, retry, rerun, readiness rerun, publication, recovery,
alternate process entry, preserved-run access or mutation, fence, journal,
incident, evidence commit, RunReceipt, result Review, result Decision, result
interpretation, and all source, empirical, scientific, Nursery, Living Mind,
architecture, safety, promotion, integration, capability, or other credit.

The G1 WorkSpec, Candidate, receipt, authoring/revert history, prelaunch refusal,
FATAL Review, and closed lineage remain immutable credit-false scars.

## Only authorized generation-2 repair

Exactly one generation-2 WorkSpec may descend from this Decision, with G1
WorkSpec `5cbd63ab...` as predecessor and this Decision as authorizer. It must
preserve G1's original question, dependency, claim ceiling, packet, roles and
separations, scheduling, environment binding, same six focused tests, cache
census, immutable fresh generation-bound receipt, all V1.2 publication seals
and absence assertions, failed ambient-publication scar, denied readiness-run
scar, and exact future cwd/argv/actor/timeout envelope.

Its source transaction is narrower and exact:

1. Use a clean canonical-main base at or descending without source change from
   reviewed tip `c8cdd0fb8c1775468919a20b6dfed2642fa1ffd4`, where `researchctl`
   is already and remains mode `100755`, blob `fe43ee52`, 3,761 bytes, SHA-256
   `108401c3`, and the test is the G0 postimage mode `100644`, blob
   `8741cebb`, 48,441 bytes, SHA-256 `d34dce77`.
2. Use donor `7c1c3a7f8bb5c79733a28639eef0001238717d75` only as the source of
   `experiments/lm_core/tests/test_research_runtime.py`, whose exact corrected
   postimage is mode `100644`, 48,646 bytes, Git blob
   `e5c7d0d1d1f8f6031f1c27660b710594745a52e9`, SHA-256
   `b2005f2491420c1ad2f22ce8a238dd7e376f21850425883412d8b31db071b809`.
3. Invoke the common qualification transaction with exactly that one requested
   path. Do not include, restore, rewrite, or requalify `researchctl` as a
   base-to-donor path.
4. Before and after the transaction, fail closed unless `researchctl` retains
   the exact mode, blob, byte count, and SHA-256 above. This is a separate
   assertion around the common transaction, not a bypass of its vector guard.
5. Run only
   `experiments.lm_core.tests.test_research_runtime.ResearchCtlEntrypointTests`,
   exactly six tests, once, under the unchanged exact runtime and cache census.
6. Permit a Candidate containing only the corrected test postimage and a fresh
   G2 receipt. `researchctl` is an attested frozen current postimage, not a
   changed Candidate path. The G1 receipt may not be reused or rerun.

Only a fresh six-of-six PASS receipt, one independent SOFTWARE Review, and a
distinct COMPLETE Decision may qualify the test, affirm the already-present
frozen `researchctl`, activate those exact bytes, and mint exactly one future
process entry. That future entry remains, byte-for-byte:

`cwd=/private/tmp/foundation-npd-main.Gq79sU/worktree`

`["./researchctl","publish-result","--work","lmw2-ac1383d300a12efc587be5473469137f","--run","20260827T145215Z-3469137f-run-nursery-cue-associat-0cc64e69","--actor","codex-nursery-v1-2-result-publisher","--timeout","240","--json"]`

It remains consumed at process start regardless of outcome. This correction
Decision does not mint or consume it. G2 receives no publisher, recovery,
scientific execution, preserved-run, corpus, lease, fence, journal, incident,
runtime-receipt, evidence-replacement, alternate cwd/executable/argument, or
credit authority. There is no G1 retry and no authorization for generation 3.

## Adjudication mode

This Decision is static custody work. It authenticates exact objects, bytes,
Git topology, the red receipt, the mixed-vector mechanism, and the bounded scars.
It runs no test or checker and invokes no publisher, recovery route, or science.
Keep the guard with teeth; replace the bad map with one path and one frozen
sentinel.
