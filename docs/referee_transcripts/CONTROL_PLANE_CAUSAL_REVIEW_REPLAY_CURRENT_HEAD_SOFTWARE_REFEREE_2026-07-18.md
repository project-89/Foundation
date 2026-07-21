# OPS causal-review replay — fresh current-HEAD software referee

Date: 2026-07-18

Packet: `OPS-CONTROL-PLANE`

Referee actor: `fresh-control-plane-referee`

Role/session: `built_rig_referee` / `20260718T170813Z-fresh-control-plane-referee-e5882556`

Review kind: `software`

Verdict: **PASS**

## Decision and authority boundary

The exact current OPS custody lineage passes this fresh static software review for the narrow causal-review replay repair. The implementation makes historical review selection causal to each historical transition, reconstructs artifact state at the transition boundary, retains strict live current-frontier and drift rejection, and supplies behavioral adversarial regressions. The later fluid custody merge changes no reviewed control-plane code, tests, Lean source, policy, or claim object.

This PASS authorizes only the exact single OPS built-candidate receipt named below for the repository-local `building -> ready_to_fire` lifecycle gate. It is not a claim promotion, program-authority integration, execution authorization, or scientific result. It supplies no Navier–Stokes, CLR, fluid, WIRE, semantic, N2, runtime, Lean-theorem, physics, empirical, Living Mind, architecture-rung, or production authority.

## Exact reviewed lineage

Current clean custody head before this report:

- branch: `codex/fluid-ci-count-repair`;
- commit: `3f967bd9ffa72342665d69b2bfb75edfd0ad2430`;
- tree: `c65ac4a00333c17c7f53e21af8f89d405dc117ce`;
- porcelain: empty.

This report is the only intended non-event descendant before `record-referee`; the official event must name the report-only commit as `reviewed_commit`. Any other non-event drift invalidates this verdict.

Tested control-plane candidate:

- commit/tree: `d3b85b901f3b078758bb408a0bf816104477eb32` / `b289a517dfb44544b32e649fb7f0a184525c20c2`;
- sole parent: `78fea787f92df6be1cb700cd6c1fcf42a4d11c91`;
- binary parent-to-candidate diff SHA-256: `46b6138d7d57b57b69067d2ea6789d4a7d14aa3b22d7ed7cc6a2a25a653b415b`;
- diff stat: 316 insertions, 101 deletions;
- changed paths exactly: `foundationctl`, `tests/test_foundationctl.py`, and `tests/test_foundationctl_integration.py`.

The tested candidate and manifest commit are ancestors of the current head. `git diff d3b85b9..3f967bd --` over all three tested paths is empty. Their exact current bytes therefore remain the exact full-CI-tested bytes:

| path | Git blob | bytes | SHA-256 |
|---|---:|---:|---|
| `foundationctl` | `ce12e25eee2b0aa51aea79e5e2635629f244ee98` | 259385 | `1a0dfec2339e1f04136240b947c75047d58911c39e5c3101c298ef4b11d6a487` |
| `tests/test_foundationctl.py` | `bcc407e3195a9ed00c1081e24f458d7132abdc8e` | 88143 | `887cbc9dac24f1b8370e226b50543729336149d96764bff26232f897904c72b4` |
| `tests/test_foundationctl_integration.py` | `b2cc7dc8c571cdef188674efa669a233d678b610` | 73605 | `1de10c56cb2f5ff4618846578f80bf351b0ff57229cdfb972c670b6fa225c24c` |

The ancestry-preserving fluid adjudication merge is commit `f7ff271fb2f64b333f19678a45d17728ff763099`, with parents `b5efeac17eaa17fb47e1a9a53c293f39cc75c183` and `bea4ccdb27238c897af530d502051a6e340313d3`. Its descendant regenerated views and closed custody through `3f967bd9`. The imported paths are only the scoped fluid custody report and its referee/handoff events; this OPS review does not re-adjudicate or promote their scientific content.

## Manifest and single built-candidate receipt

Manifest:

