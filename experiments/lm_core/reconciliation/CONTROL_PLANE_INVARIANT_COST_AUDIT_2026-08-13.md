# Foundation control-plane invariant and cost audit

**Work item:** `LMWORK-0052`

**Date:** 2026-08-13

**Status:** final read-only audit artifact with a disclosed non-green measurement; no semantic removal or implementation authority
**Decision:** preserve the epistemic spine; redesign the repeated machinery; authorize no semantic removal in this work item.

## 1. Executive finding

Foundation's control plane is expensive primarily because ordinary commands and adversarial tests repeatedly reconstruct the same global court: parse the authority closure, replay immutable event history, query Git objects and ancestry, regenerate projections, and start fresh Python processes. The long pole is not theorem compilation. The existing suite has accumulated real defensive teeth, but many teeth are mounted in a mechanism that rechecks the whole jaw for each lock.

> **The instrumented Foundation run was not green.** It completed all 191 selected tests in **1,607.110787708 seconds**, but two tests failed with the same message: `formal declaration map stale: experiments/lm_core/reconciliation/formal_map/formal_declaration_map.json`. The run is valid cost evidence and is not a passing-suite receipt. The two failures are disclosed in full below.

The failure exposed a second architectural knot rather than a theorem or validator regression. At the measurement baseline, exactly one generated JSON projection was stale; its TSV sibling was already current, and the diff changed authority metadata rather than declaration, credit, census, or rung semantics. A first repair made the map current, but the required terminal handoff event itself changed `program/events`, which is part of the formal-frontier snapshot, and made the projection stale again. The final state was reached without rewriting history: canonical `main` now cleanly braids the lawful original custody lineage and its patch-equivalent cherry-pick lineage, preserves the event's original introduction at `7ba3570`, and deterministically refreshes the map and program views. Exact clean/current main is `6e67942002fdf48a9ec123d81f93cf246f8c1b32`.

The static audit found 66 invariant families:

| Recommendation | Families | Meaning |
|---|---:|---|
| Keep | 26 | The predicate and its boundary remain load-bearing. Its implementation may still share immutable data safely. |
| Change | 37 | Preserve the predicate, but narrow its ordinary radius, index immutable inputs, or move complete replay to the forensic gate. This is not permission to weaken it. |
| Pending | 3 | Incident provenance, assertion coverage, or isolated cost evidence is insufficient for a decision. |
| Remove | **0** | No semantic removal is supported by this audit. |

The proposed destination is four gates and five durable object types:

`WorkSpec → Candidate → Review → RunReceipt → Decision`

Normal engineering should validate the affected work and fail closed to broader replay when the dependency radius is uncertain. Full historical replay remains mandatory at merge, nightly forensic validation, recovery, and the scientific execution and promotion boundaries. Generated views remain disposable projections. Negative, failed, superseded, corrected, and retracted objects remain append-only.

This report is a map for separately registered successor work. It does not change `foundationctl`, schemas, policy, tests, CI, Lean, events, evidence, scientific state, or authority semantics.

## 2. Exact audit baseline

The registration baseline moved forward from the post-convergence source snapshot only by the creditless `LMWORK-0052` registration and handoff records and regenerated program projections. The audit is explicitly rebound to:

| Binding | Value |
|---|---|
| Canonical branch | `main` |
| Commit | `adaeebeeef58fd2c9f5e37005272a60e891ea2bc` |
| Tree | `74809ccb205ad86cae1293ac985662b572352011` |
| Strict census | 30 claims; 19 packets; **989 tracked events**; 18 architecture organs; **320 Lean nodes** |
| Platform | macOS 15.6.1 / Darwin 24.6.0; Apple M1 Max; 10 logical CPUs |
| Python | **3.11.7** |
| Lean / Lake identity | Lean 4.31.0-rc1; Lake 5.0.0-src+fd00994, observed from the already prepared clean-main runtime |
| Audit worktree | `/private/tmp/foundation-lmwork-0052-audit.1kWqH2` |
| Foundation tests selected | `tests/test_foundationctl.py`, `tests/test_foundationctl_integration.py` |
| Instrumented test result | **Not green:** 191 run; two failures; zero errors; one skip |
| Post-measurement settlement | Canonical `main` `6e67942002fdf48a9ec123d81f93cf246f8c1b32`, tree `1c2160266172d8183bb1fe4e168e62176d6f16d3`; clean, strict-valid, and projection-current at 30/19/991/18/320 |

