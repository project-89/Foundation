# RESEARCHCTL exact-publication bootstrap G0 — corrected Decision

**Disposition:** `corrected`

**Decision ceiling:** generation 0 is denied qualification, source activation, the frozen
one-shot publication-process entry, and every form of credit. Exactly one causally new generation
1 is authorized, solely to repair the synthetic `runpy` probe described below. This Decision does
not execute or activate source, publish or recover a result, consume a process entry, or touch the
preserved Nursery run.

## Exact causal closure

- Work: `lmw2-c3495e6849d01624a3915e3097c03092`.
- Generation-0 WorkSpec:
  `416d8a07c104882c7e36ffb75cb9e6dc0cab62d4f5f6e154da036d88addb95e4`.
- Candidate:
  `cbffa960eb7257121fa87c9ecf84bdaaa89c370fe1237e454a880843f1f9d319`.
- Candidate commit/tree:
  `eedd13383315cd690670044cc39d761d837cc055` /
  `45e63e6f246d38be5eb33fbc7fa767224723e79b`.
- Candidate publication:
  `77c94e8e505c00ed8c5503c54cd3704f79fd697c`.
- Closed producer tip/tree:
  `1d7db0afb9e491d423a4e80746b93292d74b94b2` /
  `34bcc52ce316d2feb2ac38fbf9cfa8daf34d6c9e`.
- Sole applicable SOFTWARE Review:
  `afa13e0b0ecac6b30dd495e6422cc1161ed0895b3abb8a0c5b6fb62680ba95ed`, verdict
  `FATAL`.
- Review report:
  `experiments/lm_core/reconciliation/v2_receipts/lmw2-c3495e6849d01624a3915e3097c03092/RESEARCHCTL_EXACT_PUBLICATION_BOOTSTRAP_G0_SOFTWARE_REVIEW_FATAL_2026-08-27.md`,
  10,302 bytes, SHA-256
  `0476c78ff00f931b3a808cf977903c05f6e9d4cfb245ebfc8a2e6ac7e845dd49`.
- Valid Review publication commit/tree:
  `33fa3fd6018228be0db8641e0b1da7ea28f5d824` /
  `c2142348d3df4336ab64d4f9862e387b244d06f3`.
- Closed reviewed tip/tree:
  `d9132693457fd9bfa19f8e039ee1cecbc9283b04` /
  `35355bf8972349564d60f8179ef89a83e4665b2f`.

The WorkSpec, Candidate, and Review recompute to their named object digests. Their Git lineage is
linear and sole-parent from the registered clean authority. The exact closed reviewed lineage was
fast-forwarded onto clean canonical `main` from
`b8d46108006f510615c8ccbb414282f9cecea563` to `d9132693457fd9bfa19f8e039ee1cecbc9283b04`
before this report was authored. The decision maker is distinct in actor and session from the
author, producer, and reviewer.

## Authenticated red gate

The sole focused receipt is the 2,159-byte immutable file
`QUALIFY_RESEARCHCTL_EXACT_PUBLISH_BOOTSTRAP_V1.g0.416d8a07c104882c7e36ffb75cb9e6dc0cab62d4f5f6e154da036d88addb95e4.operational.json`,
Git blob `508822cfbcb50b5a9c6971b0488e499d060d0248`, SHA-256
`e96b4343b91b4250122b2e3f12fa259f2b1377842b13649cda8ada4c9014660d`. It binds
the exact registered argv and environment, authority `b8d46108006f510615c8ccbb414282f9cecea563`,
`passed=false`, and exit 1. Stdout is empty. Stderr is 1,052 bytes at SHA-256
`0a921e54e196fa6901d143d57b352a8fae167f780c59275035ab6ac369f831c7` and records
`F.....`, exactly six tests, one failure, and overall `FAILED (failures=1)`.

The only failure is `test_ambient_publication_reexecs_before_foundation_imports`. The test executes
the entrypoint with `runpy.run_path`, then patches `_runtime_process_state` through the mapping
returned by `run_path`. Pinned CPython 3.12.11 returns a copy of the temporary module globals, while
`entrypoint["main"]` retains the live executed namespace in `main.__globals__`. The hostile patch
therefore never reached the predicate used by `main`. Already under the exact runtime, the probe
correctly took ordinary exact dispatch and rejected its nonexistent synthetic run; the outer probe
then returned zero rather than the expected hostile intercept exit 29.

Five passing cases and a statically coherent production entrypoint cannot replace the registered
six-of-six condition. The sole FATAL Review is therefore controlling. No part of the Candidate is
qualified or active.

## Authenticated lease-repair scar

The reviewer coordination session
`20260827T161418Z-fresh-lm-core-software-referee-3060d5ff` is ephemeral coordination evidence, not
a repository authority object. Its original 742-byte preimage had SHA-256
`27bb81f8cd4c8215e6589194e2ccd49e0a53b7cfaf8da0b170a0af0d4cb193c3`. Because that lease
omitted the exact Review-object route, narrow recovery appended only
`program/living_mind/work_objects/lmw2-c3495e6849d01624a3915e3097c03092/review` and a
`recovery_note`; the resulting active 1,143-byte postimage had SHA-256
`19025e70c299248a14e56396b8b2630aadf6109e33654860e891dcde817ebf46`. Normal handoff then
closed the same session. The retained closed record is exactly 1,282 bytes at SHA-256
`692021e2561058955f90cd79afbe5f64a67a789d6939580aefddccef31ba72f7` and names no other
lease-path change.