- path: `docs/referee_transcripts/CONTROL_PLANE_CAUSAL_REVIEW_REPLAY_SOFTWARE_MANIFEST_2026-07-18.json`;
- introduction commit/tree: `a08e5c166ec814b85de7819c363e1f4dd9aee3ab` / `8b296c2924c68e874f1f3718899e214ef6fec647`;
- Git blob: `c51a8023265653653440607169aa958b6852b749`;
- bytes: 5803;
- SHA-256: `4c40304f2bc24ac174f991c1154b4949c16fd850873681f51f2371b420d6f430`.

Exact review-bound artifact cohort:

- receipt event: `20260718T115644Z-OPS-CONTROL-PLANE-artifact-b7bcc8f245b1`;
- event content SHA-256: `b7bcc8f245b12e5480be5af025d78588254418b37095840e6d55b69810f08b34`;
- packet registration commit/tree: `a1187c9c3ac02e1e27793c8077fbcf1b6b84f828` / `6e79c6279613aa719df0c7f20d884e2ebee9f57f`;
- gate role/status before transition: `built_candidate` / `present`;
- cohort cardinality: exactly one present and zero verified built candidates.

Path, artifact kind, packet, claim, actor role/session, candidate commit, bytes, and SHA agree across manifest, event, and packet. The late advisory-field request and accepted no-M2 ruling remain visible in the builder handoff; they do not alter this exact receipt identity.

## Static semantic audit

### Historical selection is bounded twice

`historical_evidence_availability_error` requires both:

1. the immutable introduction commit of a review event to be an ancestor of the immutable introduction commit of the historical transition event; and
2. the review's global `(at, id)` order to be at or before the transition's `(at, id)` order.

The first bound prevents a later-introduced review from rewriting old history even when its self-reported clock is backdated. The second prevents a future-ordered review already present in a delayed transition-introduction commit from authorizing the earlier event. A review legitimately introduced after the transition candidate but before the transition introduction remains available; review-introduction ancestry to `transition['commit']` is correctly not required.

`latest_causally_available_event` filters to that historical boundary before Git-frontier selection. Causally later introduction commits dominate ancestors. Incomparable maximal branches resolve conservatively by verdict severity, and local ties use deterministic `(at, id)` order. Thus a later same-actor PASS cannot retroactively erase the FATAL that authorized an earlier `referee_blocked` transition.

### Historical artifact state is not today's state

Historical review-bound validation loads the packet at the transition's committed candidate, checks the exact history prefix, reconstructs the causal receipt cohort, and compares the immutable receipt/status snapshots. Artifact status replay starts from the committed registration baseline and applies recorded transition deltas. Present-time `frozen`, `verified`, or `superseded` status is not projected backward. Packet-only status tampering, missing receipts, identity drift, mixed generations, incomplete cohorts, and unauthorized hand-promotion remain rejected.

### Live gates remain fail-closed

The live transition path is separate from historical replay:

- only an uncommitted review owned by the active session may lead the current transaction;
- otherwise the causally maximal committed Git frontier at current HEAD is selected;
- a later committed FATAL dominates an older PASS even with a backdated clock;
- the accepted review must bind exact current HEAD;
- stale/nonlatest reviews and post-review non-event drift are rejected;
- `PASS-WITH-PUNCHES` still requires exact punch-closure receipts;
- the exact review-bound cohort rotates only inside a prospective-validating transition.

The repair changes no actor assignment, role separation, lease rule, transition policy, prerequisite, append-only event rule, receipt identity check, cooperative threat boundary, or claim-evidence rule.

## Regression audit

The changed tests are behavioral and challenge both polarities:

- later-PASS and future-review cases prove that Git introduction ancestry, not a forgeable timestamp, protects historical FATAL transitions;
- the positive between-candidate-and-transition case proves that the validator does not impose the incorrect candidate-ancestry requirement;
- same-transaction order is deterministic and bounded;
- later backdated FATAL remains dominant on the live frontier;
- the stale-review fixture reaches a legal `building -> ready_to_fire` frontier and rejects staleness before rotation;
- the live v1.5 fixture reopens only a temporary clone, commits an unmistakably test-only report, binds all four current receipts, rotates the exact old/new generations, validates replay, and rejects packet-only tampering;
- the dynamic WIP fixture removes a stale hard-coded portfolio count without weakening the configured limit;
- the domain-role fixture performs its file-to-directory adversary only inside a temporary clone, restores original bytes, and retains descendant-path and non-promoting-role rejection.