The source-only post-convergence baseline was `d38f0e8e24dad0e717f1c2aa7b6245353717bbbd`, tree `802383f29d3760fccd3265c04cb614e6ad64708d`. It had a strict census of 987 events. The two later events are the audit's own registration/handoff custody; no validator, test, policy, schema, CI, GenViews, Lean, claim, packet, evidence, or scientific source changed between those trees.

The two architectural design inputs remain:

- `docs/HERMES_FOUNDATION_RESEARCH_COLLECTIVE_DESIGN_2026-08-10.md`: Git blob `3041fdfc4fcbfa03830c1498fdc85c55e958def9`, SHA-256 `ec1f23024ebfd7bc1edf9ad65df1cc376a3cc54f17a127d2136340dad3467916`, 700 bytes.
- `docs/HERMES_PSYCHE_FOUNDATION_RESEARCH_COLLECTIVE_DESIGN_2026-08-10.md`: Git blob `9dee8e81e503dac422206a97cfe2c885e3760544`, SHA-256 `730d44af7614eff16eab415eb37f118397b491a7deb98c44ad43cc221893ab4f`, 68,221 bytes.

The machine-readable companion, `control_plane_cost_baseline.json`, carries a 62-file exact source inventory, the 989-event measurement-baseline Git-tree census, environment binding, all 66 invariant rows, the complete measurement receipt, both stale-map test failures, and the exact forward-only settlement braid. The final `/tmp` candidate is 1,759,829 bytes with SHA-256 `f7314547cd09459f9a64c8b5119a4d3721ad226c397be896869821c5970d5bba`.

## 3. Evidence and cost baseline

### 3.1 Previously completed convergence receipt

The complete post-convergence gate passed without semantic exceptions:

| Gate | Observation |
|---|---:|
| Warm Lean build | approximately 5 seconds |
| Interpreted GenViews / axiom scan | approximately 3 minutes; earlier direct measurement approximately 174 seconds |
| Foundation suite | 191 tests in 1,584.776 seconds; one skipped; all passing |
| Living Mind suite | 287 tests in 88.702 seconds; all passing |
| Strict validation | 30 claims; 19 packets; 987 events; 18 organs; 320 Lean nodes |
| Lean registry | 320 nodes: 319 proven, one allowlisted assumed; no `sorryAx`; rung checks clean |
| Negative gates | Axiom and rung mutation controls both rejected the planted defect and cleaned up |

An earlier 184-test census observed 13 adversarial integration tests creating 24 real Git fixtures, invoking `foundationctl` 89 times, performing 79 Git operations, and requesting at least 44 full strict validations. That earlier snapshot replayed 962 durable events and the same 320 Lean nodes on each full pass. One adversarial lifecycle test took approximately 184 seconds. The later suite grew to 191 tests and 989 current events.

These prior observations establish the direction and growth of the cost. The instrumented run below is the exact audit measurement.

### 3.2 Instrumented Foundation run

| Measurement | Instrumented observation |
|---|---|
| Harness JSON | `/private/tmp/foundation-test-measurement-harness/full-main-adaeebe.json` |
| Harness JSON SHA-256 / bytes | `8a8f480cc456de2a1a49a59d68a4252ba95f1066be7d15023c60d9c6f7864b5e` / **1,384,075** |
| Raw event log SHA-256 / bytes | `7c69c61d7b096d209ff52fced7ee738a35174c6b940f33bd3af0b7ed289d3b43` / **45,510,376** |
| Transcript SHA-256 / bytes / exit | `1bcbbad01c3216615886c6fa2ebe8786a9e4db198d5d94d6c2cae86d04344481` / **1,888** / **1** |
| Harness / hooks / `sitecustomize` SHA-256 | `f7b3a1310bb156e8603541b92911220c5063b3a82f8b7932ea452b5d06c66172` / `934686cedc39772d310c712f9aa0f62fd14b511f62beada63b92c0d9fe0b0f13` / `f5a1ae6eeb5d438cfdb4f9d83e106f626834a8e8fb1781e965d18523fa481f0c` |
| Started / finished UTC | `2026-08-13T23:50:42.493737Z` / `2026-08-14T00:17:29.609946Z` |
| Repository HEAD before / after | `adaeebeeef58fd2c9f5e37005272a60e891ea2bc` / same |
| Porcelain status before / after | empty / empty |
| Result | successful=`false`; run=`191`; failures=`2`; errors=`0`; skipped=`1` |
| Wall time | **1,607.110787708 seconds** |
| CPU, total / self / completed children | **1,590.427033** / **446.770319** / **1,143.656714** seconds |
| Sampled peak process-tree RSS | **1,222,688,768 bytes** |
| Peak process count / RSS samples | **3** / **11,801** |
| Subprocess spawns | **72,188** |
| Git commands | **72,036** |
| Classified `foundationctl` invocations | **153** |
| Strict validator entries | **114** |
| Literal CLI `check --strict` requests | **44**, already included in the 114 validator entries |
| Raw instrumentation events / parse errors | **72,302** / **0** |
| Per-test wall-time attribution | **99.99925220867834%** |

