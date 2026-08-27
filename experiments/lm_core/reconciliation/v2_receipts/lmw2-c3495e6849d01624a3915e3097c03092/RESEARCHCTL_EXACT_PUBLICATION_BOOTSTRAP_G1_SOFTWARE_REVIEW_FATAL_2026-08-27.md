# RESEARCHCTL exact-publication bootstrap G1 software review — FATAL

Date: 2026-08-27  
Reviewer: `fresh-lm-core-software-referee`  
Reviewer role: `software_reviewer` / packet role `built_rig_referee`  
Reviewer session: `20260827T165725Z-fresh-lm-core-software-referee-cd14d4c1`  
Work: `lmw2-c3495e6849d01624a3915e3097c03092`  
WorkSpec: `5cbd63abdd9a0145228578ef064d2cf00469f2dbcf3a60a8ad9e13cdec0ac2a6`  
Candidate: `7409c36d39917b0ec9af3da57f97d51923eedc68b881db32e5125f51b441c51e`  
Candidate publication: `bdfb00173c903c3e1c9c0d254301529226ea02f2`  
Closed producer tip/tree: `67de951005a65907b03b9cb0ddac3b2734021e45` / `bbe2e35ca2213d215f86b29a5bcfb5a727745f7d`  
Verdict: **FATAL**

## Scope and independence

This is one fresh, FATAL-capable, read-only software audit of the exact sealed
generation-1 Candidate. The reviewer is distinct from author
`codex-retention-sensitivity-v12-author`, producer
`codex-retention-builder-v1-4`, producer session
`20260827T165016Z-codex-retention-builder-v1-4-2dce08f2`, executor, and future
decision maker. I did not run or retry the focused suite, invoke a checker,
publish or recover a scientific result, inspect or mutate the preserved V1.2
run, alter either source path, or mutate canonical `main`. The only repository
write in review custody before publication of the Review object is this report.

The gate is not merely red; its command is framed against the wrong source-state
vector for an incremental successor. The common transaction correctly refused
the mixture before transplant or test execution. That refusal must be fixed in
the next WorkSpec, not tolerated, reinterpreted, or routed around.

## Authenticated target and lineage

The generation-1 WorkSpec file is 14,954 bytes with file SHA-256
`8468a9b5dfefacc4c66099bff0c3c7ac92903eaa8e90b1559253ae471eb8da44`.
Removing only `object_sha256` and applying Foundation stable JSON recomputes the
named WorkSpec digest. It binds predecessor WorkSpec
`416d8a07c104882c7e36ffb75cb9e6dc0cab62d4f5f6e154da036d88addb95e4`
and authorizing blocked Decision
`f40327ca4b0b0145ce6d7ec7d649ab4103efc8d4160a35f1d87759c19f592b7b`.

The Candidate file is 3,151 bytes, Git blob
`aad72ea6347bc90eea46345875a9547599c24c3c`, and file SHA-256
`12f4841233f20f06b573785e8c17efb903e0acc286cc6e3dc53a192e1aea0684`.
Its stable object digest recomputes to
`7409c36d39917b0ec9af3da57f97d51923eedc68b881db32e5125f51b441c51e`.

The sealed generation-1 line is linear and sole-parent:

- corrected authoring boundary `48e4e3667ecbea7a71784774ce4be9c0600286ea` /
  `d8c492961578de1cee1155ffc9c8a4ccf682778e`;
- WorkSpec publication `907323d1905301dec8f1ab8f6d4372e7ef640765` /
  `2bcb7abd093f9a510d12d6e02468d79736a29484`;
- closed author authority `19d5c1e7150d57b8a7de4d2793fb861a79c436c2` /
  `0d4c79713d8563b73821c6a79ca4f4e0dfea61e3`;
- Candidate commit `e25157529cedd65c4f4b6b805b50df7bdac76919` /
  `c4a825dc60a097f5574018ea3af68e1cfda0fcb4`;
- Candidate publication `bdfb00173c903c3e1c9c0d254301529226ea02f2` /
  `1f96c14f3f4e1cec9f5b4a5f7639efd01c8ccdec`;
- failed producer closure `67de951005a65907b03b9cb0ddac3b2734021e45` /
  `bbe2e35ca2213d215f86b29a5bcfb5a727745f7d`.