The accepted focused RED retained one fixture-path failure; the targeted rerun then passed that exact corrected atomic fixture; the subsequent exact-candidate full suite passed all 50 control-plane tests.

## Authenticated receipts

| receipt | result | bytes / mode | SHA-256 |
|---|---|---|---|
| predecessor full CI | RED, five failures and one error | 10351 / 0644 | `366f692cdb4f5879e1c766d5354cc71dd2251ce7d22a52fc0cba27a0fbf98845` |
| accepted focused gate | RED, 12/13 green | 4535 / 0644 | `c4eaf3b3fcef54e6ac9794b71186088082bd379c52ec322e8b5c037c5173e1f0` |
| targeted atomic gate | PASS, 1/1 | 670 / 0644 | `18f60942639421346dba91e2c0009d6f80d822f221e1553161ece66d81a4c0d9` |
| exact-candidate full CI | PASS, exit 0 | 29668 / 0444 | `1f3d79cd0a5bd58bcdc6d93de9ad59efa095f64013bb17c817a5758328caa0d7` |

The full-CI log names exact commit/tree `d3b85b9` / `b289a517`, clean porcelain, `/bin/bash ci/check.sh`, its Python/NumPy/SciPy environment, and no competing build. It records Lake PASS (8543 jobs), GenViews PASS (189 nodes, no sorry, rung-clean), program strict/views PASS (29 claims, 11 packets, 190 events, 18 organs, 189 Lean nodes), 50 control-plane tests PASS in 4206.594 seconds, six quarantined N2 instrument regressions PASS, generated purity PASS, preserved certificate negatives, `ALL GATES PASS`, and `CI_EXIT=0`. The outer preflight PATH lacked Lake; `ci/check.sh` established its own environment and Gate 0 passed.

Fresh read-only checks at current custody head `3f967bd9`:

- `./foundationctl check --strict`: PASS — 29 claims, 11 packets, 198 events, 18 organs, 189 Lean nodes;
- `./foundationctl render --check`: `PROGRAM VIEWS CURRENT`;
- worktree and candidate diff checks: clean;
- no test, CI, Lake, Cargo, simulation, or science process was started by this referee.

## Findings, residual risks, and exclusions

A review that finds nothing is a failed review. This PASS retains five real limitations:

1. The focused logs are writable mode 0644 and are authenticated only by their exact recorded digests. Mode 0444 on the full-CI log is an accidental-write guard, not adversarial immutable storage.
2. Event order uses self-reported `(at, id)` after Git-introduction ancestry. A malformed or future-ordered event fails closed; the cooperative-local model does not provide malicious-user authentication, an operating-system sandbox, or adversarial-filesystem security.
3. Full CI ran at the exact code candidate, not the later metadata custody head. This review proved byte identity of all tested code/test paths and used current strict/render checks; it did not rerun an unchanged 74-minute gate.
4. The temporary-clone regressions test repository behavior on this machine and are not an independent implementation, remote CI run, or hostile multi-user security evaluation.
5. `ready_to_fire` is only a control-plane lifecycle state. It neither proves the frontier claim `OPS-CONTROL-INTEGRITY` nor authorizes execution, integration, scientific promotion, or reuse of the fluid custody PASS outside its exact finite-algebra scope.

The prior OPS PASS event reviewed an older head and is stale for this transition. This report therefore stands on its own current-head object audit and authenticated receipts; it does not borrow promotion authority from that earlier event.

## Final decision

**PASS.** No release-blocking defect was found in the exact causal-review replay candidate, its manifest/receipt cohort, or the metadata-only ancestry carried to the current head. The repair closes the retroactive-history defect while retaining live fail-closed behavior and immutable artifact replay. The RED receipts and limitations remain visible; none is repainted as a scientific or security claim.