Top slow tests:

| Seconds | Status | Git | `foundationctl` | Strict entries | Test |
|---:|---|---:|---:|---:|---|
| 255.268 | pass | 8,906 | 14 | 4 | `test_adversarial_session_lifecycle_freeze_and_import_guards` |
| 98.243 | pass | 6,346 | 31 | 16 | `test_second_round_bypasses_fail_closed` |
| 85.263 | skipped | 3,075 | 5 | 3 | `test_living_mind_mcp_binds_execution_and_submits_journaled_queue_update` |
| 74.069 | pass | 4,858 | 21 | 13 | `test_third_round_candidate_and_transaction_edges_fail_closed` |
| 57.232 | pass | 1,943 | 0 | 4 | `test_policy_cannot_postpone_compiled_causal_boundaries` |
| 49.303 | pass | 3,333 | 15 | 8 | `test_referee_report_must_be_exactly_committed_at_head` |
| 41.230 | pass | 3,054 | 22 | 5 | `test_role_scoped_non_promoting_domain_architect_is_confined_and_revoked` |
| 37.704 | **failure** | 1,533 | 1 | 1 | `test_A30_generated_surfaces_are_byte_current` |
| 32.473 | pass | 2,337 | 10 | 6 | `test_review_bound_transition_atomically_rotates_semantic_generations` |
| 30.605 | pass | 1,122 | 0 | 0 | `test_living_mind_ledger_rejects_unmapped_or_misowned_evidence` |

Highest-volume command classes:

| Class | Exact observed counts |
|---|---|
| Executable basename | `git` 72,036; direct `foundationctl` executable 149; `python3.11` 3. The semantic classifier found 153 invocations whose argv contained `foundationctl`. |
| Git subcommands | `show` 28,813; `rev-parse` 16,460; `log` 7,375; `cat-file` 6,281; `rev-list` 4,644; `ls-tree` 3,696; `diff` 2,913; `ls-files` 647; `merge-base` 468; `clone` 26. |
| `foundationctl` subcommands | `check` 44; `session-start` 29; `render` 27; `transition` 15; `record-referee` 13; `handoff` 13; `sessions` 3; unparsed 3; `record-import` 2; `record-artifact` 2. |
| Exact argv hot spots | `git rev-parse HEAD` 4,227; `git cat-file --batch` 3,571; `git rev-parse --git-common-dir` 1,858. Commit-time `git show -s --format=%cI …` calls totaled **17,351**. |

The instrumentation observes process creation without changing argv, cwd, return code, or output capture. Per-test CPU is the delta of runner and completed-child resource usage and includes setup/test/teardown, but class/module fixtures are unattributed. Process-tree RSS is sampled at 100 ms, so shorter peaks can be missed. Shell-form argv are recorded but not classified. No explicitly supplied child environment omitted the hook. Strict counts are validator entries; literal `check --strict` is a reported subset, not an additional total.

#### 3.2.1 The two stale-map failures and the fixed-point trap

Both failures named exactly the same path and message:

1. `FormalFrontierStatusV2Tests.test_A30_generated_surfaces_are_byte_current` failed after 37.703980458 seconds, having observed 1,533 Git commands, one `foundationctl` invocation, one strict validator entry, and 1,535 subprocesses.
2. `ProgramValidationTests.test_living_mind_formal_declaration_map_is_current` failed after 17.031497583 seconds, having observed 756 Git commands and 757 subprocesses.

At `adaeebee`, sanctioned `build_formal_declaration_map.py --check` found exactly one stale artifact: `formal_declaration_map.json`. Its TSV sibling was byte-current. Regeneration produced 692 insertions and 692 deletions, all in authority metadata: the source snapshot commit/tree and repeated work-registry blob/SHA/byte bindings advanced. Declaration identities, declaration census, credit classifications, and rung mappings did not change.

The settlement then exposed a projection/currentness cycle:

| Commit | Mechanical purpose | Result |
|---|---|---|
| `1239af5e3cb10c4cd578c6fe48cbe0645a898a69` | Initial map refresh | Map current before terminal handoff |
| `6db2d02bb0183169a6b50a3548f3270acbb86306` | Required handoff event plus views | Handoff event changed `program/events`; map stale again |
| `4c09929fc6f834b8dd299ac5ab1cb8670d41c055` | Post-handoff map binding | Map current; other generated inventory advanced |
| `154995f42dde4b652c3c696726eec7563b741ec3` | Final render-only inventory | Clean fixed point on candidate branch |

