# OPS control-plane causal-review replay — fresh software referee

Date: 2026-07-18  
Packet: `OPS-CONTROL-PLANE`  
Referee actor: `fresh-control-plane-referee`  
Role/session: `built_rig_referee` / `20260718T132159Z-fresh-control-plane-referee-c8251698`  
Review kind: `software`  
Verdict: **PASS**

## Verdict boundary

The exact manifest-receipt custody head passes this fresh static software review for the narrow OPS control-plane change. The repair makes historical review selection causal to each transition, reconstructs historical artifact state at the transition boundary, preserves strict live current-frontier and drift rejection, and adds behavioral adversarial regressions without weakening production policy.

This PASS authorizes only the reviewed OPS built-candidate evidence for the repository-local control-plane lifecycle. It is not a lifecycle transition, artifact rotation, promotion, merge, or integration decision. It supplies no Navier–Stokes, CLR, fluid, WIRE, semantic, Lean-theorem, physics, empirical, architecture-rung, or Living Mind evidence.

## Exact reviewed objects

Current custody head before this report:

- branch: `codex/fluid-ci-count-repair`
- head: `44480be7f106ccfd95e50a13dd2e08ab37c9da0d`
- tree: `e99535b91392acafedda7db25f1324b7ac3383d9`
- porcelain: empty

Tested code candidate:

- commit: `d3b85b901f3b078758bb408a0bf816104477eb32`
- tree: `b289a517dfb44544b32e649fb7f0a184525c20c2`
- sole parent: `78fea787f92df6be1cb700cd6c1fcf42a4d11c91`
- binary parent-to-candidate diff SHA-256: `46b6138d7d57b57b69067d2ea6789d4a7d14aa3b22d7ed7cc6a2a25a653b415b`
- diff stat: 316 insertions, 101 deletions
- changed paths exactly: `foundationctl`, `tests/test_foundationctl.py`, `tests/test_foundationctl_integration.py`

The candidate is an ancestor of the custody head. The commits after the tested candidate introduce only builder handoffs, generated views, the software manifest, its artifact event, and the packet registration. They introduce no change to the three tested code paths.

## Manifest and artifact receipt authentication

Manifest:

- path: `docs/referee_transcripts/CONTROL_PLANE_CAUSAL_REVIEW_REPLAY_SOFTWARE_MANIFEST_2026-07-18.json`
- introduction commit/tree: `a08e5c166ec814b85de7819c363e1f4dd9aee3ab` / `8b296c2924c68e874f1f3718899e214ef6fec647`
- Git blob: `c51a8023265653653440607169aa958b6852b749`
- bytes: 5803
- SHA-256: `4c40304f2bc24ac174f991c1154b4949c16fd850873681f51f2371b420d6f430`

Single present built-candidate receipt:

- event: `20260718T115644Z-OPS-CONTROL-PLANE-artifact-b7bcc8f245b1`
- content SHA-256: `b7bcc8f245b12e5480be5af025d78588254418b37095840e6d55b69810f08b34`
- packet registration commit/tree: `a1187c9c3ac02e1e27793c8077fbcf1b6b84f828` / `6e79c6279613aa719df0c7f20d884e2ebee9f57f`
- packet gate role/status: `built_candidate` / `present`
- manifest path, commit, bytes, digest, artifact kind, claim, packet, actor role, and session agree exactly across manifest, event, and packet

The late request for additional advisory manifest fields is preserved in the builder handoff as a governance scar. The accepted no-M2 ruling did not change the manifest after its receipt. The omitted fields are not schema requirements, and the manifest still binds the release-relevant object identities, receipts, negative boundaries, and authority exclusions. I find no identity ambiguity from that omission.

## Per-file authentication

At the tested code commit:

| Path | Git blob | Bytes | SHA-256 |
|---|---:|---:|---|
| `foundationctl` | `ce12e25eee2b0aa51aea79e5e2635629f244ee98` | 259385 | `1a0dfec2339e1f04136240b947c75047d58911c39e5c3101c298ef4b11d6a487` |
| `tests/test_foundationctl.py` | `bcc407e3195a9ed00c1081e24f458d7132abdc8e` | 88143 | `887cbc9dac24f1b8370e226b50543729336149d96764bff26232f897904c72b4` |
| `tests/test_foundationctl_integration.py` | `b2cc7dc8c571cdef188674efa669a233d678b610` | 73605 | `1de10c56cb2f5ff4618846578f80bf351b0ff57229cdfb972c670b6fa225c24c` |

All values match the manifest.

## Static semantic audit

### Historical review causality

`historical_evidence_availability_error` now requires both:

1. the review event’s immutable introduction commit is an ancestor of the transition event’s immutable introduction commit; and
2. the review’s global `(at, id)` event order is at or before the transition’s `(at, id)` order.

This is the correct historical boundary for the repository’s event-sourced model. It prevents a review introduced after a transition from rewriting that transition even when the later review is backdated. It also permits the normal lawful sequence in which a candidate is committed, its report and review are introduced, and the transition is introduced afterward; review-introduction ancestry to the transition candidate is deliberately not required.

`latest_causally_available_event` filters to that historical boundary before applying Git-frontier selection. Causally later introductions dominate their ancestors; incomparable maximal branches resolve conservatively by verdict severity; local ties use deterministic `(at, id)` order. A later same-actor PASS therefore cannot retroactively replace the FATAL that lawfully authorized an earlier `referee_blocked` transition.

### Historical artifact state

