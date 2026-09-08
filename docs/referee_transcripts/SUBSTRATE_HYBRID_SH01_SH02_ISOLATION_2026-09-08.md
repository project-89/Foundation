# SH-01 / SH-02 source adoption and isolation review — 2026-09-08

## Verdict and authority

**PASS-with-punches for the exact v3 candidate below.** This is an independent, FATAL-capable source-adoption and engineering review by `fresh-runtime-referee` (provider `openai`), not native scientific, Work, hypothesis, or capability adjudication. The mandatory standard, “a review that finds nothing is a FAILED review,” was applied through concrete adversarial checks; the punches and trust ceilings below remain part of the verdict. No defect was invented to satisfy that standard.

The original scientific review was scoped PASS with substantive limits, but its original release outcome was **FAIL**. The v1 and v2 red histories and original FAIL report remain immutable. The user subsequently authorized the narrow self-test isolation repair and a fresh one-shot v3 review. This PASS does not rewrite either earlier outcome or authorize retries.

Canonical main was actually cut over to the green v3 candidate before this report was written. This report is a separately authorized, non-gated, post-cutover archive on the non-main owner branch. It is not a new review candidate, a second source cutover, or a referee receipt falsely bound to a report absent from the reviewed candidate.

## Exact identities and unchanged proof scope

| Item | Exact identity |
| --- | --- |
| Reviewed v3 commit | `caf65b788a48793d7f19ae49d6ceee2e712447e3` |
| Reviewed v3 tree | `60f4a149220ede73d0c313cdee46000f1df1fa68` |
| Expected pre-cutover main | `547c46d8e7777822f5dff88f9a932fda40ac6f16` |
| Engineering source commit before projection regeneration | `6dc034e9522044dff93b8cf35257db05b4c07e9d` |
| Engineering comparison base, original failure-archive closeout | `9a3c1e13e268badf82a24835c8d62673590bf715` |
| SH-01 owner SHA256, 1721 lines | `a5b4a758e8dad4f36dea338ed910249a9f7e679693784ac87a0f3ee897c4ead1` |
| SH-02 owner SHA256, 456 lines | `0a2c048c3efac75dc5f796314f8d5fa5c32448afec40b0e4d2b315f36f9ae90b` |
| Registry wrapper SHA256 | `d62fab5175ff70cf6aa019e23425201a4daceace05725d2cabc852aa87691fe0` |
| `Foundation.lean` SHA256 | `bc0751ad84aa9389d6b069afb7253b9fb7a678d2aac61188b9c21d6a27574f92` |

The owners are `Foundation/Rung0_Substrate/BoundedLocalAssociationLearning.lean` and `Foundation/Rung0_Substrate/ObservedSuccessorAssociationLearning.lean`; the wrapper is `Foundation/Rung0_Substrate/SubstrateHybridLearningRegistry.lean`. Their bytes, the umbrella import, and the authoring evidence did not change during the engineering isolation repair or its regeneration. The production observer, controller, CI scripts, audit predicates, and historical scientific acceptance boundaries were also unchanged by this repair.

The review followed the repository instruction load order and `docs/REVIEW_GATE_PROTOCOL.md`. The original scientific attack read the bundle and integration documents, all nine SH-01 and seven SH-02 obligation groups, both complete Lean owners, and the original and additive audit implementations. The engineering recheck read `HARNESS_ISOLATION.md`, the exact test and scope deltas, generated projection deltas, and machine custody. No CLOSED authoring driver was restarted.

## Preserved red history and authority scars

The original report, `docs/referee_transcripts/SUBSTRATE_HYBRID_SH01_SH02_BUNDLE_2026-09-08.md`, remains byte-identical: SHA256 `166dd84d76e0ab7673fa24d0bc365e311843505fb8e7c42d75ccb6f1a258c2b9`, Git blob `fdf997e7edaf0bf7bc67bd163924db11c9b5284b`. It was archived in report-only commit `304340d4cd8fc79f4ef86ba68bc85a708bb6152e`, followed by archival closure `9a3c1e13e268badf82a24835c8d62673590bf715`.