The ancestry was repaired forward-only. Original commits `73cda3b… → 7ba3570…` remain, and `7ba3570` remains the lawful introduction of `program/events/20260813T234353Z-LM-CORE-RIG-handoff-54d64603e4af.json` (blob `43b52c19…`, SHA-256 `3a1c7a23…`, 1,259 bytes). Patch-equivalent cherry-picks `f448591… → 123ada9…` also remain visible. Merge commits `ad9ca41…`, `a31afe7…`, and `19ec30f…` braid both descendants; no reset, rebase, deletion, or history rewrite hid the duplication. Commits `78bb7f8…` and `6e67942…` then refreshed the formal map and deterministic program projections.

At final main, the map JSON is blob `f56a2021a376e00301af860b77da3ea90a9d5934`, SHA-256 `d2f25f466590db5e42f204c041f645f4869f7902dacdd64d48d68f4358f927b9`, 1,957,409 bytes. Formal-map check and render are current; ordinary and strict validation pass with 30 claims, 19 packets, 991 events, 18 organs, and 320 Lean nodes. This closes the currentness gap. It does **not** retroactively turn the instrumented `adaeebee` run into a passing receipt.

### 3.3 Measurement limits that remain visible

- The harness does not count semantic event/object bytes scanned inside Python. The exact baseline contains 989 tracked event JSON files totaling 1,515,878 bytes, but that static census is not equivalent to bytes reread by 114 strict entries.
- Current validators expose no coherent cache hit/miss counters. Cache hits and misses are **unknown**, not zero.
- Only one instrumented full-suite run exists. The repository/runtime was already prepared, but OS filesystem cache and validator-process cache state were not controlled; the run is neither declared cold nor a warm-variance series. It must be compared cautiously with the prior green 1,584.776-second receipt.
- The run completed with two stale-projection failures and one skip. It supports cost attribution, not a green-suite claim.
- Static structural labels such as `full_replay_high` prioritize measurement; they are not causal per-family timings.
- The audit worktree did not run a new Lean build. Lean and Lake identity came from the already prepared clean-main runtime, avoiding another dependency download on a space-constrained filesystem.
- The APFS data volume had approximately 13 GiB free and reported 99% capacity; storage pressure may affect timings and was not experimentally controlled.

## 4. What the static inventory covers

The ledger is a family-level static audit, not a proof of complete call-graph coverage. It enumerates:

- all 38 statically named top-level `validate*` / `*_errors` functions in `foundationctl`;
- major inline policy, packet, event, work, formal, session, claim, broker, and integration transaction branches;
- 16 program schema files, including seven auxiliary schemas whose production consumer status remains pending;
- all 191 Foundation tests across the two Foundation test files;
- control-plane-facing portions of 287 Living Mind tests in 18 files;
- dynamically loaded work-slot, trusted-executor, and formal-projection validators;
- the complete forensic CI gate.

It does not claim one row per `errors.append`, exhaustive command call-graph tracing, or one row per scientific mechanism assertion in the Living Mind runners. Any unmapped assertion remains pending and therefore protected from subtraction.

The 66 families split by primary concern as follows:

| Primary concern | Families |
|---|---:|
| Scientific validity | 45 |
| Repository coordination | 12 |
| Multi-agent custody | 9 |

Their current radii expose the architectural mismatch:

| Current radius | Families |
|---|---:|
| Affected item | 20 |
| Historical cohort | 17 |
| Global full replay | 20 |
| Live coordination | 3 |
| Gate-local | 4 |
| External execution | 2 |

Twenty-seven families carry a structural `full_replay_high` signal, 17 a `global_scan_medium` signal, and only 16 are classified as affected-item or live-local work. Five are intentionally expensive external gates and one auxiliary family remains unmeasured.

## 5. The wounds that remain locked

The courthouse did not grow from pure ceremony. These supplied failures map to load-bearing invariant families:

| Historical failure | Required families | Cheapest safe direction |
|---|---|---|
| A reviewed experiment used the wrong seed | `INV-WORK-COMMAND-CONFINEMENT`, `INV-EXECUTOR-REQUEST-INPUT`, `INV-CLEAN-MAIN-FIRE` | One sealed exact command/manifest consumed at a clean-main scientific fire gate. |
| A positive control was mathematically unreachable | `INV-ARCH-RUNG-CLOSURE`, `INV-CI-FORMAL-SCIENCE` | Detectability review plus must-fire control receipt before capability scoring; retain full scientific CI. |
| A review existed only in conversation | `INV-REFEREE-REPORT`, `INV-WORK-SUBMISSION-REVIEW` | A committed `Review` object binding exact candidate and report bytes. |
| Expired bookkeeping poisoned an already valid release | `INV-RELEASE-JOURNAL`, `INV-SESSION-LEASE` | Snapshot authority at transition time; keep lease expiry as coordination, not retroactive epistemic truth. |
| Formal bindings were transplantable between work items | `INV-FORMAL-PROFILE-REQUEST`, `INV-FORMAL-AUTHORITY-CHAIN` | Work-scoped content-addressed candidate/request identities and one causal authority chain. |
| Source, review, and adjudication commits named subtly different states | `INV-GIT-GRAPH`, `INV-WORK-SUBMISSION-REVIEW`, `INV-WORK-ADJUDICATION` | One exact `Candidate` identity consumed by `Review` and atomic `Decision`. |
| Generated views drifted from their sources | `INV-GENERATED-VIEWS`, `INV-FORMAL-PROJECTION` | Deterministic projections keyed by authoritative input digests, checked at merge/fire/nightly, never used as authority. |

Where no supplied historical incident exists, the inventory names a concrete mutation adversary. `INV-CLAIM-SHAPE`, `INV-CLAIM-DAG`, and `INV-WIP-LIMITS` remain recommendation-pending rather than receiving a convenient story after the fact.

## 6. Where the time is summoned

### 6.1 Global validation is a shared precondition, not a shared snapshot

`_validate_program_impl` and `validate_program` reconstruct the program closure. `validated_living_mind_command_context` obtains a warning-free strict snapshot and gates 19 command-center operations. Prospective transitions, claims, release, referee, adjudication, and formal paths then perform overlapping work again, sometimes under locks. The correct invariant is one immutable revision per authority transaction. The accidental cost is recreating the snapshot for each consumer.

The first architectural seam is therefore a content-addressed `ValidationSnapshot` bound to repository identity, exact HEAD/tree, policy/schema digests, and immutable object indexes. All consumers in one process may share it. Any mutable-ref drift, unmapped dependency, policy/schema change, malformed batch, or changed historical byte invalidates it and expands fail-closed to full replay.

### 6.2 Git truth is exact, but the same truth is repeatedly queried

Exact commit, tree, blob, SHA-256, byte count, introduction, and ancestry bindings prevent real attacks. The high-cost pattern is repeated `ls-tree`, `cat-file`, `rev-parse`, `log`, and ancestry work over identical immutable OIDs. Hot surfaces include committed-tree blob inventory, per-packet history, event introduction, evidence coverage, and formal authority reconstruction.

The measured shape is stark: 28,813 `git show` calls, 16,460 `rev-parse`, 7,375 `log`, 6,281 `cat-file`, 4,644 `rev-list`, and 3,696 `ls-tree`. Of the `show` calls, 17,351 were commit-time requests of the form `git show -s --format=%cI …`. `git rev-parse HEAD` alone appeared 4,227 times. These are exact immutable-query reuse opportunities, not arguments for weakening exact Git truth.

The safe replacement is not “trust the working tree.” It is one revision-keyed commit graph/introduction index and one OID-keyed blob inventory. A cache entry is valid only for immutable object identity; malformed batch output fails closed; mutable refs are resolved once into the pinned snapshot and never trusted thereafter.

### 6.3 Immutable history is replayed as if it were changing

Event content addressing, append-only preservation, historical roles, artifact rotations, causal latest-review selection, releases, imports, intake, and work lifecycles are all valuable. Most old rows are immutable. Normal append operations should validate the new suffix, its affected closure, and a checkpoint accumulator. Merge/nightly/recovery must compare the full Git census and replay history. No checkpoint may hide deletion, mutation, tombstone drift, or an uncertain dependency radius.

### 6.4 Generated views are projections with palace-sized rent

`Tools/GenViews.lean` imports the Lean environment, scans `NodeMeta`, runs transitive axiom collection and rung dependency closure, and emits deterministic registries. CI currently interprets it with `lake env lean --run Tools/GenViews.lean`, although `lakefile.toml` already declares a `gen_views` executable target. Formal and program rendering also recompute overlapping projections.

The first GenViews successor should be mechanical: invoke the compiled target; key any cache by exact Lean toolchain, Lake manifest, Foundation `.olean` closure, GenViews source, allowlist, and registry inputs; compare generated bytes; then run the existing `sorryAx` and cross-rung negative mutations on both paths. This is a speed seam, not a theorem seam.