Historical review-bound transition validation loads the packet at the transition’s committed predecessor candidate, checks the exact current-history prefix, reconstructs the causal receipt cohort, and compares the immutable receipt/status snapshots. It does not apply today’s artifact status retroactively to an earlier transition. Packet-only status tampering remains rejected by immutable replay.

### Live review strictness

The live path remains distinct from historical replay:

- an uncommitted review is eligible only when it belongs to the active session;
- otherwise the current HEAD’s causally maximal Git review frontier is used;
- a later committed FATAL dominates an older PASS even when its wall clock is backdated;
- the accepted review must bind the exact current HEAD;
- stale or nonlatest reviews are rejected;
- uncommitted non-event candidate changes prevent review recording;
- post-review non-event drift prevents transition;
- PASS-WITH-PUNCHES still requires punch-closure receipts;
- the review-bound artifact cohort must match exactly and rotates atomically only during a separately authorized transition.

The candidate does not relax roles, path leases, transition policy, receipt identity, event append-only enforcement, the cooperative threat boundary, or prerequisite gates.

## Regression audit

The changed tests are behavioral, not decorative:

- historical later-PASS and future-review cases challenge Git introduction ancestry rather than trusting timestamps;
- a positive review introduced between candidate and transition proves that candidate-ancestry is not accidentally required;
- same-transaction ordering is deterministic and bounded;
- the live later-backdated-FATAL case protects current-frontier severity;
- the stale-review test exercises a legal `building -> ready_to_fire` frontier and observes the stale rejection before any rotation;
- the live v1.5 atomic-rotation fixture lawfully reopens a temporary packet, commits a conspicuously test-only report, binds all four current receipts, rotates the exact generations, validates replay after commit, and then detects packet-only tampering;
- the WIP fixture derives the active count from the fixture instead of baking in a stale portfolio count;
- the domain-role fixture replaces a real file with a directory only inside the temporary clone, tests descendant-path rejection, restores the original bytes, and retains exact-path and non-promoting-role checks.

The focused red receipt’s single remaining failure was the test-only report path. The authoritative targeted receipt demonstrates the corrected atomic fixture, and the full suite subsequently passed at the exact tested candidate.

## Receipt authentication

The following files exist with the manifested byte counts, modes, and digests:

| Receipt | Result | Bytes / mode | SHA-256 |
|---|---|---|---|
| predecessor full CI | RED, 5 failures + 1 error | 10351 / 0644 | `366f692cdb4f5879e1c766d5354cc71dd2251ce7d22a52fc0cba27a0fbf98845` |
| accepted focused gate | RED, 12/13 green | 4535 / 0644 | `c4eaf3b3fcef54e6ac9794b71186088082bd379c52ec322e8b5c037c5173e1f0` |
| targeted atomic gate | PASS, 1/1 | 670 / 0644 | `18f60942639421346dba91e2c0009d6f80d822f221e1553161ece66d81a4c0d9` |
| exact-candidate full CI | PASS, exit 0 | 29668 / 0444 | `1f3d79cd0a5bd58bcdc6d93de9ad59efa095f64013bb17c817a5758328caa0d7` |

The full-CI log independently names the exact `d3b85b9` commit/tree, clean porcelain, command, environment, no competing build, and exit trailer. It records Lake PASS (8543 jobs), GenViews PASS (189 nodes, no sorry, rung-clean), strict/views PASS (29 claims, 11 packets, 190 events, 18 organs, 189 Lean nodes), 50 control-plane tests PASS in 4206.594 seconds, quarantined N2 instrument regressions PASS, generated purity PASS, all certificate gates PASS with their negative findings preserved, `ALL GATES PASS`, and `CI_EXIT=0`. The outer preflight PATH lacked Lake; `ci/check.sh` established its own environment and Gate 0 passed. That provenance scar is retained, not concealed.

Fresh read-only checks at custody head `44480be7`:

- `./foundationctl check --strict`: PASS — 29 claims, 11 packets, 193 events, 18 organs, 189 Lean nodes
- `./foundationctl render --check`: `PROGRAM VIEWS CURRENT`
- worktree and diff check: clean
- no test, CI, or Lake process was started by this referee

## Residual risks and exclusions

1. The two focused logs are mode 0644 and therefore authenticated only by their recorded SHA-256 digests. The full-CI log is mode 0444; neither mode is an adversarial immutable store.
2. Event ordering includes self-reported `(at, id)` after Git-introduction ancestry. A malformed or future-ordered event fails closed for the transition it postdates; the cooperative-local model does not claim malicious-user authentication or an operating-system security boundary.
3. The full CI ran at the tested code commit, not at the later manifest/receipt custody head. This review verified that later commits contain only custody metadata, packet registration, and regenerated views, then ran current strict and render checks. No code drift justifies no CI rerun under the frozen manifest.
4. This review does not adjudicate the inherited fluid/domain lineage or authorize its integration. It does not review or promote any scientific packet, theorem, certificate interpretation, empirical finding, architecture rung, WIRE artifact, semantic rig, or N2 work.
5. A PASS event is evidence for a later, separately authorized control-plane transition. This referee performs no transition and leaves `OPS-CONTROL-PLANE` at `building` with exactly one `present` and zero `verified` built candidate.

## Final decision

**PASS.** No release-blocking defect was found in the exact scoped OPS causal-review replay candidate or its manifest/receipt custody chain. The code closes the exposed retroactive-history defect while retaining the live fail-closed gates and immutable artifact replay. The discarded failures remain in the ledger as useful teeth; they are not repainted green.
