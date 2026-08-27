# Governance HEAD-ancestral object census root fix v1 — COMPLETE Decision

Date: 2026-08-27 (America/Vancouver)

Disposition: **COMPLETE**, bounded to credit-false rung-0 engineering
qualification and protected activation.

This Decision binds Work `lmw2-96665403a53c4405aef2bc6bddbce8d7`, WorkSpec
`b1506337d814aefbdd9ef118d1342686af9c6026caf4cd07f36ef0a436217aad`,
Candidate `ad43e85e55cc5d3770b76003f0da4860028492d2e1e3a61a7d0ba7060a718b69`,
and its complete Review set: sole independent SOFTWARE `PASS` Review
`1977b785452f6f54d04a478f3cd6271192853c34fdeb0371d082cc9a9ae7de05`.
The Review has no punches.

This one Decision jointly grants exact-byte qualification and protected
activation of exactly two regular `100644` postimages: `work_objects.py` and
its focused `test_work_objects.py`. The operational receipt remains
evidence-only. No activation sequel is required or authorized.

No test, checker, global validator, scientific command, RNG, recovery, or
preserved-run operation was invoked by this Decision maker.

## Causal custody

All three causal objects rehash to their named canonical digests and bind
generation 0 of the same WorkSpec. The WorkSpec directly depends on COMPLETE
Decision `bcb12f6a58064e4defe1d1938eaaa8ffbafbaec2fab9a456a6d0a039e5f306ff`
for Work `lmw2-8b3a95b4356658febac8cf336876f494` / WorkSpec
`c3b194e7062a8adfa5efc4eb6e5a35032fd48ecf672def69f7da11a6a4876670`.

The author is `codex-governance-head-census-author`, session
`20260827T112126Z-codex-governance-head-census-author-96665403`. Producer
custody is `codex-retention-builder-v1-4`, session
`20260827T113844Z-codex-retention-builder-v1-4-81f6c97c`.

The Candidate commit/tree are `bb1d7b98a8c63c39a9c26a6a7c0737dec7027f86` /
`58bd7453ed986fd38ac754f1de9c5f5d88c6860f`. Its sole parent is exact clean
canonical-main commit/tree `ff7c7cb1538dc3f6e991bcdaebe73550b00a060e` /
`04e499643bd44d1ae3c853445c9e7220cd603daf`. Candidate publication commit/tree
are `04b58a46aa714a7e14a42021638f7b2578971126` /
`7328f46732abb6c2b14668a7a73469b519d6e03a`; producer custody closed at
`d58f381f189e5cafe350b5e6283e28e739452090` /
`4a09860e481993048c659da869e8b8bf9bbecd2a`.

The reviewer is `fresh-lm-core-software-referee`, session
`20260827T114254Z-fresh-lm-core-software-referee-e22a85ab`. Its 7,502-byte
report hashes to
`f881e7375fea11e7e9249ae867110f412bc28495542e7a67dad3256fe39f2748`.
Report commit/tree are `40319483be6fb554e0758077b979530469444819` /
`34bd2a9e2a94bf73e6028752179fd63b8de2a259`; Review publication and this
Decision's exact integration commit/tree are
`ada14337a4704515e19ebb47dcd1117fc5a003a9` /
`a0e9a26ba858ebad4e93bd77a74753af115ea436`. Review custody closed at
`d0f60fb24b6b43180954f26c54f53287b532fc74` /
`d52354d71761a73028490b81a938451313d3c69d`.

## Exact activation surface

The source donor is `9973b17923efd45545aead5a7d285c6a48c80ed5`, tree
`ec6e9cc45b5f9f2b120999ccea9d7061f7aa550e`. Exactly these postimages are
jointly qualified and protected-activated:

| Path | Git blob | SHA-256 | Bytes |
|---|---|---|---:|
| `experiments/lm_core/command_center/work_objects.py` | `3ed2d3685d580cfc2cd554b4aa2f124d19505039` | `21d56e209880ee6aff58bb567c785eab433369b86f388732a14cee79be968d1c` | 179,017 |
| `experiments/lm_core/tests/test_work_objects.py` | `cb7bad93580b64c8832e429c310a03f0d943e7f9` | `459154a4bceb7e876f2478d0c508498ba7e025c04f40ee0c74c5e6f5c66a8cba` | 92,556 |