The formal declaration map adds a related but distinct projection problem. Because its source snapshot includes `program/events`, the required handoff event after a map refresh invalidates the map, and the later map refresh can invalidate broader generated inventory. The observed settlement required four commits to reach a clean fixed point. A successor must either preserve that explicit terminal refresh or redesign the projection boundary under shadow equivalence; disabling currentness is not an admissible repair.

### 6.5 The integration tests repeatedly rebuild the courthouse

The integration fixture clones Git, overlays the control closure, commits it, renders, and strict-validates before returning each scenario repository. Some tests create several repositories. Fresh subprocesses discard in-memory caches, while serial `unittest` and captured subprocess output make healthy progress resemble a hang.

Across the instrumented suite, Git was asked to clone 26 times, commit 133 times, and add 180 times. The suite invoked `foundationctl` 153 times and entered strict validation 114 times. Those counts include real boundary behavior worth retaining, but their scale shows that fixture construction and global validation are being multiplied together.

Keep real Git and subprocess tests for CLI parsing, introductions, ancestry, role history, locks, sessions, leases, atomic publication, crash recovery, worktree behavior, MCP/broker boundaries, and on-disk receipts. Move pure record/schema/binding mutation matrices into process against an immutable parsed fixture. Prepare and strictly validate one baseline per job, then clone isolated writable scenarios from that exact commit/tree.

## 7. Four gates

| Gate | Required control | Ordinary radius | Complete replay |
|---|---|---|---|
| Ordinary engineering | Scoped `WorkSpec`, exact `Candidate`, focused tests, scoped fresh `Review` for consequential changes | Changed objects, affected work/dependency/correction closure, local coordination authority | Merge to `main`, nightly forensic run, recovery, or fail-closed expansion |
| Preregistration | Frozen protocol with controls, stop rules, detectability, and claim ceiling; fresh contract `Review` | Exact WorkSpec/protocol candidate and predecessor/correction closure | On preregistration acceptance and before admitting a scientific execution manifest |
| Scientific execution | Accepted preregistration, reviewed rig, clean `main`, sealed manifest, separate executor, immutable raw `RunReceipt` | Exact prereg/rig/manifest/input/output custody chain | Always immediately before fire and when admitting the receipt |
| Promotion / credit | Independent result `Review`; explicit scoped `Decision`; preserved negative and supersession edges | Exact claim, Candidate, RunReceipt, Reviews, and correction/retraction closure | Always for capability, credit, rung, packet, or integration promotion |

“Affected” is fail-closed. Unknown dependency expansion, ambiguous Git introduction, schema/policy mutation, global uniqueness, historical-byte mutation, authority-boundary change, or snapshot drift triggers full replay. The fast gate never authorizes scientific execution, promotion, or credit.

## 8. Five durable objects

| Object | Minimal durable identity | Existing repetition it may absorb |
|---|---|---|
| `WorkSpec` | Stable work ID/generation, gate, question, scope, dependencies, controls, roles, exact commands, claim ceiling | Registration, protocol intent, handoff contract, coordination request |
| `Candidate` | Exact commit/tree, changed paths, content inventory, producing execution/context, focused test receipts | Repeated artifact commit/blob/SHA/byte declarations derivable from one inventory |
| `Review` | Exact target object ID/digest, independent reviewer identity/role, attack record, verdict, punches, committed report bytes | Multiple review dialects expressing the same custody law |
| `RunReceipt` | Sealed command/manifest, executor, environment, inputs, raw outputs, exit/resource limits, hashes | Scientific execution and raw artifact receipts without granting credit |
| `Decision` | Exact inputs and latest applicable Reviews, disposition, narrowed scope, integration/credit effects | Adjudication and promotion state transitions |

The arrows in `WorkSpec → Candidate → Review → RunReceipt → Decision` are causal envelopes, not a requirement for exactly one object of each type. A Review may target a WorkSpec, Candidate, or RunReceipt. Ordinary engineering must not fabricate a RunReceipt. Only a Decision changes accepted scope, integration, or credit. Transitions remain atomic and append-only.

## 9. Invariant disposition index

The machine companion contains every row's predicate, concern, incident/adversary, producer and consumer enforcement, current radius, structural cost signal, cheapest preserving mechanism, invalidation boundary, positive control, negative mutation corpus, and recommendation. This index makes the human decision surface explicit.

### Keep (26)