- **V1 / F1, RED:** candidate `54b4a771adab44b02c0d858c2ebfa7d27791abc3`, tree `16e75d1e6d5043e73fd959585ffc3f821e158d4c`. The positive suite really returned exit 1; ten Living Mind errors exposed stale umbrella fingerprints in four live opaque-audit custody manifests. Earlier successful Lean, GenViews, and Foundation checks did not override that failure. The authorized correction forward-rebound four manifests and two fixed-hash tests: 24 literal lines, no assertion, control-flow, ownership, or allowlist weakening. The independent corrected-delta check authenticated all 121 source bindings and the 12 corresponding generated inventory blob/SHA fields. F1 was closed narrowly.
- **V2 / F2, RED:** corrected candidate `69d92e59ac46b3c0959375f22305af106bc1bc6e`, tree `25c95b1667f097de470f71dc591667b3d104e598`. The unchanged drift self-test wrote an untracked fixture into the checkout watched by the outer release guard. The guard correctly aborted. The attested positive `exit_status` is **null**, because no completed suite result was returned; the outer controller exited **1**. There was no completed Living Mind suite and no negative or rung-negative invocation. The same test's later tracked-registry mutation was found by source diagnosis, not falsely reported as observed execution in v2.
- At that point the authorized correction/recheck budget was exhausted; overall FAIL was archived. V3 followed new explicit user authorization for the engineering repair. It was not a v1/v2 retry or a scientific authoring budget reset.

The first integrator lease, `20260908T054047Z-codex-sol-e6ab6b76`, had its closure refused because an inherited author event lay outside its lease. No successful handoff is claimed. The owner shortened it using the public renewal API; it expired with no handoff event. The subsequent correctly scoped integrator lease `20260908T065417Z-codex-sol-8c1c6bf0` genuinely closed FAILED after v2, in event-only commit `a33feccef3e9addbc103a788738e1f2fa67f812b`. Later success does not erase this distinction.

| Preserved object | V1 SHA256 | V2 SHA256 |
| --- | --- | --- |
| Attestation | `0cd8343165dd58d7caa3bbeffa5b60a9fc9ae1764ef9ac5f776fbc5fe4f00ecf` | `67eabe2c4a8a8b76e7d6ae95d52fe096c475845257e6d01cfb5a308d5acc6979` |
| Each matching by-review / by-candidate fuse | `174171f1ff02919d8cda45657edd8d77970d0694827c71bd02b9c8fa77113cc2` | `d647c65209218b78773d5768cb09587442849ad476d2fc7361a680890e44363c` |
| Positive raw log | `27a94669f24c1bad71e9155c58d3961102196bc34be3f0b14c89c895b382182e` | `c6ef701c7ddcac6da3b179e77de5ccd20eb37d9b17a2f91e942169c16a5eaf12` |

The v2 partial raw-log hash is an independently observed binding, not a nonexistent completed SuiteResult binding. Both old fuses still say `retry_authorized=false`; both old attestations remain red and ineligible, and neither has a cutover receipt. Old evidence was reauthenticated, not edited or deleted.

## Engineering attack: isolation without weakening the observer

The only changed executable behavior in the engineering delta is in `experiments/lm_core/tests/test_control_plane_measurement.py`, now SHA256 `35ecc40d1a10fa18aebef63aca618ba55e76842c20f6418e182177b4d411d507`, Git blob `638052f38a4e789422f014889c8b1701ccc84fb2`. The production `measure_gate.py` remains SHA256 `9539b830377e175de6ad92f2df4b93d0db2ed11d7165eada50f82a5b1a8b9dc1`; `ci/review_gate.py` remains SHA256 `35a29e72364295af725eb7d2ae8a8d05e646e5b883a44decc59bd255314f913b`.

The initial empty, history-free fixture was a real failed preparation: two controls failed mandatory audit-binding preparation before reaching the child/receipt assertions. The output-directory control passed. This failure was disclosed in the committed isolation note. It was not a release invocation and consumed no review fuse. The refinement did not bypass audit binding: it supplied the historical lineage required by the unchanged production verifier.

Concrete checks and punches:

1. **The target and the actual child working directory both matter.** The optional repository argument is forwarded consistently through `gate_argv`, `run_command`, and `run_gate` into both `--repo` and subprocess `cwd`; existing callers retain `repo=REPO`. Merely changing the argument would leave the observer's child in the watched checkout. The new positive control checks the child's actual reported cwd, exact root-binding byte count/SHA/relation and absence of persisted raw value, before/after fixture HEAD, clean precondition, and valid instrumentation. No previous test method was removed.
2. **The deliberate mutations are now fixture-local.** `new_repository` creates an external temporary repository, rejects a resolved descendant of the source checkout, and uses its own Git directory, index, and working files. Both original drift assertion sets remain text-identical: the child succeeds, while instrumentation becomes invalid and the relevant tracked-status or file-byte identity predicate becomes false. The untracked marker and registry append target that fixture. The output-directory rejection assertions, including the child-not-run sentinel, also remain intact; the sentinel is fixture-local.
3. **Real audit history is preserved, not mocked.** The shared, no-checkout clone uses a seven-path sparse checkout containing the registry, cost baseline, invariant-cost audit, native work registry, and three historical audit events. The unchanged audit-binding verifier can resolve genuine introduction commits and distinct submission/review/adjudication roles. I checked those introductions at `7f9a04070821a9c5efc0485ea67b740112e49fbb`, `e78ed4acbb5564278932ff97167a97328b1d3a8b`, and `9d339e07afb9cda36636bff0b04de9f80000e402`. The fixture does not rewrite the source index/refs or register another source worktree; its sparse-checkout and detached-checkout commands disable hooks and automatic GC.
4. **Punch: shared object alternates are a dependency, not a security sandbox.** The clone owns its mutable checkout/index, but reads historical objects through the source object store. This is cooperative isolation, not OS-enforced protection against arbitrary hostile test code and not an independent archival clone. Missing/pruned source objects can make preparation fail closed. The PASS is for this bounded self-test behavior.
5. **Punch: sparse “clean” does not mean a fully materialized checkout.** The fixture intentionally materializes the audited inputs and mutation targets. The checks cover the specified untracked marker and registry-byte drift; they are not a universal filesystem noninterference theorem.

These checks close F2 by relocating the self-test's mutations, not by weakening or disabling the outer identity guard. The later actual v3 run is the decisive compositional evidence: the self-test's deliberate inner failure and the outer release checkout's successful identity checks coexist.

## Preparation, projections, and exact readiness

Preparation evidence is separated by provenance:

- The initial three focused tests passing in 1.894 seconds is an owner-observed result recorded in `HARNESS_ISOLATION.md`, not a separately authenticated raw receipt.
- The owner reported 38/38 measurement tests in 30.553 seconds at `6dc034e9`, with identical before/after HEAD, tree, index, status, and nine named source/report hashes; the owner also reported 77/77 opaque tests in 1.345 seconds. These were direct terminal outputs, subsequently summarized in the committed owner handoff. No standalone raw-log files or hashes exist for those separate runs, so I do not present them as byte-authenticated standalone receipts.
- I independently read and hashed the full owner Living Mind preparation log: 730 tests passed in 385.355 seconds, nested sealed 44 passed in 23.948 seconds, 1374 bytes, SHA256 `834fbe71be4b654a618b891fe15581ff1dd49610a1a3692a94b07f52daf9a09d`. Its path is `/var/folders/bd/gbspsd8d20s2gn96lh9jl_2m0000gn/T/foundation-sh-isolation-owner-lm-o3hbe9jx/living-mind-tests.log`. The owner's unchanged `run_streamed` wrapper exit 0 / 386.198321 seconds and clean before/after identity are owner-reported wrapper observations. The log's “MAIN CUTOVER PASS” line belongs to a unit-test fixture, not canonical main.
- Separately and independently, the authenticated v3 sealed Living Mind per-test report contains all 38 measurement tests and all 77 opaque-audit tests as successful rows. This is actual release-run evidence for those subsets, not an extrapolation from the owner's focused commands.

Before regeneration the bounded delta comprised the test file, isolation documentation, packet write scope, and scope-handoff event. The packet added five concrete scope paths without removals: the changed test, this new report, the two historical failure/archive handoff events, and the new scope-handoff event. Existing roles, stages, artifacts, claim relations, and acceptance policy did not change. The packet remains proposed/formal; the native hypothesis remains open.