The third Candidate path is the 2,555-byte focused operational receipt, blob
`dc8fbf5c235119068930f437dccf00dda8c1f284`, SHA-256
`4c768c09b5646e93908b0129727c66218e8272abfd77cd2827946b05c60c5ef1`.
It remains evidence-only and gains no source or execution authority.

## Qualified invariant

Immutable work-object history is now judged on the authoritative Candidate
graph: singleton additions, singleton deletions, batched additions/deletions,
and the batched parent graph are rooted explicitly at the frozen Candidate
`HEAD`, not every repository ref.

A deletion or delete/re-add reachable only from a nonancestor side ref cannot
poison the object retained on `HEAD`. This does not pardon an ancestral scar:
every deletion reachable from `HEAD` remains terminal, and any HEAD-ancestral
delete/re-add or duplicate introduction remains fail-closed. An object first
introduced on a sibling branch and later merged into `HEAD` authenticates only
at its original sole-parent introduction commit.

All unchanged guards retain their authority: stable object bytes, no-replace
publication, declared prepublication parent and tree, sole-parent introduction,
exact blob equality, HEAD ancestry, frozen Git query view, symbolic-HEAD and
ABA resistance, cleanup, schemas, Candidate seals, and activation checks.

The focused receipt binds argv SHA-256
`f50cbb2a70068ff1d88681172ecc2759b7f8c8535d1bb743555448442eaad660`,
environment SHA-256
`42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb`,
813-byte stdout SHA-256
`4e7830365c76e8a28cb910abdd9679e42988ef33794b47916549464653d9b0dc`,
294-byte stderr SHA-256
`e1cc1f8bd9caee7a238b9d7790cd81c0cf406e8c3b433348c34c1fead5fbc8bb`,
exit `0`, and `passed: true`. It covers only the three named hostile selectors.
This Decision reran none of them.

## Bootstrap scars are not precedent

Before Candidate custody, ordinary `researchctl run` failed before execution
because its global `lm-schedule` enumeration encountered the nonancestor
output-latch Review deletion scar. Three bounded bootstrap entries also failed
before custody: one before module import, one on frozen-ref drift during
selected `lm-work-show`, and one when an unnecessary global activity
enumeration reached the same scar. They produced no run, receipt, Candidate, or
scientific authority.

The sole successful producer entry reauthenticated selected Work state, found
zero selected activity, sessions, Candidate, and prior run, and bypassed only
the known-poisoned global schedule/activity enumerations. It then used the
normal runtime internals: registered launch preflight SHA-256
`785d44ea0e13b64183117be440b7b0440ff719a901cdd9ac96575ffb30868853`,
`lm-context` SHA-256
`e5d593045b790198f7bce799915c16f4fbf9df67a8e28384fcbfef96459a8eec`,
and exactly one `research_executor.execute_once(...,
seal_candidate_after_run=True)` call. The operational execution receipt is
`216afaf9f01fb58ffba7911ce4a167e962512a17a2b0f003d41164f9ad37d4ea`.

This narrow bootstrap is historical custody evidence, not reusable execution,
retry, scheduler-bypass, or recovery authority. The distinct overbroad global
snapshot/scheduling concurrency seam remains outside this Work and requires
separate governance.

## Grant and denials

This COMPLETE Decision grants only credit-false exact-byte engineering
qualification and protected activation of the two enumerated postimages. No
activation sequel follows.

It grants no science, empirical result, theorem, RNG or seed authority,
frontier claim, learning, recall, generalization, capacity, Nursery, Living
Mind or LM, biology, architecture, safety, promotion, capability, or other
credit. It authorizes no scientific execution, preregistration, rerun, retry,
recovery, result or RunReceipt publication, lease, journal, incident,
publication-fence mutation, preserved-run or corpus access, reinterpretation,
or successor experiment.