The matching repository handoff is
`program/events/20260827T162133Z-LM-CORE-RIG-handoff-664f2b038a73.json`, content identity
`664f2b038a7388a3bf086403e077bb17382cbb6a51f42ca735c06b4d6d5e35ea`, 1,389 bytes, file
SHA-256 `f843b90c291139328814dcb5d3c2194d9135dd08329570a3873ce96bc7b30da3`. It closes
reviewer custody on the valid Review publication. The scar repairs custody bookkeeping only: it
does not change the Review verdict, qualify source, authorize a retry, or mint publication power.

## Generation-0 judgment

The generation-0 claim
`researchctl-exact-publication-bootstrap-after-packet-v1-source-and-one-shot-publish-entry` is
denied in full. In particular, this Decision denies:

1. qualification or protected activation of `researchctl` or
   `experiments/lm_core/tests/test_research_runtime.py`;
2. activation of the Candidate commit or either Candidate postimage;
3. creation, minting, consumption, or exercise of the frozen one-shot publication-process entry;
4. publication, recovery, retry, rerun, readiness rerun, alternate process entry, or scientific
   execution; and
5. source, result, empirical, scientific, Nursery, Living Mind, architecture, safety, promotion,
   capability, integration, or other credit.

The failed receipt, Candidate bytes, FATAL Review, and lease-repair chronology remain immutable,
credit-false scars.

## Exact generation-1 correction boundary

Exactly one generation-1 WorkSpec may descend from this Decision. It must preserve the production
entrypoint byte-for-byte:

- `researchctl`, mode `100755`, 3,761 bytes, Git blob
  `fe43ee52e2b6ce8e07ca21fc2ff9cc44ed3749d1`, SHA-256
  `108401c338784679f26f0de0b02230584178bce0af36a5a38437d962a210bf6b`.

The only permitted semantic delta is in
`experiments/lm_core/tests/test_research_runtime.py`: the synthetic `runpy` probe must obtain the
live namespace through `entrypoint["main"].__globals__`, install its hostile
`_runtime_process_state` replacement in that namespace, and route the intercept through that same
live namespace. Every other test and assertion must remain byte-for-byte equivalent except for
strictly necessary local references caused by that namespace binding. No production behavior may
change.

Generation 1 must preserve the generation-0 question, dependency, claim ceiling, packet, exact
two-source-path surface, roles and separations, scheduling, common qualification transaction,
six-test class, cache census, environment binding, and immutable generation-bound receipt. It must
transplant the frozen `researchctl` postimage above plus only the corrected test postimage and its
unique receipt under fresh WorkSpec and producer custody. The red generation-0 receipt may not be
reused or reinterpreted.

It must also preserve every exact seal and absence boundary for scientific Work
`lmw2-ac1383d300a12efc587be5473469137f`, WorkSpec
`002aa2d4eb741d0125db343c5c2defc155223e67eef573e61b9729ebe2511e3b`, Candidate
`c0dbd43da4a93995ac6e8bb256e258952792dd764f0e14a730e0968c90572043`, its three pre-result
Reviews, the passed run `20260827T145215Z-3469137f-run-nursery-cue-associat-0cc64e69`, runtime
receipt, authority and closed-run coordinates, and the five immutable outputs bound by generation
0. The prior ambient exit-2 publication scar and the separately denied readiness run remain
non-authorizing scars.

Only a fresh six-of-six PASS receipt, one independent SOFTWARE Review, and a distinct COMPLETE
Decision may later qualify and activate the exact successor bytes. Only that future COMPLETE
Decision may mint exactly one future process entry with the unchanged frozen envelope:

`cwd=/private/tmp/foundation-npd-main.Gq79sU/worktree`

`["./researchctl","publish-result","--work","lmw2-ac1383d300a12efc587be5473469137f","--run","20260827T145215Z-3469137f-run-nursery-cue-associat-0cc64e69","--actor","codex-nursery-v1-2-result-publisher","--timeout","240","--json"]`

This correction Decision itself grants no such entry. It authorizes generation 1 only, not a
second successor. It authorizes no `publish-result`, `recover-result`, publisher, recovery,
scientific process, test run, checker, rerun, preserved-run access, fence, journal, incident,
RunReceipt, evidence replacement, seed/corpus/output mutation, or result interpretation.

## Adjudication mode

This Decision authenticates committed objects, exact bytes, Git topology, the failed receipt, the
FATAL Review, and the bounded coordination scar statically. It runs no tests, checker, validator,
publisher, recovery route, or science. The small living repair is carried forward without feeding
the red gate: patch the probe's real namespace, then make a fresh generation prove all six teeth.