The `6dc034e9` to `caf65b78` regeneration changed four generated files only. The formal map changed 724 authority commit references plus its source snapshot commit/tree; the inventory changed 1384 mirrored references plus the test's byte/blob/SHA fields. Program graph and status event counts changed from 1932 to 1935. No theorem, credit, scientific status, claim, rung, or node-count promotion occurred; there are still 539 nodes.

Exact readiness is SHA256 `58e875daaa15e474699104f066477314e3570eadca1062921e95cf7bea6131ff`, in the common review-control store at `readiness/FND-LEAN-MIND-BRIDGES.caf65b788a48793d7f19ae49d6ceee2e712447e3.json`. I authenticated all seven invocation-1 exit-0 checks and their raw log length/hash bindings, exact clean candidate/tree identities, runtime/controller binding, and scope/changed-path bindings. There were no blockers:

- program-strict: 31 claims, 21 packets, 1935 events, 18 organs, 539 nodes;
- program-views: current;
- formal-map: current, 539 rows, 488 proven plus zero assumed claim-orphaned declarations, zero inferred rung mappings;
- research-hypotheses: 41 valid;
- research-backlog: 52 valid;
- living-mind-status: current;
- research-intake: six tests passed.

The write-scope SHA256 is `3b9b8e11bd8c214932b2c4014d0619dc520b119deb6f85046fdad6d2fd2f606d`; changed-path binding is `8bfd33ec415d634cc5f4f582ca98385118d425e56b49029cca5b750f6c78ec88`. Green owner readiness was necessary preparation, not a substitute for the independent fused gate.

## Actual v3 fused release and custody

I invoked `foundationctl review-run` exactly once with review ID `sh01-sh02-source-adoption-20260908-v3`, the candidate/tree and expected main above, packet `FND-LEAN-MIND-BRIDGES`, owner role `integrator`, this reserved report path, and the isolated cache source `/Users/parzival/workspace/foundation-substrate-hybrid-roadmap`. No simultaneous referee compiler, direct CI suite, or retry was run.

The attestation interval is `2026-09-08T16:19:30.011533+00:00` through `2026-09-08T17:34:01.534663+00:00`. The outer invocation exited **0**. The immutable attestation says **green**, error null, cutover eligible true. Every suite has invocation count **1** and exit status **0**:

| Suite | Elapsed seconds | Raw log bytes | SHA256 |
| --- | ---: | ---: | --- |
| positive | 2963.055614 | 153143 | `4eccf5b5c5d01b1e851aee40ab2ec3f46c41461ed9918f7d24ae571bd51eabfb` |
| negative | 698.038761 | 669 | `ef07a05150ad68d2cd68a35c5261b91612ad263b81b81be8907c347bb527c250` |
| rung-negative | 675.396150 | 653 | `45ab0a6afd3dcebd212430f51656e300377661cf0f39906ba712a6a14e8990fd` |

Run root: `/var/folders/bd/gbspsd8d20s2gn96lh9jl_2m0000gn/T/foundation-review-sh01-sh02-source-adoption-20260908-v3.38x828ra`. Logs are `logs/suite-positive.log`, `logs/suite-negative.log`, and `logs/suite-rung-negative.log`. All raw bytes/hashes, commands, and before/after clean detached candidate/tree identities were authenticated against the attestation.

Attestation SHA256: `2d7df69385f6b10cc5007324343a11c4c5207ea4a282c8af6df3e2380d21a3f5`. Both identical v3 fuse files, by review and by candidate, have SHA256 `7e0116cbc466ff2f32d726b0ab539db4898ddeb31d5fe0a6605822758bb806bb`; the embedded fuse matches and `retry_authorized=false`. These and the cutover/readiness records are under `/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/foundation/.git/foundation-review-control-v1`.

The controller used the pinned parent certification runtime, Python 3.11.7, whose executable SHA256 is `6999015a1fc8a43b8fe5381135cd1b49b0349a77b9717fae9f92d58fd662a8ab`. Copy-on-write cache verification bound 152160 regular files, 4013 directories, and three symlinks: matching bytes/targets and distinct regular-file inodes, manifest SHA256 `e8a773d98c16c61885ff43fd073eb18c0f0d84524067294a834a3ad1ee030391`. The exit-0 cache preflight log was 161 bytes, SHA256 `0a9d220e22d72809063b58447e81edf2450d99de50626f4ad71991524c6ce2da`. No plain cache copy or Mathlib rebuild was introduced.

