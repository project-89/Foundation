# Nursery finite-law bridge v1 — independent source-adoption archive

Date: 2026-09-03. Packet: `LM-CORE-RIG`.
Referee actor: `fresh-lm-core-contract-referee` (`nursery_bridge_review`,
separate agent context from author `codex-retention-sensitivity-v12-author`).
Review kind: design. Final verdict: **FATAL — source adoption refused**.
This is an engineering and custody review, not a Foundation Decision or
independent scientific replication.

## Exact attempted candidate

- Candidate C: `592427e858620dd6edeb03ce5e70f7ec48967b4b`.
- Tree: `fbb388b70d807ca56ecdd36df884da28a8656531`.
- Expected real main: `478efcfebb39fc03faae171d8f2c07e5f0e87f9b`.
- Review ID: `nursery-finite-law-bridge-592427e8-20260903-v1`.
- Archive branch: `codex/nursery-finite-law-bridge-review-archive-20260903`.

The earlier custody PASS authorized entry to exactly one integration gate; it
was not adoption. That gate finished RED. Its attestation says
`cutover_eligible: false` and `retry_authorized: false`. There was no cutover,
qualification, retry, work registration, empirical run, or scientific credit.
The run owner confirmed real main clean and unchanged after exit. The reviewer
authenticated the completed records and confirmed the controller process had
ended before opening the report-only archive session.

## Authenticated gate evidence

The control directory is
`/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/foundation/.git/foundation-review-control-v1`.
The run directory is
`/var/folders/bd/gbspsd8d20s2gn96lh9jl_2m0000gn/T/foundation-review-nursery-finite-law-bridge-592427e8-20260903-v1.gisqli_x`.

| Record | SHA-256 |
| --- | --- |
| Control `attestations/nursery-finite-law-bridge-592427e8-20260903-v1.json` | `280dc8cad9bafac4a42453031027a68c1796fc740b2b263567c72eb165140139` |
| Run `logs/suite-positive.log` (88,886 bytes) | `79ea1c277e07a491894e2045e6bad63ee050162ded58275cb659a8f62778cee4` |
| Run `logs/preflight-lean-cache.log` | `0a9d220e22d72809063b58447e81edf2450d99de50626f4ad71991524c6ce2da` |
| Green readiness receipt for `LM-CORE-RIG` at C | `e524d55def51e351432d55c51abb9963a07d994b900eeb92d6e6264a943c3659` |
| Consumed fuse, matching by-review and by-candidate copies | `e683df71deaf8a5e7893d51a9c99a5912f51204fc2f03a2039b36bb803d464ac` |
| Candidate controller `ci/review_gate.py` | `35a29e72364295af725eb7d2ae8a8d05e646e5b883a44decc59bd255314f913b` |

The reviewer checked the attestation byte hash, referenced log byte hashes and
lengths, matching fuse contents and copies, readiness binding, and controller
source binding. These were read-only authentication operations, not reruns.
The attestation binds clean detached C/tree before and after execution.

The gate ran from `2026-09-03T19:49:25.418213+00:00` through
`2026-09-03T20:26:31.179493+00:00`.

| Suite | Invocations | Exit / disposition |
| --- | ---: | --- |
| Positive (`bash ci/check.sh`) | 1 | 1 — RED |
| Hostile negative | 0 | `not_run_after_first_red` |
| Hostile rung-negative | 0 | `not_run_after_first_red` |

### FATAL: positive gate test-fixture branch setup failed

The exact traceback in `logs/suite-positive.log` identifies
`tests/test_foundationctl_integration.py:1337`, in
`test_adversarial_session_lifecycle_freeze_and_import_guards`:

```text
run(repo, "git", "branch", "-M", "codex/integration-a", expect=0)
AssertionError: command returned 128, expected 0: ('git', 'branch', '-M', 'codex/integration-a')
stderr=fatal: cannot rename the current branch while not on any
Ran 219 tests in 1825.036s
FAILED (failures=1, skipped=1)
```

The fixture cloned the detached candidate and attempted to rename a current
branch that did not exist. This is a test-fixture branch-setup failure. It is
not a nursery empirical result, a mathematical counterexample, or scientific
refutation. It nevertheless makes this source-adoption attempt FATAL: the
required positive suite did not pass, and no later success may be inferred.

The log reports a successful Lean build (8,705 jobs) and successful 536-node
axiom/allowlist/rung audit before this regression-suite failure. Later positive
stages were not reached; neither hostile suite ran. Those earlier successes
do not qualify the whole candidate or erase the RED result. No repair or
second invocation was performed by this reviewer.

## Preserved earlier software findings