`INV-JSON-STRICT`, `INV-POLICY-TRANSITIONS`, `INV-CLAIM-CERTS`, `INV-PACKET-PREREQUISITE`, `INV-PACKET-ROLE-SEPARATION`, `INV-TRANSITION-EVIDENCE-TYPE`, `INV-ARTIFACT-GATE`, `INV-REFEREE-REPORT`, `INV-REFEREE-RECEIPTS`, `INV-ARCH-AUTONOMY`, `INV-ARCH-RUNG-CLOSURE`, `INV-IMPORT-REQUEST`, `INV-EVIDENCE-CHRONOLOGY`, `INV-WORK-COMMAND-CONFINEMENT`, `INV-WORK-SUBMISSION-REVIEW`, `INV-WORK-ADJUDICATION`, `INV-FORMAL-PROFILE-REQUEST`, `INV-FORMAL-AUTHORITY-CHAIN`, `INV-OPERATION-RECOVERY`, `INV-MCP-BROKER-TRUST-SURFACE`, `INV-PATH-PATCH-SAFETY`, `INV-CLEAN-MAIN-FIRE`, `INV-EXECUTOR-REQUEST-INPUT`, `INV-EXECUTOR-CONTAINMENT`, `INV-EXECUTOR-OUTPUT-RECEIPT`, `INV-CI-FORMAL-SCIENCE`.

“Keep” includes the exact scientific and custody boundary. It does not require global replay on an unrelated source read when the boundary can consume a verified exact snapshot.

### Change mechanism or ordinary radius; preserve predicate (37)

`INV-SCHEMA-SUBSET`, `INV-VALIDATION-SNAPSHOT`, `INV-GIT-GRAPH`, `INV-GIT-OBJECT-BATCH`, `INV-CUTOVER-LEGACY`, `INV-CLAIM-LEAN`, `INV-CLAIM-EVIDENCE-PATH`, `INV-PACKET-SHAPE`, `INV-PACKET-WRITE-SCOPE`, `INV-PACKET-LIFECYCLE`, `INV-TRANSITION-LATEST-CAUSAL-REVIEW`, `INV-ARTIFACT-IDENTITY`, `INV-ARTIFACT-REVIEW-COHORT`, `INV-ARTIFACT-STATUS-REPLAY`, `INV-EVENT-CONTENT-ADDRESS`, `INV-EVENT-INTRODUCTION`, `INV-EVENT-HISTORICAL-ROLE`, `INV-EVENT-APPEND-ONLY`, `INV-MINE-IMPORT`, `INV-ARCH-IDENTITY`, `INV-ARCH-TOPOLOGY-TIME`, `INV-IMPORT-BUNDLE`, `INV-IMPORT-GIT-PROOF`, `INV-EVIDENCE-CREDITLESS-MAP`, `INV-INTAKE-CREDITLESS`, `INV-INTAKE-EVENT-BIJECTION`, `INV-WORK-REGISTRY`, `INV-WORK-SCHEDULER`, `INV-WORK-CONTEXT-AUTHORITY`, `INV-FORMAL-RELEASE-CUTOVER`, `INV-FORMAL-PROJECTION`, `INV-SESSION-LEASE`, `INV-WORK-CLAIM`, `INV-RELEASE-JOURNAL`, `INV-GENERATED-VIEWS`, `INV-AUX-ROOT-REGISTRY`, `INV-INTEGRATION-TRANSACTION`.

The recurring mechanism is exact immutable indexing plus affected-closure validation, with complete replay retained at forensic and scientific boundaries. A change is admissible only after old/new shadow verdict equivalence over the existing mutation corpus and newly mapped incident controls.

### Pending (3)

- `INV-CLAIM-SHAPE`: preserve while isolating historical provenance and a precise negative corpus.
- `INV-CLAIM-DAG`: preserve while adding isolated missing-node and cycle controls and confirming its true cost.
- `INV-WIP-LIMITS`: preserve until the historical threat and concurrency counter semantics are independently reviewed.

### Remove (0)

No invariant family is authorized for removal. Any assertion not mapped at family level is also pending, not implicitly removable.

## 10. Separately registered successor slices

Each slice below requires its own WorkSpec, exact baseline, focused tests, fresh review, rollback, and full forensic comparison. No slice may quietly inherit implementation authority from this audit.

