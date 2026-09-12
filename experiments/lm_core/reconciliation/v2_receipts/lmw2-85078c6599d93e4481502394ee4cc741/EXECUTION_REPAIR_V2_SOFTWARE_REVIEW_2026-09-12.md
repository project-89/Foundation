# SH06 execution repair V2 — independent SOFTWARE Review

2026-09-12. Mandatory hostile prompt: “a review that finds nothing is a FAILED
review.” FATAL was available. **PASS for this exact engineering source
qualification and its saved 17 synthetic tests only.** The material limitations
below are not waived; Lean compilation, semantic equality, speed and full
translation remain UNVERIFIED. No blocking punch for this narrow Candidate.

## Exact target and independence

Work `lmw2-85078c6599d93e4481502394ee4cc741`, generation 0; Spec
`59b21a6a959445736edf65f8956971f030962fa4431fa21a94acb76416518737`;
Candidate `7f00d133fb2f81fbb0cd83492272ab8957d4cf8a6bda11b9305c0f39a7abc246`;
commit `04a41c081f062202bec7898021c4943d6754b9a6`, tree
`05103bb2c3336a2e13d7919e07f211714420d308`; sole parent/authority
`c90e4c5bab19a6a022098e69844eea7b927890b2`.
Producer-closed clean start `47fa9a0c152cec1d758f7d969d81221e8e7adabc`.
Donor `2b2647ad40806d97b3ef9317b4dc6ab2f4c8854a`, comparison base
`4e2e0d2a0a7418a4dc2d24dd4582601c0b7ac6e4`.

Reviewer `fresh-lm-core-software-referee`, LM-CORE-RIG `built_rig_referee`,
native `software_reviewer`, fresh session
`20260912T221112Z-fresh-lm-core-software-referee-d11930d5`, distinct from author
and producer `codex-retention-builder-v1-4` /
`20260912T220932Z-codex-retention-builder-v1-4-a8b8a244`, and future adjudicator.
Earlier cleanup recommendations were read-only diagnosis, not implementation
authorship or test execution. Actual sealed evidence was independently inspected
here. Report/Review lease followed closed producer custody and empty session
census. No source edit, compiler, tests, process fixture, model, replay, historical
resealing, cleanup or main movement by this reviewer.

## Source and result authentication

Recomputed canonical Candidate, WorkSpec and raw-receipt digests; checked exact
parent/tree, all six inventory blobs, current postimages, actual command and
normalized environment. Candidate delta is exactly five donor source files plus
one focused receipt: `ExecutableAssociationKernel.lean` and
`sh06_translation/{EXECUTION_REPAIR_V2.md,process_control.py,
test_process_control.py,test_translation.py}`. No whole donor branch or old
failed evidence replacement. All source blobs match the named donor.

Key source hashes: kernel
`1abde027b38ed292d3428e92130b893e500c343713ce74950938adea901bc7a7`;
process helper `1e9ead86bc1ee86bee6e7079b6ac5fc34d70ca7d3722517e698f3b135b8bbd88`;
process tests `69006d0d2bfadd01bd6ad2132200a5187a708ddbd5322e13e4daafeb3ab75303`;
translation harness `a8265cf7d791a49a01fb0587902173f8d3713b04367adba4dc43a04dfeb8be98`.

Run `20260912T220927Z-ee4cc741-qualify-sh06-oracle-exec-1872002f`, under
the common Git runtime archive's `runs/` and this Work/run pair, has raw receipt
digest `69d272093942b7ce3274c73fcda801d3431c9089a5a8188400c45fa98f4897b5`.
It records one engineering invocation, exit 0, 21.144959 seconds, 300-second
timeout, no lifecycle/cleanup errors, and Lean cache not required.
Focused receipt: 2676 bytes,
`2442ca2d2769607adeac6441c010b517c5a76709e4fb7b1566bb8a5b7e2e65c2`.
Actual stdout: 767 bytes,
`6bdceae923c3353852c13624686b7e0e629c2fbe93b2752e71ff5d4b676d5469`;
actual stderr: 116 bytes,
`6ea593ed4955fe60869c9ab470364a987be40eb19e6d1d4b4c25353f7239b554`.
The rehashed stderr records 17 tests in 0.433 seconds, OK. Stdout names only
the focused process-control module and five staged paths. These are saved
executor results, not independent repetition or a performance benchmark.

## Adversarial findings

**Absence/permission conflation: resisted.** `group_present` accepts only
ESRCH as absence; success means present and EPERM/other errors propagate.
`stop_group` probes the captured child PGID before signaling. A signal-time
EPERM is tolerated only after a further ESRCH observation, bounded leader
reaping and final absence check. An exited leader is not substituted for group
absence. The one ten-second budget is shared by reaping and quiescence polling.

**Double termination and passing-by-cleanup: resisted.** The monitor no longer
signals independently; the single cleanup path handles normal exit and stops.
Timeout/output-limit status remains failure even after successful cleanup.
On cleanup failure the harness records `streams_sealed=false` and original stop
observation in `.unsealed.json`, without normal child receipt, stream chmod or
stream hashes masquerading as a quiescence seal. Monitor exceptions remain
errors after successful cleanup. The metadata file's read-only mode does not
claim its referenced streams are sealed.

**Test coverage and limits.** Nine mocked helper methods attack ESRCH/probe
semantics, live-group cleanup after leader exit, disappearance races, EPERM
followed by absence versus present/unknown, reaping failure and persistent group
budget exhaustion. Eight harness methods include actual bounded Python normal/
nonzero exits, timeout, output cap and surviving same-group descendant, plus
mocked cleanup/EPERM cases preserving timeout/output failure and unsealed logs.
These tests use the actual helper/harness, not a replacement success function.
They do not reproduce the original host EPERM cause: injected errno sequences
validate handling, not that diagnosis. No explicit monitor-exception fault test
or PID/PGID reuse/escaped-group adversary is included. The inspected code fails
closed for unknown group state, but the claim remains cooperative same-group
custody, not hostile OS/process confinement or crash-atomic evidence storage.

**Lean wrong-object/performance claim: bounded, unverified.** The only kernel
edit moves the exact branch cutoff outside the 16384-trial function and writes
the same six-word fold there. The source diff changes no theorem statement or
refinement proof and adds no unsafe/native shortcut or axiom; the harness pin
tracks the new source. Whether those proofs still elaborate and whether the
compiler/runtime shares the computation beneficially require the separately
registered formal execution. Synthetic process tests establish neither fact.
The actual Python learner, Oracle, corpus, parser, comparator and formal limits
are not changed by this Candidate. No full translation test was executed.

## Disposition boundary

A distinct Decision may jointly qualify and permit protected placement of these
exact five files and ordinary bound custody lineage, not the author branch.
Both historical translation failures remain failures; their raw evidence is
untouched. The user's prospective continuation authority is not a retrospective
PASS or hidden budget reset. The source repair document requires separately
frozen formal verification at unchanged limits after clean-main placement.
This Review grants no scientific launch, transformer/useful-learning result,
SH01–05 native acceptance, SH06 closure, publication, registry/theorem/rung or
capability credit. Actual-tier prerequisites and scientific launch/result gates
remain separate requirements.