The initial [software FATAL](../../experiments/lm_core/nursery_finite_law_bridge_v1/review_initial.md)
reviewed source `de62263a0bfa4a7e0b3bd044eb77bf6d74016407`, tree
`65cd23edb809c5cc3d019e79ec4b8023b2bffcb7`. Original `run_check.py:94–97`
resolved both the allowed results directory and requested output, permitting
a tracked results-directory symlink to escape repository write scope. An
in-memory actual-main probe reached a nonexecuting census sentinel; no
results were written. That finding remains preserved, not overwritten.

The one [corrected software recheck](../../experiments/lm_core/nursery_finite_law_bridge_v1/review_corrected.md)
was PASS at `272da4e23b34b782ce5f132a79455563ac55fdbf`, tree
`920446c8231e9a6108d0e44942fa20e927e57064`, bundle
`93266b78d21283c22d6bedd59977cab484b409c393412e90dd0ca9403c656d8c`.
Sixteen focused read-only path checks covered two valid paths, twelve
negatives, and both actual-main guard positions with census and writes
intercepted. Lexical and resolved containment, traversal, symlink components,
and existing-output rejection were checked. This resolved the initial defect;
it did not repeat the full census or qualify the entire corrected harness.

The initial semantic attacks covered geometry and six directed coordinates,
factor-two masking versus factor one, field-derived selection rather than
counter scheduling, raw-history replay, calibrated two-level CLR premises,
local rather than global alignment, terminal stops, both directions, IV-03
guards and ambient counterexamples, malformed states, and forged receipt or
source bindings. Their narrow conclusions remain as recorded in those two
reports. No third software review or algorithm retest occurred here.

The one full development census belongs to the original source
`de62263a0bfa4a7e0b3bd044eb77bf6d74016407`; its result-only descendant is
`7c6a3181dd123f9bb5eef34825a42c461e768dbe`. The preserved development JSON
SHA-256 is `358624bff42a76aa6635bce9e3be5e127b31fce253c5346e153cb621c6b02b8f`.
It reports 12,288 profiles (640 writes, 11,648 phase-only), 12,303 differential
cases, 11 rejected receipt mutations, and 10 rejected malformed inputs.
It has not been relabeled as corrected full-harness qualification. Two Python
implementations agreeing is not a formal refinement proof, complete trajectory
provenance, rate or scheduler guarantee, stochastic result, autonomous learning,
or scientific credit.

## Preserved custody PASS — entry only

Before the gate, the independent read-only custody review attacked stale-main,
dirty-candidate, lost-ancestor, scope-loss, role/claim promotion, stale-source,
projection-credit, receipt-rebinding, and live-writer risks. It found entry
admissible at the exact C/tree and expected main, with these boundaries:

- Merge `3fe0b1123e1239dc3e2666a33a28b2ff63199815` has parents exactly real
  main and preparation `0f368760d3bbdf647eadc942ebc4b4ba6237d3ca`.
- All 111 packet write scopes are unique: the 110 main scopes, including all
  Phase50 paths, plus this reserved report path. Other fields and roles were
  retained apart from scope and lawful scout-to-proposed stage/history. There
  is no added approval field or scientific credit.
- All eight source-bundle files are byte-identical to corrected source
  `272da4e2`; all ten pinned Lean files remain unchanged. Formal-map and
  generated inventory differences bind current commit/packet bytes, blobs,
  and hashes; they grant no new Lean, claim, or architecture credit.
- Readiness/log/runtime/controller bindings were authenticated. The five
  prior blocked readiness records and both software verdicts remain
  preserved. No readiness check, build, census, or fused gate was rerun by
  the reviewer to obtain this entry verdict.
- Historical closure `ef9a692f01ed9049e2fb7c1fe97da70ce4181363` is in C's
  ancestry. Post-freeze writer-release commit
  `5a165c9ee515ccd7dc056fce1a565c82769a69df` is a child of C, deliberately
  outside the attempted candidate. Its handoff closed the shared projection
  writer. A later author messaging session leased only experiment `STATUS.md`,
  not shared projections or main; the author reports that lease now closed.

This PASS admitted one attempt only. The completed RED gate supersedes any
expectation of adoption, without retroactively changing the software findings
or granting authority to retry.

## Archival identity and disposition

C is the attempted candidate. This report is introduced by a later report-only
commit on the archive branch above. The following canonical design/FATAL
referee event binds that exact report HEAD and its bytes; a subsequent
non-rendering handoff closes the report lease. These archival descendants are
not C and are not covered by C's gate attempt. Their hashes are available in
Git and the immutable event, without a self-referential report hash claim.

Only this reserved report and canonical referee/handoff events are authorized
archive changes. No packet, source, test, generated projection, gate record,
or main change is part of this work. Final disposition remains FATAL:
**no adoption, no qualification, no credit, and no retry of the consumed fuse**.
Any test-fixture repair requires separate control-plane authorization and a
separately governed candidate; this archive does not authorize it.