1. **Measurement and heartbeat.** Add per-gate/per-test timing, child-process counters, visible progress, stable machine receipts, and declared cold/warm cache state. No validation semantics change.
2. **Compiled GenViews and projection de-duplication.** Use the existing compiled executable target, exact cache keys, and byte-identical output. Run axiom/rung negative controls on cold and cached paths.
3. **Prepared immutable fixture baseline.** Build, render, and strict-validate the fixture once per job; bind exact overlay inventory and commit/tree; create isolated writable scenario clones. Preserve a test of baseline construction itself.
4. **Integration-test topology.** Classify every scenario as process, Git-history, atomic-recovery, or pure-validator boundary. Move only pure mutations in-process; retain representative positive and negative real-boundary tests.
5. **Immutable validation snapshot and Git batching.** Resolve one exact revision; batch commit/path/blob/introduction/ancestry queries; cache only immutable OIDs; invalidate fail-closed on drift or malformed batches. Produce byte/verdict equivalence receipts before changing call sites.
6. **Affected-object validators in shadow mode.** Run targeted and old global validators together. Unknown dependency radii expand to global. Investigate every disagreement as a safety defect; do not delete the old path in the introducing slice.
7. **Five-object compatibility layer.** Introduce WorkSpec, Candidate, Review, RunReceipt, and Decision as a compatibility representation over existing durable events. Prove exact round trips and custody bindings before any producer switches.
8. **Retire accidental coordination constraints last.** Only after bounded shadow operation and fresh adjudication may a later work item demote redundant global view freshness, session-expiry epistemics, repeated field copying, or unrelated ledger replay. Preserve the mapped invariant and full forensic gate.
9. **Fast/full CI split and isolated sharding.** Publish one aggregate receipt naming every shard. A missing shard is failure. Fast CI is a development aid only; merge/release/scientific boundaries retain the complete forensic gate.

The ordering is deliberate: measure → make byte-identical mechanical changes → reshape test fixtures → share immutable truth → shadow targeted validators → introduce the durable model → subtract only with evidence. Never delete an old invariant in the same slice that introduces its proposed replacement.

## 11. Acceptance and rollback law for successors

Every optimization must satisfy all of the following:

- old and new paths bind the same exact commit/tree and authoritative object bytes;
- every existing positive control still passes and every mapped adversarial mutation is rejected with an equivalent class and no weaker transition effect;
- unknown, malformed, ambiguous, mutable, or partially observed state expands to full replay or fails closed;
- caches are keyed by immutable identities and have an explicit invalidation boundary;
- process-boundary, Git-history, lock, atomicity, recovery, and executor failures retain real-boundary tests;
- generated bytes are identical and generated views remain non-authoritative;
- the full forensic gate remains complete at merge, nightly, recovery, release, scientific fire, and promotion as applicable;
- failed comparisons, cache mismatches, negative results, and abandoned implementations are preserved append-only;
- rollback is removal of the new optimization path, never rewriting the evidence that exposed its failure.

Latency targets must be registered only after the instrumented baseline is complete. A speed target must never be converted into permission to skip an authority boundary.

## 12. Open audit gaps

The following remain named work, not silent assumptions:

- a green instrumented Foundation-suite receipt at the final integrated audit baseline; the present run has two fully disclosed stale-map failures;
- assertion-by-assertion branch and complete command call-graph coverage;
- isolated cost attribution to individual invariant families;
- historical provenance and explicit negative controls for the three pending families;
- production consumer status of auxiliary root/search/report schemas;
- event/object bytes-scanned telemetry and meaningful cache hit/miss counters;
- repeatable declared-cold and warm variance with controlled cache declarations; the single completed run is neither;
- a shadow validator and a disagreement corpus;
- proof that a five-object compatibility representation round-trips every applicable existing authority object without custody loss.

No open gap weakens a current check. It blocks subtraction until closed.

## 13. Audit disposition

The evidence supports the following creditless design disposition:

1. Accept the four-gate/five-object target as a direction for separately registered design and implementation work.
2. Accept timing visibility, compiled GenViews, projection de-duplication, and prepared-fixture reuse as the first candidate seams because they can be evaluated by byte/result equivalence without changing scientific meaning.
3. Require immutable snapshot/index work before affected-object validation.
4. Require bounded old/new shadow operation before any old validator is retired or demoted.
5. Preserve all 66 known families; treat 37 as mechanism/radius redesign candidates, 26 as explicit keeps, three as pending, and zero as removable.

The instrumented receipt does **not** satisfy a passing-suite acceptance condition, and it does not establish controlled cold/warm variance. The later forward-only settlement shows that the two failures were one metadata-only stale projection and leaves canonical `main` clean/current at `6e67942`. A fresh green *instrumented* full-suite run remains external to this artifact. That gap blocks any claim that the audit has earned semantic subtraction; it does not erase the exact 72,188-process cost observation.

This audit grants no theorem, experiment, evidence, validation, integration, capability, packet, rung, promotion, or scientific credit. It authorizes no code change, semantic repair, deletion, bypass, scientific execution, or later merge. Those require new exact WorkSpecs and fresh review.

The target is subtraction with teeth: stop summoning the whole courthouse to inspect one lock, while keeping every wound that taught us to build the lock in the first place.