The WorkSpec publication adds only the fresh WorkSpec. Author closure adds only
its handoff event. Candidate commit `e2515752` adds exactly the compact failed
receipt; it changes neither `researchctl` nor
`experiments/lm_core/tests/test_research_runtime.py`. Candidate publication adds
only the Candidate object, and producer closure adds only its failed handoff.
This exact inventory agrees with the Candidate's sole `changed_paths` entry and
proves the transaction failed before transplanting source.

## Authenticated failed receipt and stderr

The sole generation-1 focused receipt is
`QUALIFY_RESEARCHCTL_EXACT_PUBLISH_BOOTSTRAP_V1.g1.5cbd63abdd9a0145228578ef064d2cf00469f2dbcf3a60a8ad9e13cdec0ac2a6.operational.json`.
It is a regular 2,157-byte Git blob
`d93f81b5e14423b81c01442ea670658184af58e0` with SHA-256
`e3996d3d76f9984dd2e2d966e96c301b4c880413915d2913786d254048d21923`.
It binds the registered argv and exact environment digest
`42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`,
clean authority `19d5c1e7150d57b8a7de4d2793fb861a79c436c2` /
`0d4c79713d8563b73821c6a79ca4f4e0dfea61e3`, the named WorkSpec and producer
custody, `passed=false`, and `exit_code=1`.

Stdout is exactly empty: 0 bytes and SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
Stderr is exactly 62 bytes with SHA-256
`5f8ee62285be5b3f1956981bf71db53e96dc8f60e47504b6071b8cfbe0883c58`
and exact content, including the final LF:

```text
QUALIFICATION_FAILED: HEAD is a mixed or foreign source state
```

The preserved external execution receipt has record SHA-256
`f60eef75fbe61be339e5459d5e7f8676364f3b5bb6d6a49341fe1c14e06892b7`.
It binds run
`20260827T165013Z-97c03092-qualify-researchctl-exac-c49ccf4c`, 17.248442 wall
seconds, no signal or truncation, the same empty stdout and 62-byte stderr,
Candidate publication `bdfb0017`, and clean source closure at `67de9510`.

No focused test ran in generation 1. There is no six-test count to reinterpret:
the qualification transaction rejected its source state before the restore and
unittest stages. The receipt therefore supplies neither test qualification nor
source activation evidence.

## Exact mixed-state failure mechanism

The frozen command named ancestral base
`25e22efb5bbb3eafd9329afef0e1c3d577ef6db6`, corrected donor
`7c1c3a7f8bb5c79733a28639eef0001238717d75`, and both source paths. The
common transaction computes a complete base preimage vector, complete donor
postimage vector, and current HEAD vector over all requested paths. It permits
only exact equality of HEAD to the complete base vector, in which case it
restores every donor path, or exact equality to the complete donor vector, in
which case it treats the donor as already active. Every mixed or foreign vector
fails closed.

The four relevant identities are:

| state | path | mode | Git blob | bytes | SHA-256 |
|---|---|---:|---|---:|---|
| base `25e22efb` | `researchctl` | `100755` | `c0261c5eb51537f866a5650502d607979fa2301b` | 945 | `6147d9d40c684d9f5ba8d727a00b2df7725605462fa054fd42e9126c857145b0` |
| base `25e22efb` | `experiments/lm_core/tests/test_research_runtime.py` | `100644` | `fc3cc787919f39eef6b9130cc5c7e2fe49c05481` | 38,455 | `2495678f31d60fa5331164f8c9709509b0f0093dd5271bf0f2dbab3180afba0c` |
| donor `7c1c3a7f` | `researchctl` | `100755` | `fe43ee52e2b6ce8e07ca21fc2ff9cc44ed3749d1` | 3,761 | `108401c338784679f26f0de0b02230584178bce0af36a5a38437d962a210bf6b` |
| donor `7c1c3a7f` | `experiments/lm_core/tests/test_research_runtime.py` | `100644` | `e5c7d0d1d1f8f6031f1c27660b710594745a52e9` | 48,646 | `b2005f2491420c1ad2f22ce8a238dd7e376f21850425883412d8b31db071b809` |

At actual authority `19d5c1e7`, `researchctl` was already the donor/G0
postimage `fe43ee52` / `108401c3`, while the test was still the G0 postimage
`8741cebb562e1242368a67979cf0f3c0c3de2ff7` / 48,441 bytes /
`d34dce7794561eaea65f6c68abe504eec8bde2319287d102edc2ee9d48be290b`.
Thus HEAD was `[donor researchctl, foreign-to-this-command G0 test]`: neither
`[base, base]` nor `[donor, donor]`. The exact 62-byte rejection follows
directly, before any mutation.