The positive result includes the integrated 8712-job Foundation build and compiled GenViews at 539 nodes: no sorry/offlist basis and no cross-rung leak. All 21 sealed positive telemetry gate receipts report exit 0, valid instrumentation, and successful applicable HEAD/tree/status/file-byte identity predicates.

Sealed census, independently authenticated:

- `telemetry-vault/foundation-tests.json`: 219 tests, **218 successes plus one skip**, zero failures/errors; SHA256 `09a03ba008c7ec949317f63c254eb0b04a8a3c8a9257df60675a88a2b5377dab`. The optional MCP skip is `test_foundationctl_integration.ControlPlaneIntegrationTests.test_living_mind_mcp_binds_execution_and_submits_journaled_queue_update`. It was not executed and is not counted as a pass.
- `telemetry-vault/living-mind-tests.json`: 730 tests, **730 successes**, zero failures/errors/skips; SHA256 `c46111dff56bceb8eee9c34538e0edfd058ef8ae487ad544939bf9fc29c174ab`. Printed unittest time was 442.921 seconds; the sealed parent report elapsed 443.9160965 seconds and observer relay 444.11504829197656 seconds. These are different measurement boundaries, not conflicting counts. Its nested 44-test run is not an additional 44 tests in the 730 census.
- The explicit-repository binding, output-directory rejection, and deliberate repository-drift tests all succeeded inside that sealed 730-test run; all 38 measurement and all 77 opaque-audit subset rows succeeded.
- The N2 six-test check and generated-purity check passed. The controller removed its disposable positive and hostile worktrees after green; machine logs and telemetry remain in custody. Old failed-run evidence was not cleaned away.

The hostile suites rejected the actual intended faults, not merely an unspecified failing command:

> GATE FAIL: proven node Foundation.NegTest.fake_proven has a non-allowlisted basis (sorry=true, offlist=true); axioms=[sorryAx]

The analyzer reported one axiom violation and zero rung leaks.

> RUNG LEAK: node Foundation.RungNegTest.leaky (rung0) depends on Foundation.Rung2.bravais_rank_bound (rung2>0)

The analyzer reported zero axiom violations and one rung leak.

**Retained hostile-harness punch:** the inherited scripts accept nonzero analyzer exit and suppress individual cleanup build/GenViews failures with `|| true`. They are unchanged and outside this repair. For this actual run I can authenticate the exact intended rejection diagnostics and the controller's post-suite clean Git identity. I cannot separately claim audited cleanup subprocess exit codes, or a general guarantee that the scripts discriminate arbitrary analyzer crashes from intended rejection. The injected-fault analysis and subsequent cleanup regeneration within each script are parts of its one invocation, not fuse retries.

## Scientific punches and continuing trust ceilings

The engineering PASS does not enlarge the original finite mathematical result:

- SH-01 uses the actual finite uniform-word polynomial/floor sampler, independent hold bits and six-step reset law. Concentration and fresh-readout risk are derived, not supplied as an equilibrium-success surrogate. My original exhaustive integer diagnostic covered all 131073 arguments in the bounded interval and 524296 strict-boundary checks, with no bound violation; maximum ordered intermediate width was 239 bits below the stated 240-bit bound. This diagnostic supports the attack but is not an additional Lean theorem or runtime realization.
- Not every history improves. A real positive-mass harmful history from zero writes tick -32768 under the attacked endpoint choices and raises actual error from 0.5 to approximately 0.6205459833; all-hold histories are inert. These are compatible with a high-probability good event, but defeat any reading of the result as all-history improvement.
- SH-02 updater/readout interfaces accept observations, memory and random words, not the private task map. The external controlled, noiseless exposure still supplies the task-dependent successor observations and fixed addresses. Task-free update interfaces do not make exposure generation task-free.
- Sequential composition is an all-path state identity for one write per coordinate from zero, with the other cell untouched. It is not a theorem about repeated continual updates. **15/16 is the probability of acquiring an improving state, not prediction accuracy; the guaranteed error decrease is 1/2048.**
- “Held out” means the opposite polarity of a fixed binary code, not an unseen address/edge. An unexposed address remains untouched and cannot distinguish task maps that agree on the observations. A one-sided temporal-port swap can be destructive; covariant swapping of both ports/storage is different. Self-loop cases are inert, and noninjective maps do not supply a unique inverse.
- The shuffled control proves zero mean signed write, not chance-level nonlinear risk. The excessive-step control establishes positive probability of violating the coupling bound, not that every large update worsens risk.
- The reciprocal, nonnegative six-oscillator coupling and ordered quarter-energy/local-write bounds are finite-model physical/resource statements. SH-02 accounts for two episodes with 393216 steps, 65536 resets, 6684672 fair bits and four external observations; a query uses six steps and 102 bits. These are conditional mathematical accounting claims, not compiled hardware, continuum physics, or measured energy guarantees.
- The joint audit counted 304 SH-01 plus 76 SH-02 theorem declarations, including generated helpers. Its ownership/private-helper coverage, rejection of new owned axioms, and transitive allowlist `{propext, Classical.choice, Quot.sound}` were independently checked, with forbidden count zero. The original SH-02 audit call 004 remains exit 124. The additive single-pass corrective call 005 passed in 244.416071 seconds under the same original 5400-second / 48-call / 300-second-per-call budget, `new_attempt=false`; it did not reset or hide the timed-out call. Original and repaired audit coverage predicates remained equivalent. None of that audit logic or evidence changed in v3.

Two bounded rung0 formal-map nodes were adopted; they remain creditless and do not create a durable native Work relation. `LMHYP-0041` remains open and the packet proposed. No SH-03 physical routing, continual learning, hardware/runtime engine, transformer benefit, or mind-capability realization is claimed. Formal proof, native evidence acceptance, hypothesis adjudication, and capability acceptance remain separate.

## Actual cutover and archival boundary

The root integrator, not this referee, performed the guarded cutover at **2026-09-08T17:35:11.328127+00:00**. I authenticated the receipt binding old main `547c46d8e7777822f5dff88f9a932fda40ac6f16` to new main `caf65b788a48793d7f19ae49d6ceee2e712447e3` / tree `60f4a149220ede73d0c313cdee46000f1df1fa68`, the green readiness, and the three exact one-shot suite invocations. Cutover receipt SHA256: `648f8a76f2027008bb78996a67a19f9edb8c4d2e11290493d273becb11b1bf45`. The canonical checkout `/Users/parzival/workspace/foundation-main` was clean on `refs/heads/main` at that exact commit. Unit-test “MAIN CUTOVER PASS” lines are not used as this evidence.

Integrator session `20260908T155828Z-codex-sol-b3f597a4` then genuinely closed COMPLETE. Its handoff was committed alone as `63b4c8b653d6122ce0168f521baaccc87c83eca5`, parent exactly the gated candidate. The sole event is `program/events/20260908T173543Z-FND-LEAN-MIND-BRIDGES-handoff-641e9322da7d.json`, raw SHA256 `6af2f754801354ab15b5d61fccc0371394cb8b804927db15f9fcff5f03cfdd8a`, embedded content SHA256 `641e9322da7d65a23ce152497cc6d062bec48b2b01a96a18c2db867c330fe23b`. It records a clean candidate handoff. No active session remained before the fresh referee archive lease was acquired.

This file is authorized under the exact-path referee lease `20260908T173736Z-fresh-runtime-referee-0a520647`, based on that event-only branch descendant. It is to be committed alone, followed by a separate non-rendering archival-only COMPLETE handoff and event-only commit. COMPLETE describes this archival task and the scoped green source-adoption review, not native scientific promotion. No `record-referee`, generated render, source edit, additional test/compiler/gate, main edit, or second cutover is part of this archive.

**Final disposition:** exact v3 source adoption PASS-with-punches and actual guarded main cutover authenticated; original v1/v2 FAIL history retained; finite scientific and harness trust ceilings retained. No further correction, retry, or authoring restart is authorized by this report.