This is a WorkSpec/command composition defect. Generation 1 correctly states
that, relative to G0, only the corrected test and a fresh receipt are new, but
its command still asks an all-or-nothing two-path transaction rooted at the
pre-G0 base. The transaction guard did its job. Weakening that guard would turn
the control plane into a mixed-byte laundering chute and is not an admissible
repair.

## Authoring and prelaunch scars

The mistaken authoring commit
`3d925456cf5fa6373e85cca571403aad5dcebb88` / tree
`a84ecf422dacbe604c408116f557afc8fd721918` changed only the test by 10 lines.
Its explicit revert `48e4e3667ecbea7a71784774ce4be9c0600286ea` restored that path and reproduced
parent `1d954b2a1e256bf7ec29f53d70d13eb39679e8bd`'s complete tree
`d8c492961578de1cee1155ffc9c8a4ccf682778e`; the parent-to-revert tree diff is
empty.

The rejected authoring WorkSpec remains outside repository authority at
`/private/tmp/researchctl-g1-authoring-scar-20260827/4424f6d6bb9cb8b9e51f9cd95e23e9d7e8f86aa3bbfee199649329fb33cf6c7c.json`.
It is 13,542 bytes with raw SHA-256
`ee75323e1f11007633972ce679261e13e21d9b6ea8612f771dee107c9cdfdd6e`;
its stable object digest recomputes to the filename. It names the mistaken
`3d925456` prepublication commit. It was rejected and never introduced as an
authority object, so neither it nor the temporary source commit can authorize
execution or qualification. The fresh G1 WorkSpec explicitly binds and denies
that scar and instead names the clean revert boundary.

A separate prelaunch attempt was reported to return exit 2 and error code
`command_already_executed`, with 96 output bytes and SHA-256
`e6fd938b3853fd6a3f6a57ea102eb4bc5317e023734780784fe29b8b7c9e517b`.
It created zero run, session, receipt, or Candidate. No timestamp or exact
JSON/text bytes were handed to this reviewer and no durable capture was found,
so I do not infer them or treat this report as byte authentication beyond the
reported length and digest. It is a non-authorizing prelaunch refusal scar. The
sole actual generation-1 producer execution is the separately authenticated
`20260827T165013Z` run above.

## Fatal finding and disposition boundary

**P0 — the frozen generation-1 command cannot enter its transaction.** The only
operational receipt is red, no focused test executed, and neither source path
was transplanted in the Candidate. This Candidate cannot support a COMPLETE
Decision, cannot activate `researchctl` or the corrected test, and cannot grant
the frozen one-shot V1.2 publication-process entry. No publisher, recovery,
science, learning, memory, capability, promotion, integration, or rung credit
is earned.

The correct disposition for generation 1 is `blocked`, consuming this FATAL
Review. Preserve the receipt, stderr, prelaunch refusal, authoring commit/revert,
and rejected WorkSpec as explicit scars.

## Narrow generation-2 repair

After a distinct blocked Decision, author one fresh generation-2 WorkSpec with
the G1 WorkSpec as predecessor and that Decision as authorizer. Keep the
production `researchctl` bytes frozen at mode `100755`, blob `fe43ee52`, 3,761
bytes, and SHA-256 `108401c3`; do not restore, rewrite, or requalify them as a
base-to-donor change.

Use a **test-only** common qualification transaction:

- base it on exact post-G0/post-G1-author source state, preferably clean
  authority `19d5c1e7`, where the test is `8741cebb` / `d34dce77`;
- use corrected donor `7c1c3a7f`, but request only
  `experiments/lm_core/tests/test_research_runtime.py`;
- add explicit pre- and post-transaction assertions that `researchctl` retains
  its exact frozen mode, blob, byte count, and SHA-256;
- run the same `ResearchCtlEntrypointTests` class, exactly six tests, once under
  the authenticated runtime and unchanged cache census;
- allow the Candidate to contain only the corrected test postimage and its
  fresh generation-bound receipt. `researchctl` must be an attested frozen
  current postimage, not a changed Candidate path.

The successor's claim must state precisely how its eventual COMPLETE Decision
can activate both the already-present frozen `researchctl` postimage and the
newly qualified test postimage before minting one newly frozen publication
process entry. Do not reuse the G1 receipt, do not rerun G1, and do not broaden
the command to source, publisher, recovery, science, or preserved-run custody.

## Verdict

**FATAL.** The gate found a mismatched map: one foot in G0, one foot in G1, and
an ancestral base pretending both were untouched. Keep the guard. Fix the map.
